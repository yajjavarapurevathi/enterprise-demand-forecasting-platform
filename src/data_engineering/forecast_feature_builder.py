import pandas as pd
from sqlalchemy import text

from src.database.connection import get_engine
from src.database.postgres_loader import PostgreSQLLoader

def build_forecast_features():
    engine = get_engine()

    query = """
    SELECT
        DATE_TRUNC(
                'month',
                claim_date
        )::DATE AS forecast_month,

        COUNT(claim_id) AS total_claims,
        SUM(billed_amount) AS total_billed_amount,
        SUM(approved_amount) AS total_approved_amount,
        AVG(risk_score) AS average_risk_score,

        COUNT(
            CASE
                WHEN fraud_flag = true
                THEN 1
            END
        ) AS fraud_claims,

        COUNT(
            CASE
                WHEN claim_status = 'APPROVED'
                THEN 1
            END
        ) AS approved_claims,

        COUNT(
            CASE
                WHEN claim_status = 'DENIED'
                THEN 1
            END
        ) AS denied_claims

    FROM claims

    GROUP BY
        forecast_month
    ORDER BY
        forecast_month
    """

    dataframe = pd.read_sql(
        text(query),
        engine,
    )
    print(dataframe.head())

    print(
        f"Generated forecast rows: {len(dataframe)}"
    )
    loader = PostgreSQLLoader()
    loader.truncate_table(
        "monthly_claim_forecast_features"
    )

    loader.load_dataframe(
        dataframe=dataframe,
        table_name="monthly_claim_forecast_features",

    )

    print(
        "Monthly forecast features created sucessfully"
    )

    return dataframe
if __name__ == "__main__":
    build_forecast_features()