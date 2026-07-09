import pandas as pd
from sqlalchemy import text

from src.database.connection import get_engine
from src.database.postgres_loader import PostgreSQLLoader


def build_provider_features():

    engine = get_engine()

    query = """
    SELECT
        pr.provider_id,
        pr.provider_type,
        pr.specialty,
        pr.network_status,
        pr.quality_score,

        COUNT(c.claim_id) AS total_claims,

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

        COALESCE(
            AVG(
                CASE
                    WHEN c.claim_status = 'APPROVED'
                    THEN 1
                    ELSE 0
                END
            ),
            0
        ) AS approval_rate

    FROM providers pr

    LEFT JOIN claims c
        ON pr.provider_id = c.provider_id

    GROUP BY
        pr.provider_id,
        pr.provider_type,
        pr.specialty,
        pr.network_status,
        pr.quality_score
    """

    dataframe = pd.read_sql(text(query), engine)

    print(dataframe.head())
    print(f"Generated provider feature rows: {len(dataframe)}")

    loader = PostgreSQLLoader()

    loader.truncate_table("provider_performance_features")

    loader.load_dataframe(
        dataframe=dataframe,
        table_name="provider_performance_features",
    )

    print("Provider performance features created successfully.")

    return dataframe


if __name__ == "__main__":
    build_provider_features()