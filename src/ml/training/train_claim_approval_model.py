import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import classification_report

from src.database.connection import get_engine


def train_claim_approval_model():

    engine = get_engine()

    query = """
    SELECT *
    FROM claims_analytics_summary
    """

    dataframe = pd.read_sql(
        query,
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

    target = "claim_status"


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
                    handle_unknown="ignore"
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


    model = RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        class_weight="balanced",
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
        stratify=y,
    )


    pipeline.fit(
        X_train,
        y_train,
    )


    predictions = pipeline.predict(
        X_test
    )


    print(
        classification_report(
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
        "models/claim_approval_model.pkl",
    )


    print(
        "Claim approval model saved successfully."
    )


if __name__ == "__main__":
    train_claim_approval_model()