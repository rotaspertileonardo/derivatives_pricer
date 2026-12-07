""" This file covers the calculation of payoffs and PnL of a number of option strategies """

# Basic Payoff functions
def long_call_payoff(S_T, K):
    """Payoff of a long European call at maturity."""
    return max(S_T - K, 0)


def long_put_payoff(S_T, K):
    """Payoff of a long European put at maturity."""
    return max(K - S_T, 0)


def short_call_payoff(S_T, K):
    """Payoff of a short European call at maturity."""
    return -max(S_T - K, 0)


def short_put_payoff(S_T, K):
    """Payoff of a short European put at maturity."""
    return -max(K - S_T, 0)

# Profit and Loss
def long_call_pnl(S_T, K, premium):
    return long_call_payoff(S_T, K) - premium


def long_put_pnl(S_T, K, premium):
    return long_put_payoff(S_T, K) - premium

def short_call_pnl(S_T, K, premium):
    return short_call_payoff(S_T, K) + premium


def short_put_pnl(S_T, K, premium):
    return short_put_payoff(S_T, K) + premium

# =========================================================================================
# STRATEGIES
""" Use the payoffs and PnL functions created until now to calculate the strategies that
result as a combination of different options"""
# =========================================================================================
# Bull Call Spread

def bull_call_spread_payoff(S_T, K_1, K_2):
    return (
        long_call_payoff(S_T, K_1)
        + short_call_payoff(S_T, K_2)
    )


def bull_call_spread_pnl(S_T, K_1, K_2, net_premium):
    return bull_call_spread_payoff(S_T, K_1, K_2) - net_premium

# -----------------------------------------------------------------------------------------
# Bear Put Spread
def bear_put_spread_payoff(S_T, K_1, K_2):
    return (
        long_put_payoff(S_T, K_2)
        + short_put_payoff(S_T, K_1)
    )


def bear_put_spread_pnl(S_T, K_1, K_2, net_premium):
    return bear_put_spread_payoff(S_T, K_1, K_2) - net_premium

# ---------------------------------------------------------------------------------------
# Straddle
def straddle_payoff(S_T, K, position="long"):
    payoff = long_call_payoff(S_T, K) + long_put_payoff(S_T, K)

    if position == "long":
        return payoff
    elif position == "short":
        return -payoff
    else:
        raise ValueError("position must be 'long' or 'short'")


def straddle_pnl(S_T, K, total_premium, position="long"):
    if total_premium < 0:
        raise ValueError("total_premium cannot be negative.")

    payoff = straddle_payoff(S_T, K, position)

    if position == "long":
        return payoff - total_premium

    return payoff + total_premium

# ------------------------------------------------------------------------------------
# Strangle

def strangle_payoff(S_T, K_1, K_2, position="long"):
    if K_1 >= K_2:
        raise ValueError("K_1 must be lower than K_2.")

    payoff = (
        long_put_payoff(S_T, K_1)
        + long_call_payoff(S_T, K_2)
    )

    if position == "long":
        return payoff
    elif position == "short":
        return -payoff
    else:
        raise ValueError("position must be 'long' or 'short'")


def strangle_pnl(S_T, K_1, K_2, total_premium, position="long"):
    if total_premium < 0:
        raise ValueError("total_premium cannot be negative.")

    payoff = strangle_payoff(S_T, K_1, K_2, position)

    if position == "long":
        return payoff - total_premium

    return payoff + total_premium

# ---------------------------------------------------------------------------------
# Protective Put + Covered Call

def protective_put_payoff(S_T, K, position="long"):
    """
    Long underlying + long put (long protective put).
    Short position returns the inverse payoff.
    """
    payoff = S_T + long_put_payoff(S_T, K)

    if position == "long":
        return payoff
    elif position == "short":
        return -payoff
    else:
        raise ValueError("position must be 'long' or 'short'")


def protective_put_pnl(S_T, K, initial_spot, premium, position="long"):
    if initial_spot <= 0 or premium < 0:
        raise ValueError("initial_spot must be positive and premium non-negative.")

    pnl = protective_put_payoff(S_T, K) - initial_spot - premium

    if position == "long":
        return pnl
    elif position == "short":
        return -pnl
    else:
        raise ValueError("position must be 'long' or 'short'")


def covered_call_payoff(S_T, K, position="long"):
    """
    Long underlying + short call (long covered call).
    Short position returns the inverse payoff.
    """
    payoff = S_T + short_call_payoff(S_T, K)

    if position == "long":
        return payoff
    elif position == "short":
        return -payoff
    else:
        raise ValueError("position must be 'long' or 'short'")


def covered_call_pnl(S_T, K, initial_spot, premium, position="long"):
    if initial_spot <= 0 or premium < 0:
        raise ValueError("initial_spot must be positive and premium non-negative.")

    pnl = covered_call_payoff(S_T, K) - initial_spot + premium

    if position == "long":
        return pnl
    elif position == "short":
        return -pnl
    else:
        raise ValueError("position must be 'long' or 'short'")



