import pandas as pd


REQUIRED_COLUMNS = [
    "claim_id",
    "member_id",
    "provider_id",
    "policy_id",
    "claim_date",
    "claim_type",
    "claim_status",
    "billed_amount",
    "approved_amount",
    "fraud_flag",
    "risk_score",
]


def validate_claims(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in required claim fields.")

    if dataframe["claim_id"].duplicated().any():
        raise ValueError("Duplicate claim_id values found.")

    if (dataframe["billed_amount"] <= 0).any():
        raise ValueError("Billed amount must be positive.")

    if (dataframe["approved_amount"] < 0).any():
        raise ValueError("Approved amount cannot be negative.")

    if not dataframe["risk_score"].between(0, 100).all():
        raise ValueError("Risk score must be between 0 and 100.")