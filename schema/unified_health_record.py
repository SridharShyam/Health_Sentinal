from pydantic import BaseModel, Field
from typing import Optional, List, Dict
import pandas as pd
import numpy as np
import uuid

class UnifiedHealthRecord(BaseModel):
    # Demographics
    patient_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    age: float
    sex: int  # 0=Female, 1=Male
    region: str

    # Anthropometric
    bmi: float
    weight: float
    height: float

    # Vital Signs
    systolic_bp: float
    diastolic_bp: float
    heart_rate: float

    # Metabolic Markers
    glucose_fasting: float
    hba1c: float
    total_cholesterol: float
    ldl: float
    hdl: float
    triglycerides: float
    insulin: float

    # Organ Function
    creatinine: float
    blood_urea_nitrogen: float
    egfr: float
    alt: float
    ast: float
    alkaline_phosphatase: float
    albumin: float
    bilirubin_total: float

    # Lifestyle & Symptoms
    smoking_status: int  # 0=Never, 1=Former, 2=Current
    alcohol_consumption: int  # 0=None, 1=Moderate, 2=Heavy
    physical_activity_level: int  # 0=Sedentary, 1=Light, 2=Moderate, 3=Active
    family_history_diabetes: int  # 0/1
    family_history_heart: int  # 0/1
    fatigue: int  # 0/1
    nausea: int  # 0/1
    appetite_loss: int  # 0/1
    pedal_edema: int  # 0/1

    # Metadata
    source_dataset: str
    disease_label: str
    has_disease: int  # 0/1
    severity: str  # "Healthy", "Mild", "Moderate", "Severe"
    missingness_mask: Optional[Dict[str, bool]] = None

    @classmethod
    def get_feature_columns(cls) -> List[str]:
        """Returns all columns except metadata/target columns."""
        metadata_cols = {
            "patient_id", "source_dataset", "disease_label", 
            "has_disease", "severity", "region", "missingness_mask"
        }
        all_fields = cls.__fields__.keys()
        return [f for f in all_fields if f not in metadata_cols]
