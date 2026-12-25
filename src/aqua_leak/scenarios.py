"""Generate simulated pressure signatures from junction emitter scenarios."""
from math import isfinite

def generate_signatures(inp_path, junctions, sensors, emitter_coefficient):
    import wntr
    from tempfile import TemporaryDirectory
    from pathlib import Path
    if not isfinite(emitter_coefficient) or emitter_coefficient<=0:
        raise ValueError("positive finite emitter coefficient required")
    sensors=list(dict.fromkeys(sensors))
    if len(sensors)<2:
        raise ValueError("at least two sensors required")
    def pressures(candidate=None):
        model=wntr.network.WaterNetworkModel(str(inp_path))
        if candidate is not None:
            node=model.get_node(candidate)
            node.emitter_coefficient=emitter_coefficient
        with TemporaryDirectory() as directory:
            result=wntr.sim.EpanetSimulator(model).run_sim(file_prefix=str(Path(directory)/"simulation"))
        return {s:float(result.node["pressure"][s].iloc[0])*9.80665 for s in sensors}
    baseline=pressures()
    signatures={}
    for candidate in junctions:
        values=pressures(candidate)
        signatures[candidate]={s:baseline[s]-values[s] for s in sensors}
    return {"baseline_kpa":baseline,"signatures_kpa":signatures,"evidence_type":"simulated_emitter_scenarios"}
