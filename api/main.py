from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from api.routers import assessment, diet, chat

app = FastAPI(
    title="Multi-Disease Risk Assessment API",
    description="API for unified disease risk prediction and diet recommendations",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(assessment.router, prefix="/api/v1")
app.include_router(diet.router, prefix="/api/v1")
app.include_router(chat.router, prefix="/api/v1")

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": "Invalid input value.", "message": str(exc)},
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected server error occurred.", "message": str(exc)},
    )

@app.get("/api/v1/health")
async def health_check():
    return {"status": "ok", "message": "System is healthy"}

@app.get("/api/v1/model-performance")
async def get_model_performance():
    import json
    try:
        with open("models/saved/metrics_report.json", "r") as f:
            return json.load(f)
    except:
        return {"status": "error", "message": "Metrics report not found. Run pipeline first."}
