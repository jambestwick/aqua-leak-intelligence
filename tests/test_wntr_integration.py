from pathlib import Path
import pytest
from aqua_leak.hydraulics import simulate_pressures

def test_real_wntr_epanet_simulation_returns_node_pressure_series():
    pytest.importorskip("wntr")
    fixture=Path(__file__).parent/"fixtures"/"minimal_network.inp"
    result=simulate_pressures(fixture)
    assert result["engine"]=="WNTR EpanetSimulator"
    assert result["evidence_type"]=="simulated_not_field_measurement"
    assert "J1" in result["pressures_m"]
    assert len(result["pressures_m"]["J1"]) >= 1
