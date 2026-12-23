"""Score new customers and write the ranked call list. Safe to schedule weekly."""
import joblib
import pandas as pd

from rules import CHECK_IN, DISCOUNT, ONBOARDING, suggest_action

# The first two make the most profit in choose_cutoff.py. Check-ins have no costed offer, so they stay at 0.6.
CUTOFFS = {ONBOARDING: 0.60, DISCOUNT: 0.75, CHECK_IN: 0.60}

df = pd.read_csv("data/new_customers.csv")
model = joblib.load("output/model.joblib")
features = list(model.feature_names_in_)

# Stop before writing anything, so a bad file never replaces the last good list.
missing = set(features + ["customerID"]) - set(df.columns)
if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")
if not df["customerID"].is_unique:
    raise ValueError("Duplicate customer IDs")

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
df["risk_score"] = model.predict_proba(df[features])[:, 1].round(3)

df["action"] = suggest_action(df)

calls = df[df["risk_score"] >= df["action"].map(CUTOFFS)].sort_values("risk_score", ascending=False)
calls[["customerID", "risk_score", "MonthlyCharges", "Contract", "tenure", "action"]].to_csv(
    "output/call_list.csv", index=False
)
print(f"{len(calls)} of {len(df)} customers on the call list, "
      f"${calls['MonthlyCharges'].sum():,.0f} monthly revenue at risk")
