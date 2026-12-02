"""Deterministic, entirely synthetic operational data."""
import random
from datetime import datetime, timedelta
import pandas as pd

def generate(seed=42, days=30):
    if days < 2: raise ValueError('days must be >= 2')
    rng = random.Random(seed)
    rows = []
    start = datetime(2025, 1, 1)
    for day in range(days):
        for team in ('Alpha', 'Beta', 'Gamma'):
            expected = rng.randint(1000, 50000) # integer cents
            reported = expected if rng.random() > .12 else expected * 100
            volume = rng.randint(80, 140)
            latency = rng.uniform(1, 5)
            if rng.random() < .08: latency *= 10
            rows.append(dict(timestamp=start+timedelta(days=day), pipeline=team,
                             records=volume, latency=round(latency,2),
                             expected_cents=expected, reported_cents=reported))
    return pd.DataFrame(rows)
