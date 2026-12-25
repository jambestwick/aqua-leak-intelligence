"""Residual-signature matching for candidate leak scenarios."""
from math import isfinite, sqrt

def rank_signatures(observed, signatures):
    """Compare residual directions on common sensors; score is not probability."""
    if not observed or any(not isfinite(float(v)) for v in observed.values()):
        raise ValueError("finite observed residuals required")
    results=[]
    for candidate, signature in signatures.items():
        sensors=sorted(set(observed)&set(signature))
        if len(sensors)<2:
            continue
        a=[float(observed[s]) for s in sensors]
        b=[float(signature[s]) for s in sensors]
        if not all(isfinite(v) for v in b):
            raise ValueError("nonfinite signature")
        norm=sqrt(sum(v*v for v in a)*sum(v*v for v in b))
        if norm:
            results.append({"candidate":candidate,"similarity":max(-1.0,min(1.0,sum(x*y for x,y in zip(a,b))/norm)),"sensor_count":len(sensors)})
    return sorted(results,key=lambda r:(-r["similarity"],-r["sensor_count"],r["candidate"]))
