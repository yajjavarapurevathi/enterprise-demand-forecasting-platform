import pandas as pd


REQUIRED_COLUMNS = [
    "document_id",
    "document_type",
    "title",
    "source_system",
    "created_date",
    "storage_path",
    "access_level",
]


def validate_documents(dataframe: pd.DataFrame) -> None:

    missing_columns = set(REQUIRED_COLUMNS) - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if dataframe[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Null values found in documents.")

    if dataframe["document_id"].duplicated().any():
        raise ValueError("Duplicate document_id values found.")