import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class PostgreSQLLoader:
    """
    Utility class for loading Pandas DataFrames into PostgreSQL.
    """

    def __init__(self):
        self.engine = get_engine()

    def truncate_table(self, table_name: str):
        """
        Removes all rows from a table while keeping its structure.
        """
        with self.engine.begin() as connection:
            connection.execute(
                text(f"TRUNCATE TABLE {table_name} RESTART IDENTITY CASCADE;")
            )

        print(f"Table '{table_name}' truncated successfully.")

    def load_dataframe(
        self,
        dataframe: pd.DataFrame,
        table_name: str,
        if_exists: str = "append",
    ):
        dataframe.to_sql(
            table_name,
            self.engine,
            if_exists=if_exists,
            index=False,
            method="multi",
        )

        print(f"Loaded {len(dataframe)} records into '{table_name}'.")