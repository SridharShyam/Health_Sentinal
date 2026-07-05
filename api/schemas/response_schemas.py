from pydantic import BaseModel
from typing import Dict, List, Any

class DiseaseRiskDetail(BaseModel):
    risk_probability: float
    has_disease_prediction: int
    severity: str
    top_risk_factors: List[Any]
    severity_explanation: str
    patient_vs_healthy_delta: Dict[str, float]

class MultiDiseaseAssessmentResponse(BaseModel):
    patient_id: str
    assessment_timestamp: str
    disease_risks: Dict[str, DiseaseRiskDetail]

class DietRecommendationResponse(BaseModel):
    meal_type: str
    recommended_foods: List[Dict[str, Any]]
    avoided_foods: List[str]

class DailyMealPlanResponse(BaseModel):
    breakfast: DietRecommendationResponse
    lunch: DietRecommendationResponse
    dinner: DietRecommendationResponse
    snack1: DietRecommendationResponse
    snack2: DietRecommendationResponse
