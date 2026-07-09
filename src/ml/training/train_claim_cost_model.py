import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    r2_score,
)

from src.database.connection import get_engine


def train_claim_cost_model():

    engine = get_engine()

    dataframe = pd.read_sql(
        """
        SELECT *
        FROM claims_analytics_summary
        """,
        engine,
    )


    features = [
        "risk_tier",
        "policy_type",
        "provider_type",
        "network_status",
        "quality_score",
        "billed_amount",
        "risk_score",
        "number_of_services",
    ]

    target = "approved_amount"


    X = dataframe[features]
    y = dataframe[target]


    categorical_features = [
        "risk_tier",
        "policy_type",
        "provider_type",
        "network_status",
    ]


    numeric_features = [
        "quality_score",
        "billed_amount",
        "risk_score",
        "number_of_services",
    ]


    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(
                    handle_unknown="ignore",
                ),
                categorical_features,
            ),
            (
                "numeric",
                "passthrough",
                numeric_features,
            ),
        ]
    )


    model = RandomForestRegressor(
        n_estimators=150,
        random_state=42,
    )


    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )


    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )


    pipeline.fit(
        X_train,
        y_train,
    )


    predictions = pipeline.predict(
        X_test
    )


    print(
        "MAE:",
        mean_absolute_error(
            y_test,
            predictions,
        )
    )

    print(
        "R2 Score:",
        r2_score(
            y_test,
            predictions,
        )
    )


    os.makedirs(
        "models",
        exist_ok=True,
    )


    joblib.dump(
        pipeline,
        "models/claim_cost_model.pkl",
    )


    print(
        "Claim cost model saved successfully."
    )


if __name__ == "__main__":
    train_claim_cost_model()