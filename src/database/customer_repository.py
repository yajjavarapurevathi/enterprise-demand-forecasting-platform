import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class CustomerRepository:

    def __init__(self):
        self.engine = get_engine()

    def get_members_for_interactions(self) -> pd.DataFrame:

        query = """
        SELECT
            member_id
        FROM members
        ORDER BY member_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)