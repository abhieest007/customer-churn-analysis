# Test plan: first-year onboarding calls

The cost-benefit sheet assumes that calls save 10% of the customers who would have left. Nobody has measured that. This test would.

> The company is fictional, so this test has not been run.

## The question

Do two short onboarding calls make high-risk first-year customers less likely to leave?

## The design

| Part | Choice |
|---|---|
| Who takes part | Customers in their first 12 months with a risk score of 0.60 or more |
| Call group | Half of them, chosen at random, get two short calls |
| Comparison group | The other half get the normal service and no call |
| Main measure | Share of each group that has left after 90 days |
| Other measures | Net benefit, complaints and minutes per call |
| Cost of the calls | $8 per customer, or $8,160 for 1,020 customers |

Choosing at random matters most. It makes the groups alike, so a difference in leaving can be put down to the calls. If the team picked whom to call, they might pick the friendliest customers.

## How many customers

In the test data, 61.1% of customers like these left. The number needed depends on how well the calls work:

| Would-be leavers saved | Share who leave | Customers in each group |
|---|---|---|
| 5% (low case) | 61.1% to 58.1% | 4,042 |
| **10% (middle case)** | **61.1% to 55.0%** | **1,019** |
| 20% (high case) | 61.1% to 48.9% | 256 |
| 30% | 61.1% to 42.8% | 113 |

I would plan for the middle case: about 1,020 in each group, 2,040 in total. That gives an 80% chance of spotting the effect if it is real, and a 5% risk of seeing an effect that is not there.

The current call list has only 196 of these customers, or 98 in each group. That could only show a save rate of about 30% or more. The company would need to add new customers to the test each week until it reaches 2,040.

The figures come from `scripts/sample_size.py`.

## Deciding what to do

The calls pay for themselves if they save at least 3.8% of would-be leavers, using the middle-case margin and 12 extra months.

| Result | Decision |
|---|---|
| Fewer leave in the call group, the difference is statistically significant, and the save rate is above 3.8% | Call all high-risk first-year customers |
| No clear difference | Do not roll out. Report the range of effects the data allows |
| More leave in the call group, or complaints rise | Stop and review the calls |

## Rules that keep it fair

1. Set the group size, measure and end date before starting.
2. Count everyone in the group they were given, even if they never picked up. Leaving them out would make the calls look better than they are.
3. Do not stop early because the first results look good.
4. Give neither group any other new offer during the test.

## Before starting

The data has no dates, so 61.1% is not a 90-day rate. The first step is to measure how many of these customers leave in 90 days, then work out the group size again. A lower rate would need more customers.
