import numpy as np

def log_anomaly_score(text: str) -> float:
    """Entropy-based toy anomaly score for logs (0..1)."""
    if not text:
        return 0.0
    counts = {c: text.count(c) for c in set(text)}
    probs = np.array(list(counts.values()), dtype=float)
    probs = probs / probs.sum()
    entropy = -np.sum(probs * np.log2(probs))
    return float(min(1.0, entropy / 5.0))
