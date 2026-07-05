import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class DiabetesHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="pima_indians_diabetes", disease_label="diabetes")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(42)
        n = 1000
        data = {
            "Pregnancies": np.random.randint(0, 15, n),
            "Glucose": np.random.normal(120, 30, n),
            "BloodPressure": np.random.normal(70, 15, n),
            "SkinThickness": np.random.normal(20, 10, n),
            "Insulin": np.random.normal(80, 40, n),
            "BMI": np.random.normal(32, 7, n),
            "DiabetesPedigreeFunction": np.random.uniform(0.1, 2.5, n),
            "Age": np.random.randint(21, 80, n),
        }
        
        # Assign outcome based on simple rule
        outcome = np.where((data["Glucose"] > 140) & (data["BMI"] > 30), 1, 0)
        # Add some noise
        outcome = np.where(np.random.random(n) > 0.9, 1 - outcome, outcome)
        data["Outcome"] = outcome
        
        # Set some negatives to represent missing
        data["Glucose"] = np.where(data["Glucose"] < 0, 0, data["Glucose"])
        data["BloodPressure"] = np.where(data["BloodPressure"] < 0, 0, data["BloodPressure"])
        
        return pd.DataFrame(data)

    def get_column_mapping(self):
        return {
            "Glucose": "glucose_fasting",
            "BloodPressure": "diastolic_bp",
            "BMI": "bmi",
            "Age": "age",
            "Insulin": "insulin",
            "Outcome": "has_disease"
        }
