import pandas as pd
from sqlalchemy import text

from src.database.connection import get_engine
from src.database.postgres_loader import PostgreSQLLoader


def build_member_features():

    engine = get_engine()

    query = """
    SELECT
        m.member_id,

        m.risk_tier,
        m.member_status,
        m.state,

        COUNT(DISTINCT c.claim_id) AS total_claims,

        COALESCE(
            SUM(c.billed_amount),
            0
        ) AS total_billed_amount,

        COALESCE(
            SUM(c.approved_amount),
            0
        ) AS total_approved_amount,

        COALESCE(
            AVG(c.risk_score),
            0
        ) AS average_claim_risk,

        COUNT(
            CASE 
                WHEN c.fraud_flag = true
                THEN 1
            END
        ) AS fraud_claim_count,

        COUNT(
            DISTINCT ci.interaction_id
        ) AS total_interactions,

        COALESCE(
            AVG(ci.sentiment_score),
            0
        ) AS average_sentiment_score

    FROM members m

    LEFT JOIN claims c
        ON m.member_id = c.member_id

    LEFT JOIN customer_interactions ci
        ON m.member_id = ci.member_id

    GROUP BY
        m.member_id,
        m.risk_tier,
        m.member_status,
        m.state
    """

    dataframe = pd.read_sql(text(query), engine)

    print(dataframe.head())
    print(f"Generated member feature rows: {len(dataframe)}")

    loader = PostgreSQLLoader()

    loader.truncate_table("member_risk_features")

    loader.load_dataframe(
        dataframe=dataframe,
        table_name="member_risk_features",
    )

    print("Member risk features created successfully.")

    return dataframe


if __name__ == "__main__":
    build_member_features()