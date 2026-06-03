import joblib
import pandas as pd
import os
import numpy as np

class MLPredictor:
    def __init__(self, model_dir=None):
        if model_dir is None:
            self.model_dir = os.path.join(os.path.dirname(__file__), "..", "..", "models")
        else:
            self.model_dir = model_dir
        self.risk_model = None
        self.cost_model = None
        self.delay_model = None
        self.module_model = None
        self._load_models()

    def _load_models(self):
        try:
            # We assume the models were exported correctly by train_models.py
            self.risk_model = joblib.load(os.path.join(self.model_dir, "risk_model.joblib"))
            self.cost_model = joblib.load(os.path.join(self.model_dir, "cost_model.joblib"))
            self.delay_model = joblib.load(os.path.join(self.model_dir, "delay_model.joblib"))
            self.module_model = joblib.load(os.path.join(self.model_dir, "affected_module_model.joblib"))
        except Exception as e:
            print(f"Error loading models: {e}. Ensure they are trained and present in {self.model_dir}.")

    def predict_impact(self, 
                       total_requirements: int, 
                       added: int, 
                       deleted: int, 
                       modified: int,
                       avg_bert_similarity: float, 
                       complexity_score: float, 
                       module: str, 
                       team_size: int, 
                       sprint_velocity: int) -> dict:
        
        # Calculate Volatility
        volatility_pct = ((added + deleted + modified) / max(total_requirements, 1)) * 100
        
        # Prepare input Dataframe for models
        input_data = pd.DataFrame([{
            'total_requirements': total_requirements,
            'added': added,
            'deleted': deleted,
            'modified': modified,
            'avg_bert_similarity': avg_bert_similarity,
            'complexity_score': complexity_score,
            'module': module,
            'team_size': team_size,
            'sprint_velocity': sprint_velocity,
            'volatility_pct': volatility_pct
        }])

        # Perform predictions if models are loaded
        results = {
            "volatility": round(volatility_pct, 2),
            "risk_level": "Unknown",
            "cost_increase_pct": 0.0,
            "time_delay_days": 0,
            "affected_module": "Unknown"
        }

        if self.risk_model:
            results["risk_level"] = str(self.risk_model.predict(input_data)[0])
            results["cost_increase_pct"] = round(float(self.cost_model.predict(input_data)[0]), 2)
            results["time_delay_days"] = int(self.delay_model.predict(input_data)[0])
            results["affected_module"] = str(self.module_model.predict(input_data)[0])

        return results

if __name__ == "__main__":
    # Test Prediction
    # Make sure to run this file from the project root: python backend/app/services/ml_predictor.py
    predictor = MLPredictor(model_dir=os.path.join(os.path.dirname(__file__), "..", "..", "models"))
    
    print("Test Prediction:")
    res = predictor.predict_impact(
        total_requirements=100, added=5, deleted=2, modified=10,
        avg_bert_similarity=0.6, complexity_score=7.5,
        module="Backend API", team_size=5, sprint_velocity=35
    )
    print(res)
