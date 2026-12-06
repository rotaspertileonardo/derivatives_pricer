import math
from src.engines.black_scholes import black_scholes
from src.greeks.black_scholes_greeks import delta, gamma, vega, theta, rho


def test_delta_finite_difference():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20
    h = 0.01

    for option_type in ("call", "put"):

        price_up = black_scholes(S + h, K, T, r, sigma, option_type)
        price_down = black_scholes(S - h, K, T, r, sigma, option_type)

        numerical_delta = (price_up - price_down) / (2 * h)
        analytical_delta = delta(S, K, T, r, sigma, option_type)

        assert math.isclose(
            analytical_delta, numerical_delta,
            rel_tol=1e-6, abs_tol=1e-8
        )


def test_gamma_finite_difference():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20
    h = 0.01

    price_up = black_scholes(S + h, K, T, r, sigma)
    price_now = black_scholes(S, K, T, r, sigma)
    price_down = black_scholes(S - h, K, T, r, sigma)

    numerical_gamma = (price_up - 2 * price_now + price_down) / h**2
    analytical_gamma = gamma(S, K, T, r, sigma)

    assert math.isclose(
        analytical_gamma, numerical_gamma,
        rel_tol=1e-5, abs_tol=1e-7
    )


def test_vega_finite_difference():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20
    h = 0.0001

    price_up = black_scholes(S, K, T, r, sigma + h)
    price_down = black_scholes(S, K, T, r, sigma - h)

    numerical_vega = (price_up - price_down) / (2 * h)
    analytical_vega = vega(S, K, T, r, sigma)

    assert math.isclose(
        analytical_vega, numerical_vega,
        rel_tol=1e-6, abs_tol=1e-8
    )


def test_theta_finite_difference():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20
    h = 0.0001

    price_now = black_scholes(S, K, T, r, sigma)
    price_later = black_scholes(S, K, T - h, r, sigma)

    numerical_theta = (price_later - price_now) / h
    analytical_theta = theta(S, K, T, r, sigma)

    assert math.isclose(
        analytical_theta, numerical_theta,
        rel_tol=1e-4, abs_tol=1e-3
    )


def test_rho_finite_difference():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20
    h = 0.0001

    price_up = black_scholes(S, K, T, r + h, sigma)
    price_down = black_scholes(S, K, T, r - h, sigma)

    numerical_rho = (price_up - price_down) / (2 * h)
    analytical_rho = rho(S, K, T, r, sigma)

    assert math.isclose(
        analytical_rho, numerical_rho,
        rel_tol=1e-6, abs_tol=1e-8
    )


# Financial-property tests

def test_delta_bounds():

    call_delta = delta(100, 100, 1, 0.05, 0.20, "call")
    put_delta = delta(100, 100, 1, 0.05, 0.20, "put")

    assert 0 <= call_delta <= 1
    assert -1 <= put_delta <= 0


def test_call_put_delta_relationship():

    call_delta = delta(100, 100, 1, 0.05, 0.20, "call")
    put_delta = delta(100, 100, 1, 0.05, 0.20, "put")

    assert math.isclose(call_delta - put_delta, 1.0)


def test_gamma_vega_properties():

    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20

    assert gamma(S, K, T, r, sigma) > 0
    assert vega(S, K, T, r, sigma) > 0




