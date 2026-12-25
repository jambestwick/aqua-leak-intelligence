import sys, types
import pytest
from aqua_leak.hydraulics import simulate_pressures

def test_rejects_missing_or_wrong_input(tmp_path):
    with pytest.raises(ValueError): simulate_pressures(tmp_path/"missing.inp")
    p=tmp_path/"bad.txt"; p.write_text("x")
    with pytest.raises(ValueError): simulate_pressures(p)

def test_simulation_adapter_labels_synthetic_output(tmp_path, monkeypatch):
    p=tmp_path/"network.inp"; p.write_text("[TITLE]\nfixture")
    class Time: duration=0; hydraulic_timestep=0
    class Options: time=Time()
    class Model:
        def __init__(self, path): self.options=Options()
    class Simulator:
        def __init__(self, model): pass
        def run_sim(self):
            class Series:
                def dropna(self): return self
                def tolist(self): return [30.0,29.0]
            class Frame:
                columns=["N1"]
                index=[0,3600]
                def __getitem__(self,key): return Series()
            return types.SimpleNamespace(node={"pressure":Frame()})
    fake=types.SimpleNamespace(network=types.SimpleNamespace(WaterNetworkModel=Model),sim=types.SimpleNamespace(EpanetSimulator=Simulator))
    monkeypatch.setitem(sys.modules,"wntr",fake)
    result=simulate_pressures(p,3600,900)
    assert result["pressures_m"]["N1"] == [30.0,29.0]
    assert result["evidence_type"] == "simulated_not_field_measurement"
