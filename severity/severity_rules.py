import pandas as pd

def compute_severity_diabetes(row: pd.Series) -> str:
    """
    DIABETES:
      glucose_fasting < 100 AND hba1c < 5.7 -> "Healthy"
      glucose_fasting 100-125 OR hba1c 5.7-6.4 -> "Mild" (pre-diabetic)
      glucose_fasting 126-199 OR hba1c 6.5-7.9 -> "Moderate"
      glucose_fasting >= 200 OR hba1c >= 8.0 -> "Severe"
    """
    gf = row.get('glucose_fasting', -1)
    hba1c = row.get('hba1c', -1)
    
    if gf >= 200 or hba1c >= 8.0:
        return "Severe"
    if (126 <= gf <= 199) or (6.5 <= hba1c <= 7.9):
        return "Moderate"
    if (100 <= gf <= 125) or (5.7 <= hba1c <= 6.4):
        return "Mild"
    if gf > 0 and gf < 100 and hba1c > 0 and hba1c < 5.7:
        return "Healthy"
    # Fallback to moderate if we can't be sure, but usually we impute
    return "Healthy" if row.get('has_disease', 0) == 0 else "Moderate"

def compute_severity_hypertension(row: pd.Series) -> str:
    """
    HYPERTENSION:
      systolic < 120 AND diastolic < 80 -> "Healthy"
      systolic 120-129 OR diastolic 80-89 -> "Mild"
      systolic 130-139 OR diastolic 90-99 -> "Moderate"
      systolic >= 140 OR diastolic >= 100 -> "Severe"
    """
    sys = row.get('systolic_bp', -1)
    dia = row.get('diastolic_bp', -1)
    
    if sys >= 140 or dia >= 100:
        return "Severe"
    if (130 <= sys <= 139) or (90 <= dia <= 99):
        return "Moderate"
    if (120 <= sys <= 129) or (80 <= dia <= 89):
        return "Mild"
    if sys > 0 and sys < 120 and dia > 0 and dia < 80:
        return "Healthy"
    return "Healthy" if row.get('has_disease', 0) == 0 else "Moderate"

def compute_severity_obesity(row: pd.Series) -> str:
    """
    OBESITY:
      BMI < 25 -> "Healthy"
      BMI 25-29.9 -> "Mild"
      BMI 30-34.9 -> "Moderate"
      BMI >= 35 -> "Severe"
    """
    bmi = row.get('bmi', -1)
    
    if bmi >= 35:
        return "Severe"
    if 30 <= bmi < 35:
        return "Moderate"
    if 25 <= bmi < 30:
        return "Mild"
    if 0 < bmi < 25:
        return "Healthy"
    return "Healthy" if row.get('has_disease', 0) == 0 else "Moderate"

def compute_severity_heart_disease(row: pd.Series) -> str:
    """
    HEART DISEASE:
      has_disease = 0 -> "Healthy"
      num_risk_factors = 1 -> "Mild"
      num_risk_factors = 2 -> "Moderate"
      num_risk_factors >= 3 OR troponin elevated -> "Severe"
    """
    if row.get('has_disease', 0) == 0:
        return "Healthy"
        
    num_risk_factors = 0
    if row.get('smoking_status', 0) in [1, 2]:
        num_risk_factors += 1
    if row.get('systolic_bp', 0) >= 130 or row.get('diastolic_bp', 0) >= 90:
        num_risk_factors += 1
    if row.get('total_cholesterol', 0) >= 200 or row.get('ldl', 0) >= 130:
        num_risk_factors += 1
    if row.get('family_history_heart', 0) == 1:
        num_risk_factors += 1
        
    if num_risk_factors >= 3:
        return "Severe"
    if num_risk_factors == 2:
        return "Moderate"
    if num_risk_factors == 1:
        return "Mild"
    return "Mild" # Base case if has_disease is 1 but risk factors are missing

def compute_severity_ckd(row: pd.Series) -> str:
    """
    CKD (by eGFR):
      eGFR >= 90 -> "Healthy"
      eGFR 60-89 -> "Mild"
      eGFR 30-59 -> "Moderate"
      eGFR < 30 -> "Severe"
    """
    egfr = row.get('egfr', -1)
    if egfr == -1 and row.get('has_disease', 0) == 1:
        return "Moderate"
    elif egfr == -1:
        return "Healthy"
        
    if egfr < 30:
        return "Severe"
    if 30 <= egfr < 60:
        return "Moderate"
    if 60 <= egfr < 90:
        return "Mild"
    if egfr >= 90:
        return "Healthy"
    return "Healthy"

def compute_severity_liver(row: pd.Series) -> str:
    """
    LIVER DISEASE / NAFLD:
      ALT < 40 AND AST < 40 -> "Healthy"
      ALT 40-80 OR AST 40-80 -> "Mild"
      ALT 80-160 OR AST 80-160 -> "Moderate"
      ALT > 160 OR AST > 160 -> "Severe"
    """
    alt = row.get('alt', -1)
    ast = row.get('ast', -1)
    
    if alt > 160 or ast > 160:
        return "Severe"
    if (80 <= alt <= 160) or (80 <= ast <= 160):
        return "Moderate"
    if (40 <= alt < 80) or (40 <= ast < 80):
        return "Mild"
    if alt > 0 and alt < 40 and ast > 0 and ast < 40:
        return "Healthy"
        
    return "Healthy" if row.get('has_disease', 0) == 0 else "Moderate"

def compute_severity_general(row: pd.Series) -> str:
    """
    GENERAL SYMPTOM RISK:
      No symptoms -> "Healthy"
      1-2 symptoms -> "Mild"
      3-4 symptoms -> "Moderate"
      >= 5 symptoms -> "Severe"
    """
    symptoms = ['fatigue', 'nausea', 'appetite_loss', 'pedal_edema']
    symptom_count = sum([1 for s in symptoms if row.get(s, 0) == 1])
    
    # if there are other disease indicators we might count them
    if symptom_count >= 3:
        return "Severe" if symptom_count >= 5 else "Moderate" # Wait, max is 4 with given fields
    if symptom_count >= 1:
        return "Mild"
    return "Healthy"

def compute_severity(row: pd.Series, disease: str) -> str:
    """Master severity function delegating to specific diseases."""
    disease = disease.lower()
    if 'diabetes' in disease:
        return compute_severity_diabetes(row)
    elif 'hypertension' in disease:
        return compute_severity_hypertension(row)
    elif 'obesity' in disease:
        return compute_severity_obesity(row)
    elif 'heart' in disease:
        return compute_severity_heart_disease(row)
    elif 'ckd' in disease or 'kidney' in disease:
        return compute_severity_ckd(row)
    elif 'liver' in disease or 'nafld' in disease:
        return compute_severity_liver(row)
    elif 'general' in disease or 'symptom' in disease:
        return compute_severity_general(row)
    else:
        return "Healthy" if row.get('has_disease', 0) == 0 else "Moderate"
