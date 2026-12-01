from currency import inr_to_usd
def test_inr_to_usd():
    assert inr_to_usd(9800)==100
    assert inr_to_usd(4900)==50
def test_zero():
    assert inr_to_usd(0)==0