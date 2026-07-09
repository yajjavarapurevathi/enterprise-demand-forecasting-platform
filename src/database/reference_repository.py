import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class ReferenceRepository:
    def __init__(self):
        self.engine = get_engine()

    def get_diagnoses(self) -> pd.DataFrame:
        query = """
        SELECT diagnosis_code
        FROM diagnoses
        ORDER BY diagnosis_code
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)

    def get_procedures(self) -> pd.DataFrame:
        query = """
        SELECT procedure_code, average_cost
        FROM procedures
        ORDER BY procedure_code
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)