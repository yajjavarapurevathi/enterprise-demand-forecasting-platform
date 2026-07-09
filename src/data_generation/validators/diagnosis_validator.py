import pandas as pd


def validate_diagnoses(dataframe: pd.DataFrame) -> None:
    if dataframe["diagnosis_code"].duplicated().any():
        raise ValueError("Duplicate diagnosis codes found.")

    if dataframe.isnull().any().any():
        raise ValueError("Null values found in diagnoses.")