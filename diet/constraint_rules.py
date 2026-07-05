from typing import Dict, Any, List, Tuple

def check_constraints(food: dict, active_diseases: Dict[str, dict], config: dict) -> Tuple[bool, List[str]]:
    """
    Returns (is_allowed: bool, violation_reasons: List[str])
    Hard exclusions block the food completely.
    """
    violations = []
    
    for disease, details in active_diseases.items():
        if details['has_disease_prediction'] == 0:
            continue
            
        sev = details.get('severity_prediction', details.get('severity', 'Healthy')).lower()
        if sev == "healthy":
            continue
            
        # Hard exclusions from database flags
        if disease in food.get('avoid_for', []):
            violations.append(f"Not recommended for {disease}.")
            continue
            
        # DIABETES constraints
        if disease == 'diabetes':
            if sev == 'mild' and food['glycemic_index'] > config['diabetes']['mild_gi_max']:
                violations.append(f"GI too high for Mild Diabetes ({food['glycemic_index']}).")
            if sev == 'moderate' and food['glycemic_index'] > config['diabetes']['moderate_gi_max']:
                violations.append(f"GI too high for Moderate Diabetes ({food['glycemic_index']}).")
            if sev == 'severe' and food['glycemic_index'] > config['diabetes']['severe_gi_max']:
                violations.append(f"GI too high for Severe Diabetes ({food['glycemic_index']}).")
                
        # HYPERTENSION constraints
        if disease == 'hypertension':
            if food['sodium_mg'] > config['hypertension']['sodium_max']:
                violations.append(f"Sodium too high for Hypertension ({food['sodium_mg']}mg).")
                
        # CKD constraints
        if disease == 'ckd' and sev in ['moderate', 'severe']:
            if food['phosphorus_mg'] > config['ckd']['moderate_severe_phosphorus_max']:
                violations.append(f"Phosphorus too high for CKD ({food['phosphorus_mg']}mg).")
            if food['potassium_mg'] > config['ckd']['moderate_severe_potassium_max']:
                violations.append(f"Potassium too high for CKD ({food['potassium_mg']}mg).")
            if food['protein_g'] > config['ckd']['moderate_severe_protein_max']:
                violations.append(f"Protein too high for advanced CKD ({food['protein_g']}g).")
                
        # HEART constraints
        if disease == 'heart' and sev in ['moderate', 'severe']:
            if food['saturated_fat_g'] > config['heart']['moderate_severe_sat_fat_max']:
                violations.append(f"Saturated fat too high for Heart Disease ({food['saturated_fat_g']}g).")
                
        # OBESITY constraints
        if disease == 'obesity':
            if food['calories_kcal'] > config['obesity']['calories_max']:
                violations.append(f"Calories too high for Obesity management ({food['calories_kcal']}kcal).")

    return len(violations) == 0, violations
