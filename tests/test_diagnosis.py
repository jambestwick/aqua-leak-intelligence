import pytest
from aqua_leak import detect_pressure_events, rank_leak_candidates

def test_pressure_events_and_rank_are_explainable():
    events = detect_pressure_events({"S1": 280, "S2": 292}, {"S1": 310, "S2": 300}, 15)
    assert [e["sensor"] for e in events] == ["S1"]
    ranked = rank_leak_candidates(events, [{"id":"P1","start_sensor":"S1","end_sensor":"S2"}])
    assert ranked[0]["pipe_id"] == "P1"
    assert ranked[0]["triage_score_kpa"] == 30

def test_invalid_threshold_rejected():
    with pytest.raises(ValueError): detect_pressure_events({}, {}, 0)
