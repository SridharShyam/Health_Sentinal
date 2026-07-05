import pandas as pd
from typing import Dict, Any
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, f1_score, precision_score, recall_score, confusion_matrix
from schema.unified_health_record import UnifiedHealthRecord
from models.disease_model import DiseaseModel
import yaml

class MultiDiseaseRiskEngine:
    def __init__(self, config_path: str = "config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        self.models: Dict[str, DiseaseModel] = {}
        self.unified_df = None
        
    def train_all(self):
        """Trains models for all diseases found in the unified_df."""
        unified_csv_path = self.config['paths']['unified_csv']
        self.unified_df = pd.read_csv(unified_csv_path)
        
        feature_cols = UnifiedHealthRecord.get_feature_columns()
        diseases = self.unified_df['disease_label'].unique()
        
        metrics_report = {}
        
        for disease in diseases:
            print(f"Training models for {disease}...")
            df_disease = self.unified_df[self.unified_df['disease_label'] == disease]
            
            X = df_disease[feature_cols]
            y_bin = df_disease['has_disease']
            y_sev = df_disease['severity']
            
            # Simple check if only one class is present
            if len(y_bin.unique()) < 2:
                print(f"Skipping {disease} because has_disease has < 2 classes.")
                continue
                
            X_train, X_test, y_bin_train, y_bin_test, y_sev_train, y_sev_test = train_test_split(
                X, y_bin, y_sev, test_size=0.2, stratify=y_bin, random_state=42
            )
            
            model = DiseaseModel(disease, self.config['model_params'])
            model.fit(X_train, y_bin_train, y_sev_train)
            
            # Evaluate
            bin_preds, bin_probs, sev_preds = model.predict(X_test)
            
            auc = roc_auc_score(y_bin_test, bin_probs)
            f1 = f1_score(y_bin_test, bin_preds)
            prec = precision_score(y_bin_test, bin_preds, zero_division=0)
            rec = recall_score(y_bin_test, bin_preds, zero_division=0)
            sev_f1 = f1_score(y_sev_test, sev_preds, average='weighted')
            
            metrics_report[disease] = {
                "roc_auc": auc,
                "f1": f1,
                "precision": prec,
                "recall": rec,
                "severity_f1_weighted": sev_f1
            }
            
            model.save(self.config['paths']['models_saved'])
            self.models[disease] = model
            
        return metrics_report

    def load_models(self):
        """Loads all saved models based on available files or hardcoded disease list."""
        import os
        model_dir = self.config['paths']['models_saved']
        diseases = ["diabetes", "heart", "ckd", "hypertension", "obesity", "liver", "nafld", "general"]
        for disease in diseases:
            if os.path.exists(f"{model_dir}/{disease}_binary.joblib"):
                model = DiseaseModel(disease, self.config['model_params'])
                model.load(model_dir)
                self.models[disease] = model

    def predict(self, patient_record: dict) -> Dict[str, Any]:
        """Predicts risk for all diseases."""
        if not self.models:
            self.load_models()
            
        results = {}
        df_patient = pd.DataFrame([patient_record])
        
        for disease, model in self.models.items():
            bin_preds, bin_probs, sev_preds = model.predict(df_patient)
            results[disease] = {
                "risk_probability": float(bin_probs[0]),
                "has_disease_prediction": int(bin_preds[0]),
                "severity_prediction": str(sev_preds[0])
            }
        return results
