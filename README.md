# Customer churn: why customers leave and what to do about it

An end-to-end business and data analysis project using Python, SQL, Excel and Power BI.

## The problem

A subscription telecom company is losing customers and the monthly revenue they bring. It needs to know who is likely to leave, what they have in common, and which retention offers are worth paying for.

The company and stakeholders are fictional. The data is the public [Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) sample from Kaggle.

## Key findings

From 6,043 historical customers:

- **26.5% of customers left**, taking $119,088 in monthly revenue with them.
- **Month-to-month customers churned at 42.8%**, against 11.5% on one-year and 2.8% on two-year contracts.
- **First-year customers churned at 47.5%**, against 9.8% after four years.
- **Customers with internet but no tech support churned at 41.3%**, against 15.4% of those with it.

These are links, not proof of cause.

## The risk model

A logistic regression ranks customers by risk. On 1,511 test customers it had not seen:

| Measure | One cut-off of 0.60 | Cut-offs chosen by profit |
|---|---|---|
| Recall: share of leavers caught | 67.6% | 59.1% |
| Precision: share of flagged customers who left | 54.0% | 60.3% |
| Net benefit of the two offers, middle case | $3,187 | **$4,064** |

The AUC, which measures ranking quality at any cut-off, is 0.83. Guessing would score 0.5.

**Compared with a random forest:** on the same test customers it was a tie. With each model flagging 502 customers, both caught 271 leavers, and the AUC was 0.830 for logistic regression against 0.828. I kept the logistic regression because it is easier to explain.

**The call list uses the profit-based cut-offs:** 0.60 for onboarding calls and 0.75 for discounts. The discount also goes to people who would have stayed, so it only pays when at least half of those offered it would really leave. [How the cut-offs were chosen](docs/call_cutoffs.md)

![Net benefit at each cut-off](docs/cutoff_profit.png)

## Recommendations

These figures are for offering each action to everyone in its target group, before using risk scores.

| Offer | Net benefit, low case | Middle case | High case |
|---|---|---|---|
| First-year onboarding calls | -$5,230 | **$2,576** | $12,985 |
| Annual plan discount | -$15,236 | -$6,053 | $6,192 |
| Tech support trial | -$8,064 | -$6,023 | -$3,301 |

1. **Pilot onboarding calls for first-year customers**, with a control group to measure the real save rate. The [test plan](docs/onboarding_test_plan.md) needs about 1,020 customers in each group.
2. **Limit the annual plan discount** to a small test with customers who score 0.75 or more. Offered more widely, it loses money in the middle case.
3. **Do not fund the tech support trial** for customers already on contracts.

The save rates, costs and 40% margin are assumptions. Change them in `output/cost_benefit.xlsx` and the results update.

## Dashboard

![Overview page](dashboard/screenshots/overview.png)
![Drivers page](dashboard/screenshots/drivers.png)
![Action list page](dashboard/screenshots/action_list.png)

## Improved customer journey

![Process map with a weekly risk check and retention call](docs/process_map_improved.png)

The [current journey](docs/process_map_current.png) has no check before a customer cancels.

## How to run it

1. Install Python 3.13, then run `pip install pandas scikit-learn matplotlib joblib openpyxl jupyter`.
2. Download the dataset from Kaggle and save it as `data/telco.csv`.
3. From the project folder, run:

```
python scripts/clean.py
python scripts/train.py
python scripts/compare_models.py
python scripts/choose_cutoff.py
python scripts/sample_size.py
python scripts/score.py
```

4. Open `dashboard/churn.pbip` in Power BI Desktop. Under Transform data > Edit parameters, set `ProjectFolder` to your project folder, then select Refresh.

5. Optional: in Windows Task Scheduler, run `scripts\score.py` weekly with the project folder as the start folder. Each run scores `data/new_customers.csv` and replaces the call list.

## What is in each folder

| Folder | Contents |
|---|---|
| `docs` | Problem statement, stakeholders, scope and KPIs, user stories, process maps, data dictionary, call cut-offs, onboarding test plan |
| `sql` | The queries behind the findings |
| `notebooks` | Charts with a business reading of each |
| `scripts` | Cleaning, training, comparing models, choosing cut-offs, test sample size and scoring |
| `output` | Model, test results, profit at each cut-off, call list and cost-benefit workbook |
| `dashboard` | Power BI project and screenshots |

## Limitations

- The data is a public sample and a single snapshot without dates, so it cannot show trends.
- The 1,000 "new" customers on the call list come from the same snapshot. Some had already left.
- Savings are estimates, not measured results.
- Risk scores rank customers. They are not exact probabilities.
