import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class ObesityHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="obesity_dataset", disease_label="obesity")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(46)
        n = 1000
        data = {
            "Gender": np.random.choice(["Male", "Female"], n),
            "Age": np.random.normal(25, 10, n),
            "Height": np.random.normal(1.7, 0.1, n),
            "Weight": np.random.normal(80, 20, n),
            "family_history_with_overweight": np.random.choice(["yes", "no"], n),
            "FAVC": np.random.choice(["yes", "no"], n),
            "FCVC": np.random.uniform(1, 3, n),
            "NCP": np.random.uniform(1, 4, n),
            "CAEC": np.random.choice(["no", "Sometimes", "Frequently", "Always"], n),
            "SMOKE": np.random.choice(["yes", "no"], n),
            "CH2O": np.random.uniform(1, 3, n),
            "SCC": np.random.choice(["yes", "no"], n),
            "FAF": np.random.uniform(0, 3, n),
            "TUE": np.random.uniform(0, 2, n),
            "CALC": np.random.choice(["no", "Sometimes", "Frequently", "Always"], n),
            "MTRANS": np.random.choice(["Automobile", "Motorbike", "Bike", "Public_Transportation", "Walking"], n),
            "NObeyesdad": np.random.choice(["Insufficient_Weight", "Normal_Weight", "Overweight_Level_I", "Overweight_Level_II", "Obesity_Type_I", "Obesity_Type_II", "Obesity_Type_III"], n)
        }
        return pd.DataFrame(data)

    def impute_and_clean(self, df: pd.DataFrame) -> pd.DataFrame:
        df = super().impute_and_clean(df)
        if 'bmi' in df.columns:
            # Recompute BMI if raw weight and height are present
            mask = (df['weight'] > 0) & (df['height'] > 0)
            df.loc[mask, 'bmi'] = df.loc[mask, 'weight'] / (df.loc[mask, 'height'] ** 2)
            
        # Manually encode some raw text columns to has_disease if not done by mapping
        df['has_disease'] = np.where(df['NObeyesdad'].str.contains('Obesity', na=False), 1, 0)
        df['sex'] = np.where(df['Gender'] == 'Male', 1, 0)
        return df

    def get_column_mapping(self):
        return {
            "Age": "age",
            "Height": "height",
            "Weight": "weight",
        }
