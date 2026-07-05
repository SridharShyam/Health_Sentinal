import pytest
import pandas as pd
from severity.severity_rules import compute_severity

def test_diabetes_severity():
    # Severe
    row1 = pd.Series({'glucose_fasting': 210, 'hba1c': 8.5})
    assert compute_severity(row1, "diabetes") == "Severe"
    
    # Moderate
    row2 = pd.Series({'glucose_fasting': 150, 'hba1c': 7.0})
    assert compute_severity(row2, "diabetes") == "Moderate"
    
    # Mild
    row3 = pd.Series({'glucose_fasting': 110, 'hba1c': 6.0})
    assert compute_severity(row3, "diabetes") == "Mild"
    
    # Healthy
    row4 = pd.Series({'glucose_fasting': 90, 'hba1c': 5.0})
    assert compute_severity(row4, "diabetes") == "Healthy"

def test_ckd_severity():
    row1 = pd.Series({'egfr': 25})
    assert compute_severity(row1, "ckd") == "Severe"
    
    row2 = pd.Series({'egfr': 95})
    assert compute_severity(row2, "ckd") == "Healthy"
