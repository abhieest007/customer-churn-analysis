"""Clean the Telco data, hold back 1,000 "new" customers and save the rest to SQLite."""
import sqlite3
from contextlib import closing

import pandas as pd

df = pd.read_csv("data/telco.csv")

# TotalCharges is text because customers in their first month have a blank value.
total = pd.to_numeric(df["TotalCharges"], errors="coerce")
assert (df.loc[total.isna(), "tenure"] == 0).all(), "Blank TotalCharges for a customer with tenure"
df["TotalCharges"] = total.fillna(0)

assert df["customerID"].is_unique, "Duplicate customer IDs"
assert df.notna().all().all(), "Unexpected missing values"
assert set(df["Churn"]) == {"Yes", "No"}, "Unexpected Churn values"

new = df.sample(1000, random_state=42)  # held back to act as "new" customers
history = df.drop(new.index)

new.drop(columns="Churn").to_csv("data/new_customers.csv", index=False)
history.to_csv("data/customers.csv", index=False)  # for Power BI
with closing(sqlite3.connect("data/churn.db")) as con:
    history.to_sql("customers", con, if_exists="replace", index=False)

print(f"Historical customers: {len(history)}, held-back customers: {len(new)}")
