import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine


class ProviderRepository:
    def __init__(self):
        self.engine = get_engine()

    def get_providers(self) -> pd.DataFrame:
        query = """
        SELECT
            provider_id,
            provider_type,
            specialty,
            network_status,
            quality_score
        FROM providers
        ORDER BY provider_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)