import json
from typing import Dict, List, Any
import yaml

# Need Tuple here just for constraint rules if we imported it inline
from typing import Tuple

class DietRecommendationEngine:
    def __init__(self, db_path: str = "diet/food_database.json", config_path: str = "config.yaml"):
        with open(db_path, "r") as f:
            self.food_db = json.load(f)
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)['diet_constraints']
            
    def _check_constraints(self, food: dict, active_diseases: Dict[str, dict]) -> Tuple[bool, List[str]]:
        from diet.constraint_rules import check_constraints
        return check_constraints(food, active_diseases, self.config)

    def recommend(self, patient_risk_profile: Dict[str, dict], region: str, meal_type: str, num_recommendations: int = 5) -> dict:
        scored_foods = []
        avoided_foods = []
        
        active_diseases = {d: p for d, p in patient_risk_profile.items() if p.get('has_disease_prediction', 0) == 1}
        
        for food in self.food_db:
            # Check hard constraints
            is_allowed, violations = self._check_constraints(food, active_diseases)
            if not is_allowed:
                avoided_foods.append({"name": food["food_name"], "reasons": violations})
                continue
                
            score = 1.0
            why_list = []
            
            # Disease suitability
            for d in active_diseases:
                if d in food.get("suitable_for", []):
                    score += 0.3
                    why_list.append(f"Good for your {d} profile.")
                    
            # Region match
            if region in food.get("region", []) or "Pan_India" in food.get("region", []):
                score += 0.2
            
            # Meal type match
            if food.get("meal_type", "").lower() == meal_type.lower():
                score += 0.1
                
            scored_foods.append({
                "food": food,
                "score": score,
                "why": why_list
            })
            
        scored_foods.sort(key=lambda x: x["score"], reverse=True)
        top_foods = scored_foods[:num_recommendations]
        
        return {
            "meal_type": meal_type,
            "recommended_foods": [{"name": f["food"]["food_name"], "why_these_foods": f["why"], "nutritional_summary": {k: f["food"][k] for k in ["calories_kcal", "protein_g", "fiber_g", "glycemic_index"]}} for f in top_foods],
            "avoided_foods": [f["name"] for f in avoided_foods]
        }

    def generate_daily_plan(self, patient_risk_profile: Dict[str, dict], region: str) -> dict:
        plan = {
            "breakfast": self.recommend(patient_risk_profile, region, "breakfast", 2),
            "lunch": self.recommend(patient_risk_profile, region, "lunch", 3),
            "dinner": self.recommend(patient_risk_profile, region, "dinner", 2),
            "snack1": self.recommend(patient_risk_profile, region, "snack", 1),
            "snack2": self.recommend(patient_risk_profile, region, "snack", 1)
        }
        return plan
