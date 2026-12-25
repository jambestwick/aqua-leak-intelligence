"""Optional WNTR/EPANET hydraulic simulation adapter.

This module runs a user-supplied EPANET INP model and extracts simulated
node pressures. It does not infer a leak unless the input model explicitly
contains a leak scenario. Results are simulation outputs, not field evidence.
"""
from pathlib import Path
from math import isfinite

def simulate_pressures(inp_path, duration_seconds=None, hydraulic_timestep_seconds=None):
    path = Path(inp_path)
    if not path.is_file() or path.suffix.lower() != ".inp":
        raise ValueError("inp_path must point to an existing EPANET .inp file")
    try:
        import wntr
    except ImportError as exc:
        raise RuntimeError("Install hydraulics extra: pip install 'aqua-leak-intelligence[hydraulics]'") from exc
    model = wntr.network.WaterNetworkModel(str(path))
    if duration_seconds is not None:
        if not isinstance(duration_seconds, int) or duration_seconds <= 0:
            raise ValueError("duration_seconds must be a positive integer")
        model.options.time.duration = duration_seconds
    if hydraulic_timestep_seconds is not None:
        if not isinstance(hydraulic_timestep_seconds, int) or hydraulic_timestep_seconds <= 0:
            raise ValueError("hydraulic_timestep_seconds must be a positive integer")
        model.options.time.hydraulic_timestep = hydraulic_timestep_seconds
    results = wntr.sim.EpanetSimulator(model).run_sim()
    pressure = results.node["pressure"]
    output = {}
    for node in pressure.columns:
        series = pressure[node].dropna()
        vals = [float(v) for v in series.tolist()]
        if any(not isfinite(v) for v in vals):
            raise ValueError(f"non-finite pressure values for node {node}")
        output[str(node)] = vals
    if not output:
        raise ValueError("simulation returned no node pressure series")
    return {"pressures_m": output, "timestamps_seconds": [int(v) for v in pressure.index.tolist()],
            "engine": "WNTR EpanetSimulator", "source_model": path.name,
            "evidence_type": "simulated_not_field_measurement"}
