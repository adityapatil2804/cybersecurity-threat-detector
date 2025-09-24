import pandas as pd
from sklearn.ensemble import IsolationForest
import numpy as np

class NetAnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(n_estimators=200, contamination=0.02, random_state=42)
        self.fitted = False

    def fit(self, df: pd.DataFrame):
        if "bytes" not in df.columns:
            raise ValueError("expected 'bytes' in dataframe")
        X = df[["bytes"]].clip(lower=0).astype(float)
        self.model.fit(X)
        self.fitted = True

    def score(self, pkt: dict) -> float:
        x = np.array([[max(0, float(pkt.get("bytes", 0)))]], dtype=float)
        if not self.fitted:
            # cold start: treat as normal
            return 0.0
        s = -self.model.score_samples(x)[0]  # higher => more anomalous
        return float(s)
