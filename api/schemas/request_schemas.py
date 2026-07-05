from pydantic import BaseModel, Field
from typing import Optional

class PatientInputSchema(BaseModel):
    # Demographics
    patient_id: Optional[str] = Field(None, description="UUID, optional")
    age: float
    sex: int
    region: str = "Pan_India"

    # Anthropometric
    bmi: float = -1
    weight: float = -1
    height: float = -1

    # Vital Signs
    systolic_bp: float = -1
    diastolic_bp: float = -1
    heart_rate: float = -1

    # Metabolic Markers
    glucose_fasting: float = -1
    hba1c: float = -1
    total_cholesterol: float = -1
    ldl: float = -1
    hdl: float = -1
    triglycerides: float = -1
    insulin: float = -1

    # Organ Function
    creatinine: float = -1
    blood_urea_nitrogen: float = -1
    egfr: float = -1
    alt: float = -1
    ast: float = -1
    alkaline_phosphatase: float = -1
    albumin: float = -1
    bilirubin_total: float = -1

    # Lifestyle & Symptoms
    smoking_status: int = 0
    alcohol_consumption: int = 0
    physical_activity_level: int = 1
    family_history_diabetes: int = 0
    family_history_heart: int = 0
    fatigue: int = 0
    nausea: int = 0
    appetite_loss: int = 0
    pedal_edema: int = 0
    
class DietRequestSchema(BaseModel):
    patient_id: str
    region: str
    meal_type: str

class DailyPlanRequestSchema(BaseModel):
    patient_id: str
    region: str
