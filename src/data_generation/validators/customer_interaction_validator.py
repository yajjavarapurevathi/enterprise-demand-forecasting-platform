import pandas as pd


REQUIRED_COLUMNS = [
    "interaction_id",
    "member_id",
    "interaction_date",
    "interaction_channel",
    "interaction_reason",
    "sentiment_score",
    "resolution_status",
]


def validate_customer_interactions(dataframe: pd.DataFrame) -> None:
    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in customer interactions.")

    if dataframe["interaction_id"].duplicated().any():
        raise ValueError("Duplicate interaction_id values found.")

    if not dataframe["sentiment_score"].between(-1.0, 1.0).all():
        raise ValueError("Sentiment score must be between -1.0 and 1.0.")