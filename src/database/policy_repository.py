import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class PolicyRepository:
    def __init__(self):
        self.engine = get_engine()

    def get_policies(self) -> pd.DataFrame:
        query = """
        SELECT
            policy_id,
            member_id,
            policy_type,
            plan_name,
            deductible,
            policy_status
        FROM policies
        ORDER BY policy_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)