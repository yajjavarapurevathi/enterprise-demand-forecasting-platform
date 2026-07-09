import pandas as pd


REQUIRED_COLUMNS = [
    "member_id",
    "policy_type",
    "plan_name",
    "premium_amount",
    "deductible",
    "coverage_start_date",
    "coverage_end_date",
    "policy_status",
]


def validate_policies(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in policy data.")

    if (dataframe["premium_amount"] <= 0).any():
        raise ValueError("Premium amount must be positive.")

    if (dataframe["deductible"] < 0).any():
        raise ValueError("Deductible cannot be negative.")

    if (dataframe["coverage_end_date"] <= dataframe["coverage_start_date"]).any():
        raise ValueError("Coverage end date must be after coverage start date.")