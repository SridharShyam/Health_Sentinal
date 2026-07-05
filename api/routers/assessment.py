from fastapi import APIRouter, HTTPException
from datetime import datetime
import uuid
import pandas as pd
from api.schemas.request_schemas import PatientInputSchema
from api.schemas.response_schemas import MultiDiseaseAssessmentResponse, DiseaseRiskDetail
from models.multi_disease_engine import MultiDiseaseRiskEngine
from explainability.explainability_engine import ExplainabilityEngine

router = APIRouter()

# Global instances initialized at startup
risk_engine = None
explainability_engine = None
patient_cache = {} # In-memory cache for demo

def get_engines():
    global risk_engine, explainability_engine
    if risk_engine is None:
        risk_engine = MultiDiseaseRiskEngine()
        risk_engine.load_models()
        
    if explainability_engine is None:
        # Load unified df for explainability
        import yaml
        with open("config.yaml", "r") as f:
            cfg = yaml.safe_load(f)
        try:
            unified_df = pd.read_csv(cfg['paths']['unified_csv'])
        except:
            unified_df = None
        explainability_engine = ExplainabilityEngine(unified_df)
        
    return risk_engine, explainability_engine

@router.post("/assess", response_model=MultiDiseaseAssessmentResponse)
async def assess_patient(patient: PatientInputSchema):
    try:
        re, ee = get_engines()
        
        patient_dict = patient.dict()
        if patient_dict.get('patient_id') is None:
            patient_dict['patient_id'] = str(uuid.uuid4())
            
        # Predict risks
        raw_risks = re.predict(patient_dict)
        
        # Explain
        disease_risks = {}
        for disease, risk_info in raw_risks.items():
            model = re.models.get(disease)
            if model:
                report = ee.generate_report(
                    patient_record=patient_dict,
                    disease=disease,
                    model=model,
                    risk_prob=risk_info['risk_probability'],
                    sev_pred=risk_info['severity_prediction']
                )
                
                disease_risks[disease] = DiseaseRiskDetail(
                    risk_probability=report.risk_probability,
                    has_disease_prediction=risk_info['has_disease_prediction'],
                    severity=report.severity_prediction,
                    top_risk_factors=report.top_risk_factors,
                    severity_explanation=report.severity_explanation,
                    patient_vs_healthy_delta=report.patient_vs_healthy_delta
                )
        
        response = MultiDiseaseAssessmentResponse(
            patient_id=patient_dict['patient_id'],
            assessment_timestamp=datetime.utcnow().isoformat(),
            disease_risks=disease_risks
        )
        
        # Cache for diet endpoint
        patient_cache[patient_dict['patient_id']] = {d: v.dict() for d, v in disease_risks.items()}
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
