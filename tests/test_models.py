import pytest
import pandas as pd
from models.disease_model import DiseaseModel

def test_disease_model_initialization():
    config = {
        'random_forest': {'n_estimators': 10, 'random_state': 42}
    }
    model = DiseaseModel("test_disease", config)
    assert model.disease_name == "test_disease"
    assert model.binary_classifier.n_estimators == 10
