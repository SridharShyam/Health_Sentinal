from harmonizers.diabetes_harmonizer import DiabetesHarmonizer
from harmonizers.heart_harmonizer import HeartHarmonizer
from harmonizers.ckd_harmonizer import CKDHarmonizer
from harmonizers.hypertension_harmonizer import HypertensionHarmonizer
from harmonizers.obesity_harmonizer import ObesityHarmonizer
from harmonizers.liver_harmonizer import LiverHarmonizer
from harmonizers.nafld_harmonizer import NAFLDHarmonizer
from harmonizers.symptom_harmonizer import SymptomHarmonizer

class HarmonizerFactory:
    """
    Factory pattern for creating harmonizer instances.
    Centralizes the logic for instantiating different disease harmonizers.
    """
    
    @staticmethod
    def get_harmonizer(disease_type: str):
        """Returns a specific harmonizer based on the disease type string."""
        harmonizers = {
            "diabetes": DiabetesHarmonizer,
            "heart": HeartHarmonizer,
            "ckd": CKDHarmonizer,
            "hypertension": HypertensionHarmonizer,
            "obesity": ObesityHarmonizer,
            "liver": LiverHarmonizer,
            "nafld": NAFLDHarmonizer,
            "symptom": SymptomHarmonizer
        }
        
        harmonizer_class = harmonizers.get(disease_type.lower())
        if not harmonizer_class:
            raise ValueError(f"Unknown harmonizer type: {disease_type}")
            
        return harmonizer_class()
        
    @staticmethod
    def get_all_harmonizers():
        """Returns instances of all available harmonizers."""
        return [
            DiabetesHarmonizer(),
            HeartHarmonizer(),
            CKDHarmonizer(),
            HypertensionHarmonizer(),
            ObesityHarmonizer(),
            LiverHarmonizer(),
            NAFLDHarmonizer(),
            SymptomHarmonizer()
        ]
