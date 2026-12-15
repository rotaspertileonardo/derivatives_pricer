""" This file creates a function that calculates the """
import numpy as np


def binomial_tree(S, K, T, r, sigma, N,
                  option_type="call", exercise_style="european"):
    """
    Price a European option using the CRR binomial tree model.

    Parameters:
        S: Current underlying price
        K: Strike price
        T: Time to maturity in years
        r: Continuously compounded risk-free rate
        sigma: Annualised volatility
        N: Number of time steps
        option_type: "call" or "put"

    Returns:
        Theoretical option price
    """

    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T and sigma must be positive.")

    if N <= 0 or not isinstance(N, int):
        raise ValueError("N must be a positive integer.")

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be 'call' or 'put'.")

    if exercise_style not in ("european", "american"):
        raise ValueError("exercise_style must be 'european' or 'american'.")

    # Length of each time step
    dt = T / N

    # Upward and downward movement factors
    u = np.exp(sigma * np.sqrt(dt))
    d = 1 / u

    # Risk-neutral probability
    p = (np.exp(r * dt) - d) / (u - d)

    if not 0 <= p <= 1:
        raise ValueError("Invalid risk-neutral probability. Check model inputs.")

    # Stock prices at maturity
    j = np.arange(N + 1)

    stock_prices = S * (u ** j) * (d ** (N - j))

    # Option payoffs at maturity
    if option_type == "call":
        option_values = np.maximum(stock_prices - K, 0)
    else:
        option_values = np.maximum(K - stock_prices, 0)

    # Backward induction
    for i in range(N - 1, -1, -1):

        # Calculate continuation value
        continuation_values = np.exp(-r * dt) * (
                p * option_values[1:] + (1 - p) * option_values[:-1]
        )

        if exercise_style == "american":

            # Stock prices at the current time step
            j = np.arange(i + 1)

            stock_prices = S * (u ** j) * (d ** (i - j))

            # Value from exercising immediately
            if option_type == "call":
                exercise_values = np.maximum(stock_prices - K, 0)
            else:
                exercise_values = np.maximum(K - stock_prices, 0)

            # Choose the better of exercising or continuing
            option_values = np.maximum(
                continuation_values,
                exercise_values
            )

        else:
            option_values = continuation_values

    return option_values[0]
