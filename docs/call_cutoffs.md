# Choosing the call cut-offs by profit

The model gives every customer a risk score from 0 to 1. The cut-off decides how high a score must be before the company acts. I first used 0.60 for everyone. This page replaces that with the cut-off that makes the most money for each offer.

## Result

| Offer | Cut-off | Customers on the call list |
|---|---|---|
| First-year onboarding call | 0.60 | 196 |
| Annual plan discount | 0.75 (was 0.60) | 73 (was 138) |
| Courtesy check-in | 0.60, not tuned because it has no costed offer | 2 |

![Net benefit at each cut-off, for both offers](cutoff_profit.png)

## Why the two offers differ

**Onboarding call.** Each call costs $8, so a missed leaver usually costs more than a wasted call. Profit is nearly flat between 0.50 and 0.65, so 0.60 is a safe choice.

**Annual plan discount.** People who would have stayed also take the discount, and that is lost money. With the middle-case assumptions:

- Offering it costs, on average, 0.24 of one monthly bill per customer: 20% accept x 10% off x 12 months.
- Saving a leaver keeps 4.8 monthly bills of profit: 12 months x 40% margin. With a 10% save rate, that is 0.48 of a bill per leaver.
- So at least half of the customers offered it (0.24 / 0.48) must be real leavers. At 0.60, only 44% were. At 0.75, 58% were.

## Check on customers the model had not seen

I chose the cut-offs on the 4,532 training customers, then checked them on the 1,511 test customers.

| Net benefit on test customers | Low case | Middle case | High case |
|---|---|---|---|
| Onboarding calls at 0.60 | -$785 | $3,651 | $9,566 |
| Discount at 0.60 | -$3,574 | -$464 | $3,684 |
| Discount at 0.75 | -$1,681 | $413 | $3,204 |

In the middle case, the two offers together make $4,064 instead of $3,187. The full table is in `output/cutoff_profit.csv`.

## What it costs in accuracy

| On test customers | One cut-off of 0.60 | A cut-off for each offer |
|---|---|---|
| Customers flagged | 502 | 393 |
| Leavers caught (recall) | 67.6% | 59.1% |
| Flagged customers who left (precision) | 54.0% | 60.3% |

The new rule catches fewer leavers and makes more money, because some leavers cost more to chase than they are worth.

## Limits

- The save rates, costs and margin are assumptions. In the low case, both offers still lose money.
- The discount's gain is small and could be chance, so it should only be a small test.
- The calculation assumes the same save rate at every risk score. Real customers may differ.

To redo it with new assumptions, change `output/cost_benefit.xlsx`, run `python scripts/choose_cutoff.py`, and copy the best cut-offs into `scripts/score.py`.
