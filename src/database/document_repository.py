import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class DocumentRepository:

    def __init__(self):
        self.engine = get_engine()

    def get_members_and_claims(self) -> pd.DataFrame:

        query = """
        SELECT
            m.member_id,
            c.claim_id
        FROM members m
        LEFT JOIN claims c
        ON m.member_id = c.member_id
        ORDER BY m.member_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)