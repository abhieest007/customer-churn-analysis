"""Which offer each customer gets. Shared by score.py and choose_cutoff.py."""

ONBOARDING = "First-year onboarding call"
DISCOUNT = "Offer annual plan discount"
CHECK_IN = "Courtesy check-in"


def suggest_action(df):
    # Later rules win: a first-year customer gets the onboarding call whatever their contract.
    action = df["Contract"].map(lambda c: DISCOUNT if c == "Month-to-month" else CHECK_IN)
    return action.mask(df["tenure"] <= 12, ONBOARDING)
