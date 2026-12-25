from aqua_leak.signatures import rank_signatures

def test_scaled_signature_recovery():
    results=rank_signatures({"A":20,"B":10,"C":2},{"P1":{"A":10,"B":5,"C":1},"P2":{"A":1,"B":5,"C":10}})
    assert results[0]["candidate"]=="P1"
    assert abs(results[0]["similarity"]-1)<1e-12

def test_insufficient_overlap():
    assert rank_signatures({"A":1},{"P1":{"A":1}})==[]
