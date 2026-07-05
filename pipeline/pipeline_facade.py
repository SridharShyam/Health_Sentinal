import os
import pandas as pd
import json

from harmonizers.harmonizer_factory import HarmonizerFactory
from models.multi_disease_engine import MultiDiseaseRiskEngine
from diet.diet_engine import DietRecommendationEngine

class HealthSentinelPipelineFacade:
    """
    Facade pattern for simplifying the complex pipeline execution process.
    Provides a high-level interface to the data harmonization, model training,
    and diet engine subsystems.
    """
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = config_path
        self.metrics_report = {}
        
    def setup_directories(self):
        """Creates necessary directories."""
        print("1. Setting up directories...")
        os.makedirs("data/raw", exist_ok=True)
        os.makedirs("data/processed", exist_ok=True)
        os.makedirs("models/saved", exist_ok=True)
        
    def run_data_harmonization(self):
        """Orchestrates data generation, mapping, and imputation across all diseases."""
        print("2. Running Harmonizers...")
        
        # Using Creational Factory Pattern
        harmonizers = HarmonizerFactory.get_all_harmonizers()
        
        dfs = []
        for h in harmonizers:
            print(f"  -> Harmonizing {h.dataset_name}...")
            dfs.append(h.harmonize())
            
        print("3. Vertically concatenating to unified_health_df...")
        unified_df = pd.concat(dfs, ignore_index=True)
        unified_df.to_csv("data/processed/unified_health.csv", index=False)
        print("   -> Data saved to data/processed/unified_health.csv")
        
    def train_models(self):
        """Trains models using the unified health data and saves metrics."""
        print("4. Training Models...")
        engine = MultiDiseaseRiskEngine(config_path=self.config_path)
        self.metrics_report = engine.train_all()
        
        print("5. Saving metrics report...")
        with open("models/saved/metrics_report.json", "w") as f:
            json.dump(self.metrics_report, f, indent=2)
            
        for d, m in self.metrics_report.items():
            print(f"  {d}: ROC-AUC={m['roc_auc']:.3f}, F1={m['f1']:.3f}")
            
    def test_diet_engine(self):
        """Tests the diet engine subsystem with dummy data."""
        print("6. Testing Diet Engine...")
        diet_engine = DietRecommendationEngine()
        fake_profile = {
            "diabetes": {"has_disease_prediction": 1, "severity_prediction": "Severe"},
            "heart": {"has_disease_prediction": 1, "severity_prediction": "Mild"}
        }
        rec = diet_engine.recommend(fake_profile, "Pan_India", "lunch", 2)
        print("  Sample Diet Rec:", rec['recommended_foods'])
        
    def run_all(self):
        """Executes the entire pipeline."""
        self.setup_directories()
        self.run_data_harmonization()
        self.train_models()
        self.test_diet_engine()
        print("\nPipeline complete. All models saved to models/saved/")
