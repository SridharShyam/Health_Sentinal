import pytest
import pandas as pd
from harmonizers.diabetes_harmonizer import DiabetesHarmonizer

def test_diabetes_harmonizer():
    h = DiabetesHarmonizer()
    df = h.harmonize()
    
    assert 'patient_id' in df.columns
    assert 'glucose_fasting' in df.columns
    assert 'severity' in df.columns
    assert 'disease_label' in df.columns
    assert len(df) > 0
    assert not df['glucose_fasting'].isnull().any()
