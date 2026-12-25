import json
from aqua_leak.cli import main

def test_cli_writes_json(tmp_path, capsys):
    p=tmp_path/"case.json"
    p.write_text(json.dumps({"readings":{"S1":280},"baselines":{"S1":310},"pipes":[{"id":"P1","start_sensor":"S1","end_sensor":"S2"}]}))
    assert main([str(p)]) == 0
    assert '"pipe_id": "P1"' in capsys.readouterr().out
