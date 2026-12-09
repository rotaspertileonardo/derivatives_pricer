""" Calculates convergence between different pricing methodologies.
 The convergence between Black-Scholes and the binomial tree pricing function is
 performed by seeing the absolute error between the B-S price with multiple prices
 obtained through Binomial lattice with different number of steps."""

import numpy as np
from src.engines.black_scholes import black_scholes
from src.engines.binomial_tree import binomial_tree


def binomial_convergence(S, K, T, r, sigma, steps, option_type="call"):
    """
    Compare CRR binomial prices with the Black-Scholes price
    for increasing numbers of time steps. This makes sure that the
    binomial tree pricing method converges to the Black-Scholes analytical
    formula as the number of steps between 0 and exercise date increases.
    """

    bs_price = black_scholes(S, K, T, r, sigma, option_type)

    binomial_prices = []
    errors = []

    for N in steps:
        price = binomial_tree(S, K, T, r, sigma, N, option_type)

        binomial_prices.append(price)
        errors.append(abs(price - bs_price))

    return {
        "steps": np.array(steps),
        "black_scholes_price": bs_price,
        "binomial_prices": np.array(binomial_prices),
        "absolute_errors": np.array(errors),
    }
