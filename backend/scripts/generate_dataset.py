import pandas as pd
import numpy as np
import os

def generate_synthetic_data(num_samples=5000, output_path="synthetic_srs_dataset.csv"):
    """
    Generates a synthetic dataset for the SRS Change Analysis System.
    Predicts Risk Level, Cost Increase, Time Delay, and Affected Module based on
    requirement changes and semantic complexity (BERT-based features).
    """
    np.random.seed(42)

    print(f"Generating {num_samples} samples...")
    
    # 1. Input Features
    # Expand to support very small documents (e.g., 3-10 requirements) to prevent Random Forest extrapolation limits.
    total_requirements = np.random.randint(3, 500, num_samples)
    
    # Added, deleted, modified (allow up to 100% replacement to prevent RF leaf bias on small documents)
    added = (total_requirements * np.random.uniform(0.0, 1.0, num_samples)).astype(int)
    deleted = (total_requirements * np.random.uniform(0.0, 1.0, num_samples)).astype(int)
    modified = (total_requirements * np.random.uniform(0.0, 1.0, num_samples)).astype(int)
    
    # Text Complexity & Semantic Features (Simulating BERT/NLP outputs)
    # avg_bert_similarity: 1.0 means identical, 0.0 means completely different.
    # A modified requirement with low similarity is practically a new requirement (higher risk).
    avg_bert_similarity = np.random.uniform(0.3, 0.95, num_samples)
    
    # complexity: 1 (Simple) to 10 (Highly complex domain logic)
    complexity_score = np.random.uniform(1.0, 10.0, num_samples)
    
    # Project Metadata
    modules = ['Authentication', 'Database', 'UI/UX', 'Core Logic', 'API Integration', 'Payment Gateway']
    module_type = np.random.choice(modules, num_samples)
    
    team_size = np.random.randint(3, 20, num_samples)
    sprint_velocity = np.random.randint(20, 100, num_samples) # Story points per sprint

    # 2. Calculated Intermediate Metrics
    volatility = (added + deleted + modified) / total_requirements
    
    # Base risk score: (2*Added) + (1*Deleted) + (3*Modified)
    bert_penalty = (1.0 - avg_bert_similarity) * 2
    
    # 3. Target Variables
    
    # Time Delay in days (Regression)
    # Delay scales with the absolute volume of changes, not just the percentage volatility
    changed_volume = added + (deleted * 0.5) + (modified * (1.0 + bert_penalty))
    base_delay = changed_volume * (complexity_score / 5.0)
    time_delay_days = base_delay / (team_size / 5.0)
    time_delay_days = np.clip(np.round(time_delay_days + np.random.normal(0, 1.5, num_samples)), 0, None).astype(int)
    
    # Cost Increase Percentage (Regression)
    # Cost scales based on the delay relative to the estimated total project duration
    estimated_total_time = np.maximum((total_requirements * complexity_score) / (team_size * (sprint_velocity/20)), 1)
    cost_increase_pct = (time_delay_days / estimated_total_time) * 100.0 + np.random.normal(0, 2, num_samples)
    cost_increase_pct = np.clip(np.round(cost_increase_pct, 1), 0.0, 100.0)

    # Risk Level (Classification)
    # We determine risk securely based on the project's ability to absorb the cost increase and sheer volatility
    risk_level = []
    for cost, vol in zip(cost_increase_pct, volatility):
        if cost > 25.0 or vol > 0.4:
            risk_level.append('High')
        elif cost > 8.0 or vol > 0.15:
            risk_level.append('Medium')
        else:
            risk_level.append('Low')
    
    # Affected Module (Classification - for simplicity, we predict what's most likely to break)
    # If UI module is changing but complexity is high -> Core Logic might break
    affected_module = []
    for mod, comp in zip(module_type, complexity_score):
        if comp > 8.0:
            affected_module.append('Core Logic')
        elif mod == 'UI/UX':
            affected_module.append(np.random.choice(['UI/UX', 'API Integration'], p=[0.7, 0.3]))
        else:
            affected_module.append(mod)

    # 4. Create DataFrame
    df = pd.DataFrame({
        'total_requirements': total_requirements,
        'added': added,
        'deleted': deleted,
        'modified': modified,
        'avg_bert_similarity': np.round(avg_bert_similarity, 3),
        'complexity_score': np.round(complexity_score, 2),
        'module': module_type,
        'team_size': team_size,
        'sprint_velocity': sprint_velocity,
        'volatility_pct': np.round(volatility * 100, 2),
        'target_risk_level': risk_level,
        'target_time_delay_days': time_delay_days,
        'target_cost_increase_pct': cost_increase_pct,
        'target_affected_module': affected_module
    })

    # Save to CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully created at: {os.path.abspath(output_path)}")
    print("\nSample Data:")
    print(df.head())
    
    print("\nRisk Level Distribution:")
    print(df['target_risk_level'].value_counts())

if __name__ == "__main__":
    output_csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "synthetic_srs_dataset.csv")
    generate_synthetic_data(num_samples=5000, output_path=output_csv_path)
