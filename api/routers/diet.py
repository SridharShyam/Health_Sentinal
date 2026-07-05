from fastapi import APIRouter, HTTPException
from api.schemas.request_schemas import DietRequestSchema, DailyPlanRequestSchema
from api.schemas.response_schemas import DietRecommendationResponse, DailyMealPlanResponse
from api.routers.assessment import patient_cache
from diet.diet_engine import DietRecommendationEngine

router = APIRouter()

diet_engine = None

def get_diet_engine():
    global diet_engine
    if diet_engine is None:
        diet_engine = DietRecommendationEngine()
    return diet_engine

@router.post("/recommend-diet", response_model=DietRecommendationResponse)
async def recommend_diet(request: DietRequestSchema):
    patient_profile = patient_cache.get(request.patient_id)
    if not patient_profile:
        raise HTTPException(status_code=404, detail="Patient risk profile not found. Please call /assess first.")
        
    engine = get_diet_engine()
    rec = engine.recommend(patient_profile, request.region, request.meal_type)
    return DietRecommendationResponse(**rec)

@router.post("/daily-plan", response_model=DailyMealPlanResponse)
async def get_daily_plan(request: DailyPlanRequestSchema):
    patient_profile = patient_cache.get(request.patient_id)
    if not patient_profile:
        raise HTTPException(status_code=404, detail="Patient risk profile not found. Please call /assess first.")
        
    engine = get_diet_engine()
    plan = engine.generate_daily_plan(patient_profile, request.region)
    return DailyMealPlanResponse(**plan)
