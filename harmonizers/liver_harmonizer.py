import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class LiverHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="indian_liver_patient", disease_label="liver")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(47)
        n = 1000
        data = {
            "Age": np.random.randint(10, 90, n),
            "Gender": np.random.choice(["Male", "Female"], n),
            "Total_Bilirubin": np.random.exponential(1, n) + 0.5,
            "Direct_Bilirubin": np.random.exponential(0.5, n),
            "Alkaline_Phosphotase": np.random.normal(200, 50, n),
            "Alamine_Aminotransferase": np.random.exponential(40, n) + 10,
            "Aspartate_Aminotransferase": np.random.exponential(40, n) + 10,
            "Total_Protiens": np.random.normal(6.5, 1, n),
            "Albumin": np.random.normal(3.5, 0.5, n),
            "Albumin_and_Globulin_Ratio": np.random.normal(1.0, 0.3, n),
            "Dataset": np.random.choice([1, 2], n) # 1 = liver patient, 2 = not
        }
        return pd.DataFrame(data)

    def impute_and_clean(self, df: pd.DataFrame) -> pd.DataFrame:
        df = super().impute_and_clean(df)
        df['has_disease'] = np.where(df['Dataset'] == 1, 1, 0)
        df['sex'] = np.where(df['Gender'] == 'Male', 1, 0)
        return df

    def get_column_mapping(self):
        return {
            "Age": "age",
            "Total_Bilirubin": "bilirubin_total",
            "Alkaline_Phosphotase": "alkaline_phosphatase",
            "Alamine_Aminotransferase": "alt",
            "Aspartate_Aminotransferase": "ast",
            "Albumin": "albumin",
        }
