
from src.engines.black_scholes import black_scholes


def test_black_scholes():

    call = black_scholes(100, 100, 1, 0.05, 0.20, "call")
    put = black_scholes(100, 100, 1, 0.05, 0.20, "put")

    assert round(call, 4) == 10.4506
    assert round(put, 4) == 5.5735

    print("Call price:", call)
    print("Put price:", put)
