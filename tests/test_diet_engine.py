import pytest
from diet.constraint_rules import check_constraints

def test_diet_constraints():
    config = {
        'diabetes': {'severe_gi_max': 35, 'moderate_gi_max': 45, 'mild_gi_max': 55},
        'ckd': {'moderate_severe_phosphorus_max': 200, 'moderate_severe_potassium_max': 300, 'moderate_severe_protein_max': 10}
    }
    
    # Food violating severe diabetes GI constraint
    food_high_gi = {'glycemic_index': 60, 'avoid_for': []}
    
    active_diseases = {
        "diabetes": {"has_disease_prediction": 1, "severity_prediction": "Severe"}
    }
    
    allowed, reasons = check_constraints(food_high_gi, active_diseases, config)
    assert not allowed
    assert len(reasons) > 0
    assert "GI too high for Severe Diabetes" in reasons[0]

    # Food violating hard exclude
    food_exclude_ckd = {'avoid_for': ['ckd'], 'phosphorus_mg': 100, 'potassium_mg': 100, 'protein_g': 5}
    active_diseases_ckd = {
        "ckd": {"has_disease_prediction": 1, "severity_prediction": "Severe"}
    }
    
    allowed_ckd, reasons_ckd = check_constraints(food_exclude_ckd, active_diseases_ckd, config)
    assert not allowed_ckd
    assert "Not recommended for ckd" in reasons_ckd[0]
