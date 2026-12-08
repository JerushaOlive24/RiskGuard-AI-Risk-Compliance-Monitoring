"""Unsupervised anomaly detection using Isolation Forest."""
import pandas as pd
from sklearn.ensemble import IsolationForest

FEATURES = ["Amount", "Policy_Limit"]

def add_anomaly_flags(df, contamination=0.05, random_state=42):
    result = df.copy()
    model_data = result[FEATURES].fillna(0)
    model = IsolationForest(
        n_estimators=150,
        contamination=contamination,
        random_state=random_state
    )
    predictions = model.fit_predict(model_data)
    result["ML_Anomaly"] = predictions == -1
    result["ML_Anomaly_Score"] = model.decision_function(model_data)
    return result
