""" this file tests the payoff functions.
Many of these functions contain decorators to perform the same tests multiple times
without having to specify new functions for each case (itm, atm, otm)."""

import pytest

from src.analytics.payoffs import (
    long_call_payoff,
    long_put_payoff,
    bull_call_spread_payoff,
    bear_put_spread_payoff,
    straddle_payoff,
    strangle_payoff,
    strangle_pnl,
    covered_call_pnl,
    protective_put_pnl
)


@pytest.mark.parametrize(
    "S_T, expected",
    [
        (90, 0),    # OTM
        (100, 0),   # ATM
        (110, 10),  # ITM
    ],
)
def test_long_call_payoff(S_T, expected):
    assert long_call_payoff(S_T, 100) == expected


@pytest.mark.parametrize(
    "S_T, expected",
    [
        (90, 10),   # ITM
        (100, 0),   # ATM
        (110, 0),   # OTM
    ],
)
def test_long_put_payoff(S_T, expected):
    assert long_put_payoff(S_T, 100) == expected



# Bull Call Spread
@pytest.mark.parametrize(
    "S_T, expected",
    [
        (90, 0),    # Below lower strike
        (100, 0),   # At lower strike
        (105, 5),   # Between strikes
        (110, 10),  # At upper strike
        (120, 10),  # Above upper strike
    ],
)
def test_bull_call_spread_payoff(S_T, expected):
    assert bull_call_spread_payoff(S_T, 100, 110) == expected

# Bear Put Spread
@pytest.mark.parametrize(
    "S_T, expected",
    [
        (90, 10),
        (95, 5),
        (100, 0),
        (110, 0),
        (120, 0),
    ],
)
def test_bear_put_spread_payoff(S_T, expected):
    assert bear_put_spread_payoff(S_T, 90, 100) == expected

# -------------------------------------------------------------------------------------
# Straddle
@pytest.mark.parametrize(
    "S_T, expected",
    [
        (80, 20),
        (90, 10),
        (100, 0),
        (110, 10),
        (120, 20),
    ],
)
def test_long_straddle_payoff(S_T, expected):
    assert straddle_payoff(S_T, 100, "long") == expected


@pytest.mark.parametrize(
    "S_T, expected",
    [
        (80, -20),
        (90, -10),
        (100, 0),
        (110, -10),
        (120, -20),
    ],
)
def test_short_straddle_payoff(S_T, expected):
    assert straddle_payoff(S_T, 100, "short") == expected

# -------------------------------------------------------------------------------------
# Strangle
@pytest.mark.parametrize(
    "S_T, expected",
    [
        (70, 20),
        (90, 0),
        (100, 0),
        (110, 0),
        (130, 20),
    ],
)
def test_long_strangle_payoff(S_T, expected):
    assert strangle_payoff(S_T, 90, 110, "long") == expected


@pytest.mark.parametrize(
    "S_T, expected",
    [
        (70, -20),
        (90, 0),
        (100, 0),
        (110, 0),
        (130, -20),
    ],
)
def test_short_strangle_payoff(S_T, expected):
    assert strangle_payoff(S_T, 90, 110, "short") == expected


@pytest.mark.parametrize(
    "S_T, expected",
    [
        (70, 12),
        (82, 0),
        (100, -8),
        (118, 0),
        (130, 12),
    ],
)
def test_long_strangle_pnl(S_T, expected):
    assert strangle_pnl(S_T, 90, 110, 8, "long") == expected

# -----------------------------------------------------------------------------------
# Covered Call and Protective Put

@pytest.mark.parametrize(
    "S_T, expected",
    [
        (70, -5),
        (90, -5),
        (100, -5),
        (110, 5),
        (130, 25),
    ],
)
def test_protective_put_pnl(S_T, expected):
    assert protective_put_pnl(S_T, 100, 100, 5) == expected


@pytest.mark.parametrize(
    "S_T, expected",
    [
        (70, -25),
        (90, -5),
        (100, 5),
        (110, 5),
        (130, 5),
    ],
)
def test_covered_call_pnl(S_T, expected):
    assert covered_call_pnl(S_T, 100, 100, 5) == expected


