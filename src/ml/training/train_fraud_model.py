import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    classification_report,
    roc_auc_score,
)

from src.database.connection import get_engine


def train_fraud_model():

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
        "approved_amount",
        "risk_score",
        "number_of_services",
    ]

    target = "fraud_flag"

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
        "approved_amount",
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
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("smote", SMOTE(random_state=42)),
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

    probabilities = pipeline.predict_proba(
        X_test
    )[:, 1]

    threshold = 0.25
    predictions = (
        probabilities >= threshold
    )

    print(
        classification_report(
            y_test,
            predictions,
        )
    )

    print(
    "Threshold:",
    threshold
    )
    print(
        "ROC AUC:",
        roc_auc_score(
            y_test,
            probabilities,
        ),
    )

    os.makedirs("models", exist_ok=True)

    joblib.dump(
    pipeline,
    "models/fraud_detection_model.pkl"
    )

    print("Fraud detection model saved successfully.")


if __name__ == "__main__":
    train_fraud_model()