import pandas as pd


REQUIRED_COLUMNS = [
    "payment_id",
    "claim_id",
    "payment_date",
    "payment_amount",
    "payment_method",
    "payment_status",
]


def validate_payments(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in payment data.")

    if dataframe["payment_id"].duplicated().any():
        raise ValueError("Duplicate payment_id values found.")

    if (dataframe["payment_amount"] < 0).any():
        raise ValueError("Payment amount cannot be negative.")