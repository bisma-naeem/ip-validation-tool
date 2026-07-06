import pandas as pd


def load_dataset(file_path):
    """
    Load the CSV dataset and calculate summary statistics.
    """

    df = pd.read_csv(file_path)

    total = len(df)
    passed = len(df[df["Status"] == "Pass"])
    failed = len(df[df["Status"] == "Fail"])
    failure_rate = round((failed / total) * 100, 2)

    return {
        "dataframe": df,
        "total": total,
        "passed": passed,
        "failed": failed,
        "failure_rate": failure_rate
    }