from src.engines.black_scholes import black_scholes
import math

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

def test_option_prices_nonnegative():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.2

    for option_type in ("call", "put"):

        price = black_scholes(S, K, T, r, sigma, option_type)

        assert price >= 0
