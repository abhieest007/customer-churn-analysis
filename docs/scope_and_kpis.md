# Scope and success measures

## Scope

| In scope | Out of scope |
|---|---|
| Analysis of churn patterns | Integration with live company systems |
| Risk scoring | Sending offers to customers |
| Power BI dashboard | |
| Recommendations with cost-benefit | |

## KPIs

| KPI | Definition |
|---|---|
| Churn rate | Customers with `Churn = Yes` ÷ all customers |
| Monthly revenue lost | Sum of `MonthlyCharges` for customers with `Churn = Yes` |
| Revenue at risk | Sum of `MonthlyCharges` for customers on the call list |
| Churners caught (recall) | Churners the model flags ÷ all real churners, on test data |

The first two are measured on the historical customers. Revenue at risk is measured on the 1,000 customers held back to act as "new" ones.

## Assumptions

- The call list is refreshed weekly, and the support team works through it daily.
- A customer goes on the call list at a risk score of 0.60 or more for an onboarding call, and 0.75 or more for a discount. These are the most profitable cut-offs under the middle-case assumptions. See [call_cutoffs.md](call_cutoffs.md).
