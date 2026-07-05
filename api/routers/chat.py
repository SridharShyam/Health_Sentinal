from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from explainability.ai_copilot import HealthAICopilot

router = APIRouter()
copilot = HealthAICopilot()

class ChatRequest(BaseModel):
    message: str
    patient_context: dict

@router.post("/chat")
async def chat_with_ai(request: ChatRequest):
    try:
        response = copilot.generate_health_advice(request.patient_context, request.message)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
