import pandas as pd
from sqlalchemy import text

from src.database.connection import get_engine


class MemberRepository:

    def __init__(self):
        self.engine = get_engine()

    def get_members(self) -> pd.DataFrame:
        query = """
        SELECT
            member_id,
            first_name,
            last_name,
            risk_tier
        FROM members
        ORDER BY member_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)