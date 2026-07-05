import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class CKDHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="ckd_dataset", disease_label="ckd")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(44)
        n = 1000
        data = {
            "age": np.random.randint(20, 90, n),
            "bp": np.random.normal(80, 15, n),
            "sg": np.random.choice([1.005, 1.010, 1.015, 1.020, 1.025], n),
            "al": np.random.randint(0, 6, n),
            "su": np.random.randint(0, 6, n),
            "bgr": np.random.normal(150, 50, n),
            "bu": np.random.normal(50, 30, n),
            "sc": np.random.exponential(2, n),
            "sod": np.random.normal(135, 10, n),
            "pot": np.random.normal(4.5, 1, n),
            "hemo": np.random.normal(12, 3, n),
            "class": np.random.randint(0, 2, n)
        }
        return pd.DataFrame(data)

    def get_column_mapping(self):
        return {
            "age": "age",
            "bp": "diastolic_bp",
            "bgr": "glucose_fasting",
            "bu": "blood_urea_nitrogen",
            "sc": "creatinine",
            "class": "has_disease"
        }
