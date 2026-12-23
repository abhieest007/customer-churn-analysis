"""Train a logistic regression that ranks customers by churn risk, and test it on unseen data."""
import sqlite3
from contextlib import closing

import joblib
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

with closing(sqlite3.connect("data/churn.db")) as con:
    df = pd.read_sql("SELECT * FROM customers", con)

X = df.drop(columns=["customerID", "Churn"])
y = (df["Churn"] == "Yes").astype(int)
num = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]
cat = [c for c in X.columns if c not in num]

prep = make_column_transformer(
    (StandardScaler(), num),
    (OneHotEncoder(handle_unknown="ignore"), cat),
)
# "balanced" gives churners more weight, so scores rank risk but are not exact probabilities.
model = make_pipeline(prep, LogisticRegression(max_iter=1000, class_weight="balanced"))

X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=42)
model.fit(X_tr, y_tr)
scores = model.predict_proba(X_te)[:, 1]

rows = []
for cutoff in (0.5, 0.6, 0.7):
    flagged = scores >= cutoff
    rows.append({
        "cutoff": cutoff,
        "customers_flagged": int(flagged.sum()),
        "recall": round(recall_score(y_te, flagged), 3),
        "precision": round(precision_score(y_te, flagged), 3),
    })
metrics = pd.DataFrame(rows)
metrics["auc"] = round(roc_auc_score(y_te, scores), 3)
metrics["test_customers"] = len(y_te)
metrics["test_churners"] = int(y_te.sum())

metrics.to_csv("output/model_metrics.csv", index=False)
joblib.dump(model, "output/model.joblib")
print(metrics.to_string(index=False))
