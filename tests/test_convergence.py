""" Tests convergence functions """
import pytest
from src.analytics.convergence import binomial_convergence


def test_binomial_convergence():
    results = binomial_convergence(
        S=100,
        K=100,
        T=1,
        r=0.05,
        sigma=0.20,
        steps=[10, 50, 100, 500],
        option_type="call",
    )

    assert len(results["binomial_prices"]) == 4
    assert len(results["absolute_errors"]) == 4

    # The final approximation should be more accurate
    # than the initial approximation.
    assert results["absolute_errors"][-1] < results["absolute_errors"][0]


@pytest.mark.parametrize("option_type", ["call", "put"])
def test_convergence_for_calls_and_puts(option_type):
    results = binomial_convergence(
        100, 100, 1, 0.05, 0.20, [10, 100, 500], option_type
    )

    assert all(price > 0 for price in results["binomial_prices"])
