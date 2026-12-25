import pytest
wntr=pytest.importorskip("wntr")
from aqua_leak.scenarios import generate_signatures
from aqua_leak.signatures import rank_signatures

def test_branch_network_emitter_localization(tmp_path):
    model=wntr.network.WaterNetworkModel()
    model.add_reservoir("R",base_head=100)
    for node in ("A","B","C"):
        model.add_junction(node,base_demand=0.001,elevation=0)
    for name,start,end in (("P0","R","A"),("P1","A","B"),("P2","A","C")):
        model.add_pipe(name,start,end,length=1000,diameter=0.15,roughness=100)
    path=tmp_path/"branch.inp"
    wntr.network.write_inpfile(model,str(path))
    library=generate_signatures(path,["B","C"],["A","B","C"],0.001)
    held_out=generate_signatures(path,["B","C"],["A","B","C"],0.0005)
    for candidate,observed in held_out["signatures_kpa"].items():
        assert max(observed.values())>0
        assert rank_signatures(observed,library["signatures_kpa"])[0]["candidate"]==candidate
