
import numpy as np
from scipy.stats import norm



def black_scholes(S, K, T, r, sigma, option_type="call"):
    """
    Black-Scholes pricing for European call and put options.

    S: underlying spot price
    K: strike price
    T: time to maturity (years)
    r: risk-free interest rate
    sigma: annualised volatility
    option_type: 'call' or 'put'
    """

    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T and sigma must be positive.")

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be 'call' or 'put'.")

    d1 = (
        np.log(S / K) + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

    else:
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    return price
