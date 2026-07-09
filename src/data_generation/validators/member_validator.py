import pandas as pd


REQUIRED_COLUMNS = [
    "member_id",
    "first_name",
    "last_name",
    "email",
    "phone_number",
    "date_of_birth",
    "gender",
    "city",
    "state",
    "enrollment_date",
    "member_status",
    "risk_tier",
]


def validate_members(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe["member_id"].duplicated().any():
        raise ValueError("Duplicate member_id values found.")

    if dataframe["email"].duplicated().any():
        raise ValueError("Duplicate email values found.")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in required columns.")