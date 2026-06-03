import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
import joblib
import os

def train_and_export_models():
    print("Loading synthetic dataset...")
    df = pd.read_csv("data/synthetic_srs_dataset.csv")
    
    # Define Input Features
    numerical_cols = ['total_requirements', 'added', 'deleted', 'modified', 
                     'avg_bert_similarity', 'complexity_score', 'team_size', 
                     'sprint_velocity', 'volatility_pct']
    categorical_cols = ['module'] 
    
    # Preprocessing Pipeline (Scaling & encoding)
    numeric_transformer = StandardScaler()
    categorical_transformer = OneHotEncoder(handle_unknown='ignore')
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ]
    )
    
    X = df[numerical_cols + categorical_cols]
    
    # 1. Train Risk Level Model (Classification)
    print("\n[1/4] Training Risk Level Classifier...")
    y_risk = df['target_risk_level']
    X_train, X_test, y_train, y_test = train_test_split(X, y_risk, test_size=0.2, random_state=42)
    risk_model = Pipeline(steps=[('preprocessor', preprocessor), 
                                 ('classifier', RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42))])
    risk_model.fit(X_train, y_train)
    print(f"Risk Model Training Accuracy: {risk_model.score(X_test, y_test):.2f}")
    
    # 2. Train Cost Impact Model (Regression)
    print("\n[2/4] Training Cost Impact Regressor...")
    y_cost = df['target_cost_increase_pct']
    X_train, X_test, y_train, y_test = train_test_split(X, y_cost, test_size=0.2, random_state=42)
    cost_model = Pipeline(steps=[('preprocessor', preprocessor), 
                                 ('regressor', RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42))])
    cost_model.fit(X_train, y_train)
    print(f"Cost Model R^2 Score: {cost_model.score(X_test, y_test):.2f}")
    
    # 3. Train Time Delay Model (Regression)
    print("\n[3/4] Training Time Delay Regressor...")
    y_delay = df['target_time_delay_days']
    X_train, X_test, y_train, y_test = train_test_split(X, y_delay, test_size=0.2, random_state=42)
    delay_model = Pipeline(steps=[('preprocessor', preprocessor), 
                                  ('regressor', RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42))])
    delay_model.fit(X_train, y_train)
    print(f"Delay Model R^2 Score: {delay_model.score(X_test, y_test):.2f}")
    
    # 4. Train Affected Module Model (Classification)
    print("\n[4/4] Training Affected Module Classifier...")
    y_module = df['target_affected_module']
    X_train, X_test, y_train, y_test = train_test_split(X, y_module, test_size=0.2, random_state=42)
    module_model = Pipeline(steps=[('preprocessor', preprocessor), 
                                   ('classifier', RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42))])
    module_model.fit(X_train, y_train)
    print(f"Affected Module Model Training Accuracy: {module_model.score(X_test, y_test):.2f}")
    
    # Save Models
    os.makedirs("models", exist_ok=True)
    joblib.dump(risk_model, "models/risk_model.joblib")
    joblib.dump(cost_model, "models/cost_model.joblib")
    joblib.dump(delay_model, "models/delay_model.joblib")
    joblib.dump(module_model, "models/affected_module_model.joblib")
    
    print("\n✅ All 4 models successfully trained and exported to 'backend/models/'.")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    train_and_export_models()
