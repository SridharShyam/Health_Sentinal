import pandas as pd
from typing import List, Tuple
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib

class DiseaseModel:
    def __init__(self, disease_name: str, config: dict):
        self.disease_name = disease_name
        self.feature_columns = []
        
        # Binary Classifier
        params = config.get('random_forest', {})
        self.binary_classifier = RandomForestClassifier(**params)
        
        # Severity Classifier
        self.severity_classifier = RandomForestClassifier(**params)
        
        self.label_encoder = LabelEncoder()
        # Ensure classes are consistent even if data doesn't have all 4
        self.label_encoder.fit(["Healthy", "Mild", "Moderate", "Severe"])
        
        self.scaler = StandardScaler()
        
    def fit(self, X: pd.DataFrame, y_binary: pd.Series, y_severity: pd.Series):
        self.feature_columns = list(X.columns)
        X_scaled = self.scaler.fit_transform(X)
        
        # Train binary classifier
        self.binary_classifier.fit(X_scaled, y_binary)
        
        # Train severity classifier
        y_sev_encoded = self.label_encoder.transform(y_severity)
        self.severity_classifier.fit(X_scaled, y_sev_encoded)
        
    def predict(self, X: pd.DataFrame) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """Returns binary predictions, binary probabilities, and severity predictions."""
        # Ensure column order matches
        X = X[self.feature_columns]
        X_scaled = self.scaler.transform(X)
        
        binary_preds = self.binary_classifier.predict(X_scaled)
        binary_probs = self.binary_classifier.predict_proba(X_scaled)[:, 1]
        
        sev_preds_encoded = self.severity_classifier.predict(X_scaled)
        sev_preds = self.label_encoder.inverse_transform(sev_preds_encoded)
        
        return binary_preds, binary_probs, sev_preds
        
    def save(self, path_prefix: str):
        joblib.dump(self.binary_classifier, f"{path_prefix}/{self.disease_name}_binary.joblib")
        joblib.dump(self.severity_classifier, f"{path_prefix}/{self.disease_name}_severity.joblib")
        joblib.dump(self.scaler, f"{path_prefix}/{self.disease_name}_scaler.joblib")
        joblib.dump(self.label_encoder, f"{path_prefix}/{self.disease_name}_label_encoder.joblib")
        joblib.dump(self.feature_columns, f"{path_prefix}/{self.disease_name}_features.joblib")

    def load(self, path_prefix: str):
        self.binary_classifier = joblib.load(f"{path_prefix}/{self.disease_name}_binary.joblib")
        self.severity_classifier = joblib.load(f"{path_prefix}/{self.disease_name}_severity.joblib")
        self.scaler = joblib.load(f"{path_prefix}/{self.disease_name}_scaler.joblib")
        self.label_encoder = joblib.load(f"{path_prefix}/{self.disease_name}_label_encoder.joblib")
        self.feature_columns = joblib.load(f"{path_prefix}/{self.disease_name}_features.joblib")
