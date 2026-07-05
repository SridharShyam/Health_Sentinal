import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class NAFLDHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="nafld_dataset", disease_label="nafld")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(48)
        n = 1000
        data = {
            "age": np.random.randint(20, 80, n),
            "male": np.random.randint(0, 2, n),
            "weight": np.random.normal(80, 20, n),
            "height": np.random.normal(170, 10, n),
            "bmi": np.random.normal(28, 5, n),
            "ast": np.random.normal(40, 20, n),
            "alt": np.random.normal(45, 25, n),
            "chol": np.random.normal(200, 40, n),
            "target": np.random.randint(0, 2, n)
        }
        return pd.DataFrame(data)

    def get_column_mapping(self):
        return {
            "age": "age",
            "male": "sex",
            "weight": "weight",
            "height": "height",
            "bmi": "bmi",
            "ast": "ast",
            "alt": "alt",
            "chol": "total_cholesterol",
            "target": "has_disease"
        }
