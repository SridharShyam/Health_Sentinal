import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class HeartHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="cleveland_heart", disease_label="heart")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(43)
        n = 1000
        data = {
            "age": np.random.randint(29, 77, n),
            "sex": np.random.randint(0, 2, n),
            "cp": np.random.randint(0, 4, n),
            "trestbps": np.random.normal(130, 20, n),
            "chol": np.random.normal(240, 50, n),
            "fbs": np.random.randint(0, 2, n),
            "restecg": np.random.randint(0, 3, n),
            "thalach": np.random.normal(150, 25, n),
            "exang": np.random.randint(0, 2, n),
            "oldpeak": np.random.exponential(1, n),
            "target": np.random.randint(0, 2, n)
        }
        return pd.DataFrame(data)

    def get_column_mapping(self):
        return {
            "age": "age",
            "sex": "sex",
            "trestbps": "systolic_bp",
            "chol": "total_cholesterol",
            "thalach": "heart_rate",
            "target": "has_disease"
        }
