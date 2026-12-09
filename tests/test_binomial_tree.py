""" Tests the binomial tree pricing function"""
import pytest
from src.engines.binomial_tree import binomial_tree


@pytest.mark.parametrize(
    "option_type",
    ["call", "put"],
)
def test_binomial_tree_returns_positive_price(option_type):
    price = binomial_tree(100, 100, 1, 0.05, 0.20, 100, option_type)

    assert price > 0


def test_binomial_call_put_parity():
    call = binomial_tree(100, 100, 1, 0.05, 0.20, 100, "call")
    put = binomial_tree(100, 100, 1, 0.05, 0.20, 100, "put")

    expected = 100 - 100 * __import__("numpy").exp(-0.05)

    assert call - put == pytest.approx(expected, abs=1e-8)



def test_invalid_option_type():
    with pytest.raises(ValueError):
        binomial_tree(100, 100, 1, 0.05, 0.20, 100, "binary")
