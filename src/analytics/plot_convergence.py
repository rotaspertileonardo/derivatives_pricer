""" Plots the convergence of different pricing methods over time """
import matplotlib.pyplot as plt
from src.analytics.convergence import binomial_convergence


def plot_binomial_convergence(S, K, T, r, sigma, steps, option_type="call"):

    results = binomial_convergence(
        S, K, T, r, sigma, steps, option_type
    )

    # Plot 1: Binomial prices vs Black-Scholes
    plt.figure(figsize=(9, 5))

    plt.plot(
        results["steps"],
        results["binomial_prices"],
        marker="o",
        label="Binomial price",
    )

    plt.axhline(
        results["black_scholes_price"],
        linestyle="--",
        label="Black-Scholes price",
    )

    plt.xlabel("Number of time steps")
    plt.ylabel("Option price")
    plt.title(f"Binomial Convergence - {option_type.capitalize()}")
    plt.legend()
    plt.grid(True)

    plt.show()

    # Plot 2: Absolute pricing error
    plt.figure(figsize=(9, 5))

    plt.plot(
        results["steps"],
        results["absolute_errors"],
        marker="o",
    )

    plt.xlabel("Number of time steps")
    plt.ylabel("Absolute pricing error")
    plt.title(f"Absolute Pricing Error - {option_type.capitalize()}")
    plt.grid(True)

    plt.show()

    return results

# Example usage
"""
results = plot_binomial_convergence(
    S=100,
    K=100,
    T=1,
    r=0.05,
    sigma=0.20,
    steps=[5, 10, 20, 50, 100, 200, 500, 1000],
    option_type="call",
)

print("Black-Scholes:", results["black_scholes_price"])
print("Binomial prices:", results["binomial_prices"])
print("Absolute errors:", results["absolute_errors"])
"""