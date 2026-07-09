import pandas as pd


def validate_procedures(dataframe: pd.DataFrame) -> None:
    if dataframe["procedure_code"].duplicated().any():
        raise ValueError("Duplicate procedure codes found.")

    if dataframe.isnull().any().any():
        raise ValueError("Null values found in procedures.")

    if (dataframe["average_cost"] <= 0).any():
        raise ValueError("Procedure average cost must be positive.")