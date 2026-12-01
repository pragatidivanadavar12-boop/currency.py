from currency import inr_to_usd , usd_to_inr
def test_inr_to_usd():
    assert inr_to_usd(9800)==100
    assert inr_to_usd(4900)==50
def test_usd_to_inr():
    assert usd_to_inr(100)==9800
    assert usd_to_inr(50)==4900
def test_zero():
    assert inr_to_usd(0)==0