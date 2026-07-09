import pandas as pd
from sqlalchemy import text
from src.database.connection import get_engine

class PaymentRepository:
    def __init__(self):
        self.engine = get_engine()
    
    def get_claims_for_payment(self) -> pd.DataFrame:
        query = """
        SELECT 
            claim_id,
            claim_status,
            approved_amount
        FROM claims
        ORDER BY claim_id
        """

        with self.engine.connect() as connection:
            return pd.read_sql(text(query), connection)