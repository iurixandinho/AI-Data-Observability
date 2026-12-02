"""Pure analytics functions. No external connections."""
from sklearn.ensemble import IsolationForest

def audit(frame):
    out = frame.copy()
    out['difference_cents'] = out['reported_cents'] - out['expected_cents']
    out['mismatch'] = out['difference_cents'] != 0
    return out

def anomalies(frame):
    out = frame.copy()
    if len(out) < 10: raise ValueError('At least 10 observations required')
    model = IsolationForest(n_estimators=100, contamination=.1, random_state=42)
    out['anomaly'] = model.fit_predict(out[['records','latency']]) == -1
    return out

def summarize(frame):
    a = audit(frame)
    return {'observations': len(a), 'mismatches': int(a.mismatch.sum()),
            'absolute_difference_cents': int(a.difference_cents.abs().sum()),
            'mean_latency': float(a.latency.mean())}

def explain(frame):
    s = summarize(frame)
    return (f"{s['mismatches']} of {s['observations']} synthetic observations have monetary mismatches. "
            f"Mean latency: {s['mean_latency']:.2f} seconds. Review mismatches against the reference amounts; "
            "a difference is not evidence of loss. Anomaly flags are candidates for investigation.")
