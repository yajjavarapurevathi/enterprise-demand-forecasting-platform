import pandas as pd


REQUIRED_COLUMNS = [
    "provider_id",
    "provider_name",
    "provider_type",
    "specialty",
    "city",
    "state",
    "network_status",
    "quality_score",
]


def validate_providers(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in provider data.")

    if dataframe["provider_id"].duplicated().any():
        raise ValueError("Duplicate provider_id values found.")

    if not dataframe["quality_score"].between(3.0, 5.0).all():
        raise ValueError("Provider quality_score must be between 3.0 and 5.0.")