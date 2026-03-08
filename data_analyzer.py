import pandas as pd

# Load dataset
def load_dataset(path):
    df = pd.read_csv(path)
    return df


# Dataset summary
def dataset_summary(df):
    print("\nDATASET SUMMARY")
    print("----------------")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("\nColumn Names:")
    print(list(df.columns))


# Missing values check
def missing_values(df):
    print("\nMISSING VALUES")
    print("----------------")
    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values found")
    else:
        print(missing)


# Column type inspection
def column_types(df):
    print("\nCOLUMN TYPES")
    print("----------------")
    print(df.dtypes)


# Class imbalance detection
def class_distribution(df, target_column):
    print("\nCLASS DISTRIBUTION")
    print("----------------")
    distribution = df[target_column].value_counts(normalize=True) * 100
    print(distribution)


# Run analysis directly
if __name__ == "__main__":

    # change path if needed
    dataset_path = "adult.csv"

    df = load_dataset(dataset_path)

    dataset_summary(df)
    missing_values(df)
    column_types(df)

    # target column for Adult dataset
    class_distribution(df, "income")