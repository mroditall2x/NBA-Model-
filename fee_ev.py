"""Fee-adjusted EV for prediction-market plays (Kalshi / Novig).  SHADOW ONLY - not wired into run_day.py.

Idea (from @jasperbellx's 30 Nov 2026 prediction-markets post): Kalshi's taker fee is
    fee per contract = rate * p * (1 - p)      (rate 0.07 per the post; e.g. 100 contracts at 50c = $1.75)
It is largest on coin-flip prices, so a thin edge near 50c can vanish once you pay it.

A contract at price c (dollars) pays $1. Treat the book's American odds as the price you'd pay
(c = implied prob of that side, vig left in). Per $1 staked:
    no fee:   win -> 1/c - 1
    taker:    win -> 1/(c + fee) - 1          lose -> -1
Kalshi rounds the fee up to the next cent per order; ignored here (tiny on a 1-unit stake).
"""
FEE_RATE = {
    'kalshi_taker': 0.07,   # per the post (Kalshi standard taker rate)
    'kalshi_maker': 0.0,    # resting limit order; check the market - some Kalshi markets charge makers
    'novig': 0.0,           # UNVERIFIED - set the real rate before trusting Novig numbers
}

def price_from_american(a):
    a = float(a)
    return 100 / (a + 100) if a > 0 else -a / (-a + 100)

def fee_per_contract(c, rate):
    return rate * c * (1 - c)

def ev(p, american, rate=0.0):
    """EV per $1 at model chance p, buying at the book's price, paying `rate` taker fee."""
    c = price_from_american(american)
    return round(p / (c + fee_per_contract(c, rate)) - 1, 4)

def profit_if_win(american, rate=0.0):
    c = price_from_american(american)
    return 1 / (c + fee_per_contract(c, rate)) - 1

def passes(p, american, rate=FEE_RATE['kalshi_taker']):
    """Same EV+ bar as run_day.py (8% on plus money, 5% on minus money, p >= .25), but after the fee."""
    return ev(p, american, rate) >= (0.08 if american > 0 else 0.05) and p >= 0.25
