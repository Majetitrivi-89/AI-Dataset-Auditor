import pandas as pd


def detect_gender_bias(df):
    print("\nGENDER BIAS ANALYSIS")
    print("----------------------")

    result = pd.crosstab(df["sex"], df["income"], normalize="index") * 100
    print(result)


def detect_race_bias(df):
    print("\nRACE BIAS ANALYSIS")
    print("----------------------")

    result = pd.crosstab(df["race"], df["income"], normalize="index") * 100
    print(result)


def detect_age_bias(df):
    print("\nAGE BIAS ANALYSIS")
    print("----------------------")

    # create age groups
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 25, 40, 60, 100],
        labels=["Young", "Adult", "Senior", "Old"]
    )

    result = pd.crosstab(df["age_group"], df["income"], normalize="index") * 100
    print(result)


if __name__ == "__main__":

    df = pd.read_csv("adult.csv")

    # fix column names if needed
    df.columns = df.columns.str.replace('.', '_', regex=False)

    detect_gender_bias(df)
    detect_race_bias(df)
    detect_age_bias(df)