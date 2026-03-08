import pandas as pd


def gender_risk(df):
    table = pd.crosstab(df["sex"], df["income"], normalize="index") * 100

    male_high = table.loc["Male", ">50K"]
    female_high = table.loc["Female", ">50K"]

    difference = abs(male_high - female_high)

    return difference


def race_risk(df):
    table = pd.crosstab(df["race"], df["income"], normalize="index") * 100

    high_income_rates = table[">50K"]

    difference = high_income_rates.max() - high_income_rates.min()

    return difference


def age_risk(df):
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 25, 40, 60, 100],
        labels=["Young", "Adult", "Senior", "Old"]
    )

    table = pd.crosstab(df["age_group"], df["income"], normalize="index") * 100

    high_income_rates = table[">50K"]

    difference = high_income_rates.max() - high_income_rates.min()

    return difference


def calculate_ethics_score(df):

    g = gender_risk(df)
    r = race_risk(df)
    a = age_risk(df)

    risk_value = (g + r + a) / 3

    score = 100 - risk_value

    if score < 0:
        score = 0

    return round(score, 2), g, r, a


if __name__ == "__main__":

    df = pd.read_csv("adult.csv")

    df.columns = df.columns.str.replace('.', '_', regex=False)

    score, g, r, a = calculate_ethics_score(df)

    print("\nETHICAL RISK ANALYSIS")
    print("----------------------")

    print("Gender Bias Difference:", round(g,2))
    print("Race Bias Difference:", round(r,2))
    print("Age Bias Difference:", round(a,2))

    print("\nEthical Risk Score:", score, "/100")