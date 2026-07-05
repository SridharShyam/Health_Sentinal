import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class HypertensionHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="hypertension_dataset", disease_label="hypertension")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(45)
        n = 1000
        data = {
            "age": np.random.randint(20, 90, n),
            "sex": np.random.randint(0, 2, n),
            "cp": np.random.randint(0, 4, n),
            "trestbps": np.random.normal(130, 20, n),
            "chol": np.random.normal(240, 50, n),
            "target": np.random.randint(0, 2, n)
        }
        return pd.DataFrame(data)

    def get_column_mapping(self):
        return {
            "age": "age",
            "sex": "sex",
            "trestbps": "systolic_bp",
            "chol": "total_cholesterol",
            "target": "has_disease"
        }
