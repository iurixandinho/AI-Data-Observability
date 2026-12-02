"""Demonstration policy only; not an authentication boundary."""
POLICY = {'Viewer': frozenset({'overview'}), 'Analyst': frozenset({'overview','audit','anomalies','assistant'})}

def allowed(role, action):
    return action in POLICY.get(role, ())

def require(role, action):
    if not allowed(role, action): raise PermissionError('Action not allowed')
