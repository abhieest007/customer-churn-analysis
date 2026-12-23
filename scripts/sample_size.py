"""How many customers the onboarding call test needs. Uses the first-year customers train.py kept for testing."""
from statistics import NormalDist

import pandas as pd

from rules import ONBOARDING

CUTOFF = 0.6
table = pd.read_csv("output/cutoff_profit.csv")
row = table[(table["offer"] == ONBOARDING) & (table["cutoff"].round(2) == CUTOFF)].iloc[0]
base = row["test_leavers"] / row["test_customers"]  # share who leave without a call

# Two-sided test at the 5% level, with an 80% chance of spotting a real effect.
z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
print(f"Leave without a call: {base:.1%}")
for save in (0.05, 0.10, 0.20, 0.30):
    called = base * (1 - save)
    n = z**2 * (base * (1 - base) + called * (1 - called)) / (base - called) ** 2
    print(f"Save rate {save:.0%}: {base:.1%} -> {called:.1%}, {n:,.0f} customers in each group")

calls_cost = 8 * row["test_customers"]
print(f"Break-even save rate, middle case: {0.10 * calls_cost / (row['test_net_middle'] + calls_cost):.1%}")
