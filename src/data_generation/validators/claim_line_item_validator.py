import pandas as pd


REQUIRED_COLUMNS = [
    "claim_line_id",
    "claim_id",
    "procedure_code",
    "diagnosis_code",
    "service_date",
    "units",
    "billed_amount",
    "approved_amount",
]


def validate_claim_line_items(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in claim line items.")

    if dataframe["claim_line_id"].duplicated().any():
        raise ValueError("Duplicate claim_line_id values found.")

    if (dataframe["units"] <= 0).any():
        raise ValueError("Units must be positive.")

    if (dataframe["billed_amount"] <= 0).any():
        raise ValueError("Billed amount must be positive.")

    if (dataframe["approved_amount"] < 0).any():
        raise ValueError("Approved amount cannot be negative.")