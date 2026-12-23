"""Compare the project's logistic regression with a random forest on the same customers.

A check only: nothing else in the project uses the random forest.
"""
import sqlite3
from contextlib import closing

import joblib
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline

with closing(sqlite3.connect("data/churn.db")) as con:
    df = pd.read_sql("SELECT * FROM customers", con)
X = df.drop(columns=["customerID", "Churn"])
y = (df["Churn"] == "Yes").astype(int)
# Same split as train.py, so both models are tested on the same unseen customers.
X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=42)
folds = StratifiedKFold(5, shuffle=True, random_state=42)

logistic = joblib.load("output/model.joblib")
# The forest gets the same data preparation, and its settings are tuned on the training customers only.
forest = GridSearchCV(
    make_pipeline(clone(logistic[0]),
                  RandomForestClassifier(300, class_weight="balanced", random_state=42, n_jobs=-1)),
    {"randomforestclassifier__min_samples_leaf": [1, 5, 20, 40, 80, 160],
     "randomforestclassifier__max_features": ["sqrt", 0.3, 0.6]},
    scoring="roc_auc", cv=folds,
).fit(X_tr, y_tr)
print("Best forest settings:", forest.best_params_)

scores = {"Logistic regression": logistic.predict_proba(X_te)[:, 1],
          "Random forest": forest.predict_proba(X_te)[:, 1]}
cv_auc = {"Logistic regression": cross_val_score(clone(logistic), X_tr, y_tr, cv=folds, scoring="roc_auc").mean(),
          "Random forest": forest.best_score_}

# Flag the same number of customers with each model: as many as the logistic regression flags at 0.60.
n_flag = int((scores["Logistic regression"] >= 0.6).sum())
actual = y_te.to_numpy()
rows = []
for name, s in scores.items():
    caught = actual[np.argsort(-s)[:n_flag]].sum()
    rows.append({"model": name, "cv_auc": round(cv_auc[name], 3), "test_auc": round(roc_auc_score(actual, s), 3),
                 "customers_flagged": n_flag, "leavers_caught": int(caught),
                 "recall": round(caught / actual.sum(), 3), "precision": round(caught / n_flag, 3)})
table = pd.DataFrame(rows)
table.to_csv("output/model_comparison.csv", index=False)
print(table.to_string(index=False))

# Could the AUC gap be luck? Redraw the test customers 2,000 times and see how much the gap moves.
rng = np.random.default_rng(42)
gaps = []
for _ in range(2000):
    i = rng.integers(0, len(actual), len(actual))
    gaps.append(roc_auc_score(actual[i], scores["Random forest"][i])
                - roc_auc_score(actual[i], scores["Logistic regression"][i]))
low, high = np.percentile(gaps, [2.5, 97.5])
print(f"Forest minus logistic, test AUC: 95% range {low:+.3f} to {high:+.3f}")
