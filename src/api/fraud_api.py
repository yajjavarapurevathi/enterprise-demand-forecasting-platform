import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Insurance Fraud Detection API"
)

model = joblib.load(
    "models/fraud_detection_model.pkl"
)

claim_model = joblib.load(
    "models/claim_approval_model.pkl"
)

claim_model = joblib.load(
    "models/claim_cost_model.pkl"
)

cost_model = joblib.load(
    "models/claim_cost_model.pkl"
)
class ClaimRequest(BaseModel):
    
    risk_tier: str
    policy_type: str
    provider_type: str
    network_status: str

    quality_score: float
    billed_amount: float
    approved_amount: float
    risk_score: float
    number_of_services: int

class ClaimStatusRequest(BaseModel):

    risk_tier: str
    policy_type: str
    provider_type: str
    network_status: str

    quality_score: float
    billed_amount: float
    risk_score: float
    number_of_services: int

class ClaimCostRequest(BaseModel):

    risk_tier: str
    policy_type: str
    provider_type: str
    network_status: str

    quality_score: float
    billed_amount: float
    risk_score: float
    number_of_services: int

@app.get("/")
def home():
    return {
        "message": "Fraud Detection API Running"
    }

@app.post("/predict-fraud")
def predict_fraud(
    claim: ClaimRequest
):
    
    input_data = pd.DataFrame(
        [claim.dict()]
    )

    probability = model.predict_proba(
        input_data
    )[0][1]

    decision = (
        "REVIEW"
        if probability >= 0.25
        else "APPROVE"
    )

    return {
        "fraud_probability": round(
            float(probability),
            3
        ),
        "decision": decision,
    }

@app.post("/predict-claim-status")
def predict_claim_status(
    claim: ClaimStatusRequest
):

    input_data = pd.DataFrame(
        [claim.dict()]
    )

    prediction = claim_model.predict(
        input_data
    )[0]

    probabilities = (
        claim_model.predict_proba(
            input_data
        )[0]
    )


    return {
        "predicted_status": prediction,
        "confidence": round(
            float(max(probabilities)),
            3,
        ),
    }

@app.post("/predict-claim-cost")
def predict_claim_cost(
    claim: ClaimCostRequest
):

    input_data = pd.DataFrame(
        [claim.dict()]
    )


    predicted_amount = cost_model.predict(
        input_data
    )[0]


    return {
        "predicted_approved_amount": round(
            float(predicted_amount),
            2,
        )
    }