import pandas as pd
from sqlalchemy import text

from src.database.connection import get_engine
from src.database.postgres_loader import PostgreSQLLoader

def build_claims_analytics():
    engine = get_engine()

    query = """
SELECT
    c.claim_id,
    c.member_id,

    m.risk_tier,
    m.state,

    p.plan_name,
    p.policy_type,

    pr.provider_type,
    pr.network_status,
    pr.quality_score,

    c.claim_status,
    c.billed_amount,
    c.approved_amount,
    c.fraud_flag,
    c.risk_score,

    pay.payment_amount,
    pay.payment_status,

    COUNT(cli.claim_line_id) AS number_of_services

FROM claims c

JOIN members m
    ON c.member_id = m.member_id

JOIN policies p
    ON c.policy_id = p.policy_id

JOIN providers pr
    ON c.provider_id = pr.provider_id

LEFT JOIN payments pay
    ON c.claim_id = pay.claim_id

LEFT JOIN claim_line_items cli
    ON c.claim_id = cli.claim_id

GROUP BY
    c.claim_id,
    c.member_id,
    m.risk_tier,
    m.state,
    p.plan_name,
    p.policy_type,
    pr.provider_type,
    pr.network_status,
    pr.quality_score,
    c.claim_status,
    c.billed_amount,
    c.approved_amount,
    c.fraud_flag,
    c.risk_score,
    pay.payment_amount,
    pay.payment_status
"""

    dataframe = pd.read_sql(text(query), engine)

    print(dataframe.head())
    print(f"Generated analytics rows: {len(dataframe)}")

    loader = PostgreSQLLoader()

    loader.truncate_table("claims_analytics_summary")

    loader.load_dataframe(
    dataframe=dataframe,
    table_name="claims_analytics_summary",
)

    print("Claims analytics table created successfully.")

    return dataframe
if __name__ == "__main__":
    build_claims_analytics()