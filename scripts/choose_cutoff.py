"""Find the risk score cut-off that makes the most profit for each paid offer.

Run after train.py. Save rates, costs and margin come from the Assumptions sheet of
output/cost_benefit.xlsx. The cut-off is chosen on the training customers, then checked
on the test customers, so the result is not flattered by the data that chose it.
"""
import sqlite3
from contextlib import closing

import joblib
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split

from rules import DISCOUNT, ONBOARDING, suggest_action

sheet = openpyxl.load_workbook("output/cost_benefit.xlsx")["Assumptions"]
CASES = {"low": "C", "middle": "D", "high": "E"}


def net_benefit(customers, left, offer, case):
    """Profit kept minus cost of the offer, for each customer."""
    save, months, margin, discount, accept, call_cost = (
        sheet[f"{CASES[case]}{row}"].value for row in range(11, 17)
    )
    charge = customers["MonthlyCharges"]
    kept = left * save * charge * months * margin
    cost = call_cost if offer == ONBOARDING else accept * charge * discount * 12
    return kept - cost


with closing(sqlite3.connect("data/churn.db")) as con:
    df = pd.read_sql("SELECT * FROM customers", con)
X = df.drop(columns=["customerID", "Churn"])
y = (df["Churn"] == "Yes").astype(int)
# Same split as train.py, so the test customers are still unseen.
X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=42)

model = joblib.load("output/model.joblib")
# Each training customer is scored by a model that did not see them.
folds = StratifiedKFold(5, shuffle=True, random_state=42)
tr_scores = cross_val_predict(model, X_tr, y_tr, cv=folds, method="predict_proba")[:, 1]
te_scores = model.predict_proba(X_te)[:, 1]
tr_action, te_action = suggest_action(X_tr), suggest_action(X_te)

rows = []
for offer in (ONBOARDING, DISCOUNT):
    tr_net = net_benefit(X_tr, y_tr, offer, "middle")
    for cutoff in np.arange(5, 100, 5) / 100:
        chosen = (te_action == offer) & (te_scores >= cutoff)
        rows.append({
            "offer": offer,
            "cutoff": cutoff,
            "train_net_middle": round(tr_net[(tr_action == offer) & (tr_scores >= cutoff)].sum()),
            "test_customers": int(chosen.sum()),
            "test_leavers": int(y_te[chosen].sum()),
            **{f"test_net_{c}": round(net_benefit(X_te, y_te, offer, c)[chosen].sum()) for c in CASES},
        })
table = pd.DataFrame(rows)
table.to_csv("output/cutoff_profit.csv", index=False)
best = table.loc[table.groupby("offer", sort=False)["train_net_middle"].idxmax()]
print(best.to_string(index=False))

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
for ax, (offer, part), top in zip(axes, table.groupby("offer", sort=False), best.itertuples()):
    ax.axhline(0, color="#8A94A6", linewidth=1)
    ax.plot(part["cutoff"], part["train_net_middle"], color="#2F6FED", linewidth=2)
    ax.plot(top.cutoff, top.train_net_middle, "o", color="#F2603C", markersize=9)
    ax.annotate(f"Best: {top.cutoff:.2f}\n${top.train_net_middle:,.0f}", (top.cutoff, top.train_net_middle),
                xytext=(0, 12), textcoords="offset points", ha="center", color="#16213D")
    ax.set_title(offer, loc="left", color="#16213D")
    ax.set_xlabel("Risk score cut-off")
    ax.yaxis.set_major_formatter(lambda v, _: f"-${-v:,.0f}" if v < 0 else f"${v:,.0f}")
    ax.margins(y=0.2)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Net benefit, middle case")
fig.tight_layout()
fig.savefig("docs/cutoff_profit.png", dpi=150)
