import pandas as pd
import numpy as np
from abc import ABC, abstractmethod
from typing import Dict
from schema.unified_health_record import UnifiedHealthRecord
from severity.severity_rules import compute_severity

class BaseHarmonizer(ABC):
    def __init__(self, dataset_name: str, disease_label: str, imputation_strategy=None):
        self.dataset_name = dataset_name
        self.disease_label = disease_label
        
        from harmonizers.imputation_strategy import DefaultImputationStrategy
        self._imputation_strategy = imputation_strategy or DefaultImputationStrategy()
        
    @abstractmethod
    def generate_synthetic_data(self) -> pd.DataFrame:
        """Generates synthetic raw data if the real dataset is unavailable."""
        pass

    @abstractmethod
    def get_column_mapping(self) -> Dict[str, str]:
        """Returns mapping from raw columns to UnifiedHealthRecord schema."""
        pass
        
    def impute_and_clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """Imputes missing values and tracks missingness."""
        schema_fields = UnifiedHealthRecord.get_feature_columns()
        
        # Add missing columns
        for col in schema_fields:
            if col not in df.columns:
                df[col] = np.nan
                
        # Delegate to the imputation strategy
        df = self._imputation_strategy.impute(df, schema_fields)
            
        return df

    def harmonize(self) -> pd.DataFrame:
        """Main pipeline to generate, map, impute, and label."""
        # 1. Load or Generate
        try:
            raw_df = pd.read_csv(f"data/raw/{self.dataset_name}.csv")
        except FileNotFoundError:
            raw_df = self.generate_synthetic_data()
            raw_df.to_csv(f"data/raw/{self.dataset_name}.csv", index=False)
            
        # 2. Rename columns
        mapping = self.get_column_mapping()
        df = raw_df.rename(columns=mapping)
        
        # Ensure has_disease is present
        if 'has_disease' not in df.columns:
            df['has_disease'] = 0
            
        # 3. Impute & Clean
        df = self.impute_and_clean(df)
        
        # 4. Add metadata
        df['patient_id'] = [str(UnifiedHealthRecord.__fields__['patient_id'].default_factory()) for _ in range(len(df))]
        df['source_dataset'] = self.dataset_name
        df['disease_label'] = self.disease_label
        
        if 'region' not in df.columns or df['region'].isnull().all():
            regions = ["South_India", "North_India", "Urban", "Rural"]
            df['region'] = np.random.choice(regions, size=len(df))
            
        # 5. Compute severity
        df['severity'] = df.apply(lambda row: compute_severity(row, self.disease_label), axis=1)
        
        # 6. Filter and return
        keep_cols = UnifiedHealthRecord.__fields__.keys()
        # Create missing columns as NaN or appropriate default just in case
        for col in keep_cols:
            if col not in df.columns and col != 'missingness_mask':
                if col in ['age', 'sex', 'bmi']: # just some defaults if entirely skipped
                    df[col] = -1
                    
        # Mask is skipped for pandas for simplicity, we'll let schema handle it
        return df[[col for col in df.columns if col in keep_cols]]
