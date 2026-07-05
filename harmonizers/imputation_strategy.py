import pandas as pd
import numpy as np
from abc import ABC, abstractmethod

class ImputationStrategy(ABC):
    """
    Strategy pattern interface for data imputation.
    """
    @abstractmethod
    def impute(self, df: pd.DataFrame, schema_fields: list) -> pd.DataFrame:
        pass

class DefaultImputationStrategy(ImputationStrategy):
    """
    Default strategy: Median for numeric, Mode for categorical.
    """
    def impute(self, df: pd.DataFrame, schema_fields: list) -> pd.DataFrame:
        categorical_cols = ['sex', 'smoking_status', 'alcohol_consumption', 
                           'physical_activity_level', 'family_history_diabetes',
                           'family_history_heart', 'fatigue', 'nausea', 
                           'appetite_loss', 'pedal_edema']
                           
        for col in schema_fields:
            if df[col].isnull().all():
                df[col] = -1 # Sentinel for completely missing
            elif col in categorical_cols:
                mode_val = df[col].mode(dropna=True)
                if not mode_val.empty:
                    df[col] = df[col].fillna(mode_val[0])
                else:
                    df[col] = df[col].fillna(0)
            else:
                median_val = df[col].median(skipna=True)
                if pd.isna(median_val):
                    median_val = -1
                df[col] = df[col].fillna(median_val)
                
        # Fix types
        for col in categorical_cols:
            if col in df.columns:
                df[col] = df[col].astype(int)
            
        return df
