import pandas as pd
from typing import List, Tuple, Dict
from models.disease_model import DiseaseModel
from severity.severity_rules import compute_severity

class ExplainabilityReport:
    def __init__(self, disease: str, top_risk_factors: List[Tuple[str, float]], 
                 severity_explanation: str, risk_probability: float, 
                 severity_prediction: str, patient_vs_healthy_delta: Dict[str, float]):
        self.disease = disease
        self.top_risk_factors = top_risk_factors
        self.severity_explanation = severity_explanation
        self.risk_probability = risk_probability
        self.severity_prediction = severity_prediction
        self.patient_vs_healthy_delta = patient_vs_healthy_delta
        
    def to_dict(self):
        return {
            "disease": self.disease,
            "top_risk_factors": self.top_risk_factors,
            "severity_explanation": self.severity_explanation,
            "risk_probability": self.risk_probability,
            "severity_prediction": self.severity_prediction,
            "patient_vs_healthy_delta": self.patient_vs_healthy_delta
        }

class ExplainabilityEngine:
    def __init__(self, unified_df: pd.DataFrame):
        self.unified_df = unified_df
        self.healthy_means = {}
        self._compute_healthy_means()
        
    def _compute_healthy_means(self):
        """Precomputes means for healthy population per disease."""
        if self.unified_df is not None:
            diseases = self.unified_df['disease_label'].unique()
            for d in diseases:
                healthy_df = self.unified_df[(self.unified_df['disease_label'] == d) & (self.unified_df['has_disease'] == 0)]
                # Drop non-numeric
                numeric_df = healthy_df.select_dtypes(include=['number'])
                self.healthy_means[d] = numeric_df.mean().to_dict()

    def get_feature_importance(self, model: DiseaseModel) -> List[Tuple[str, float]]:
        """Returns top 5 features by importance from RandomForest."""
        importances = model.binary_classifier.feature_importances_
        features = model.feature_columns
        
        feat_imp = list(zip(features, importances))
        feat_imp.sort(key=lambda x: x[1], reverse=True)
        return feat_imp[:5]

    def explain_severity(self, row: dict, disease: str) -> str:
        """Generates natural language explanation for the severity."""
        disease = disease.lower()
        if 'diabetes' in disease:
            gf = row.get('glucose_fasting', -1)
            hba1c = row.get('hba1c', -1)
            sev = compute_severity(pd.Series(row), disease)
            return f"Your fasting glucose is {gf} mg/dL and HbA1c is {hba1c}%. This falls into the {sev} category based on standard clinical guidelines."
        elif 'hypertension' in disease:
            sys = row.get('systolic_bp', -1)
            dia = row.get('diastolic_bp', -1)
            sev = compute_severity(pd.Series(row), disease)
            return f"Your blood pressure is {sys}/{dia} mmHg, indicating a {sev} severity level."
        elif 'obesity' in disease:
            bmi = row.get('bmi', -1)
            sev = compute_severity(pd.Series(row), disease)
            return f"Your BMI of {bmi:.1f} classifies as {sev} risk."
        elif 'ckd' in disease:
            egfr = row.get('egfr', -1)
            sev = compute_severity(pd.Series(row), disease)
            return f"Your eGFR of {egfr:.1f} indicates {sev} kidney function impairment."
        else:
            sev = compute_severity(pd.Series(row), disease)
            return f"Based on available risk factors, the condition severity is estimated as {sev}."

    def compute_delta(self, patient_record: dict, disease: str) -> Dict[str, float]:
        """Computes difference between patient values and healthy means."""
        deltas = {}
        means = self.healthy_means.get(disease, {})
        for k, v in patient_record.items():
            if isinstance(v, (int, float)) and k in means:
                deltas[k] = float(v - means[k])
        return deltas

    def generate_report(self, patient_record: dict, disease: str, model: DiseaseModel, risk_prob: float, sev_pred: str) -> ExplainabilityReport:
        top_features = self.get_feature_importance(model)
        explanation = self.explain_severity(patient_record, disease)
        deltas = self.compute_delta(patient_record, disease)
        
        return ExplainabilityReport(
            disease=disease,
            top_risk_factors=top_features,
            severity_explanation=explanation,
            risk_probability=risk_prob,
            severity_prediction=sev_pred,
            patient_vs_healthy_delta=deltas
        )
