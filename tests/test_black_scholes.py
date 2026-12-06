from src.engines.black_scholes import black_scholes
import math


def test_black_scholes():

    call = black_scholes(100, 100, 1, 0.05, 0.20, "call")
    put = black_scholes(100, 100, 1, 0.05, 0.20, "put")

    assert round(call, 4) == 10.4506
    assert round(put, 4) == 5.5735

    print("Call price:", call)
    print("Put price:", put)

def test_put_call_parity():

    S = 100
    K = 100
    T = 1
    r = 0.05
    sigma = 0.20

    call = black_scholes(S, K, T, r, sigma, "call")
    put = black_scholes(S, K, T, r, sigma, "put")

    lhs = call - put
    rhs = S - K * math.exp(-r * T)

    assert math.isclose(lhs, rhs, rel_tol=1e-9)