import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class ClaimRepository:
    def __init__(self):
        self.engine = get_engine()

    def get_claims(self) -> pd.DataFrame:
        query = """
        SELECT
            claim_id,
            claim_date,
            claim_status,
            billed_amount,
            approved_amount
        FROM claims
        ORDER BY claim_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)