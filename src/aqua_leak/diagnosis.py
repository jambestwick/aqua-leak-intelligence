"""Explainable pressure-residual triage; not a hydraulic leak solver."""
from math import isfinite

def detect_pressure_events(readings, baselines, threshold_kpa=15.0):
    """Return validated sensor residual events; readings map sensor -> kPa."""
    if threshold_kpa <= 0 or not isfinite(threshold_kpa):
        raise ValueError("threshold_kpa must be finite and positive")
    events = []
    for sensor, value in readings.items():
        if sensor not in baselines:
            continue
        baseline = float(baselines[sensor]); observed = float(value)
        if not isfinite(baseline) or not isfinite(observed):
            raise ValueError("pressure values must be finite")
        residual = baseline - observed
        if residual >= threshold_kpa:
            events.append({"sensor": sensor, "baseline_kpa": baseline,
                           "observed_kpa": observed, "drop_kpa": residual})
    return sorted(events, key=lambda x: (-x["drop_kpa"], x["sensor"]))

def rank_leak_candidates(events, pipes):
    """Rank pipe candidates by endpoint event support, preserving score rationale.

    pipes: iterable of {id, start_sensor, end_sensor}; scores are triage scores,
    not probabilities and must not be presented as calibrated likelihoods.
    """
    support = {e["sensor"]: e["drop_kpa"] for e in events}
    ranked = []
    for pipe in pipes:
        pid, a, b = pipe["id"], pipe["start_sensor"], pipe["end_sensor"]
        score = support.get(a, 0.0) + support.get(b, 0.0)
        if score > 0:
            ranked.append({"pipe_id": pid, "triage_score_kpa": score,
                           "supporting_sensors": [s for s in (a, b) if s in support]})
    return sorted(ranked, key=lambda x: (-x["triage_score_kpa"], x["pipe_id"]))
