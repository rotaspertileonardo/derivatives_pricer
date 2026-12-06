from scipy.stats import norm
import numpy as np


def delta(S, K, T, r, sigma, option_type="call"):
    """
    Calculate the Black-Scholes Delta of a European option.
    """

    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T and sigma must be positive.")

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be 'call' or 'put'.")

    d1 = (
        np.log(S / K) + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    if option_type == "call":
        return norm.cdf(d1)

    # else: --> not necessary to specify else in this scenario but it helps knowing that the other
    # scenario is the delta of a put
    return norm.cdf(d1) - 1


def vega(S, K, T, r, sigma):
    """
    Calculate the Black-Scholes Vega of a European option.

    Vega is the same for calls and puts with identical parameters.
    """

    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T and sigma must be positive.")

    d1 = (
        np.log(S / K) + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    return S * norm.pdf(d1) * np.sqrt(T)




def gamma(S, K, T, r, sigma):
    """
    Calculate the Black-Scholes Gamma of a European option.

    Gamma is the same for calls and puts with identical parameters.
    That's why in the function there is no need to specify whether or not it is a call or a put.
    """

    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T and sigma must be positive.")

    d1 = (
        np.log(S / K) + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    return norm.pdf(d1) / (S * sigma * np.sqrt(T))


def theta(S, K, T, r, sigma, option_type="call"):
    """
    Calculate the annualised Black-Scholes Theta of a European option.
    """

    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T and sigma must be positive.")

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be 'call' or 'put'.")

    d1 = (
        np.log(S / K) + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    first_term = -(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))

    if option_type == "call":
        return first_term - r * K * np.exp(-r * T) * norm.cdf(d2)

    return first_term + r * K * np.exp(-r * T) * norm.cdf(-d2)



def rho(S, K, T, r, sigma, option_type="call"):
    """
    Calculate the Black-Scholes Rho of a European option.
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
        return K * T * np.exp(-r * T) * norm.cdf(d2)

    return -K * T * np.exp(-r * T) * norm.cdf(-d2)
