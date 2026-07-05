import pandas as pd
import numpy as np
from harmonizers.base_harmonizer import BaseHarmonizer

class SymptomHarmonizer(BaseHarmonizer):
    def __init__(self):
        super().__init__(dataset_name="symptom_dataset", disease_label="general")
        
    def generate_synthetic_data(self) -> pd.DataFrame:
        np.random.seed(49)
        n = 1000
        data = {
            "age": np.random.randint(18, 90, n),
            "fatigue": np.random.randint(0, 2, n),
            "nausea": np.random.randint(0, 2, n),
            "appetite_loss": np.random.randint(0, 2, n),
            "pedal_edema": np.random.randint(0, 2, n),
            "target": np.random.randint(0, 2, n)
        }
        return pd.DataFrame(data)

    def get_column_mapping(self):
        return {
            "age": "age",
            "fatigue": "fatigue",
            "nausea": "nausea",
            "appetite_loss": "appetite_loss",
            "pedal_edema": "pedal_edema",
            "target": "has_disease"
        }
