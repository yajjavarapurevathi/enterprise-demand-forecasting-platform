import random
import pandas as pd
from datetime import timedelta


CLAIM_TYPES = ["Medical", "Dental", "Vision"]

CLAIM_STATUS = [
    "APPROVED",
    "DENIED",
    "PENDING",
    "REVIEW",
]

DENIAL_REASONS = [
    "Not Covered",
    "Missing Documentation",
    "Out of Network",
    "Duplicate Claim",
    "Prior Authorization Required",
]


def generate_claims(
    policies_df: pd.DataFrame,
    providers_df: pd.DataFrame,
    num_claims: int = 5000,
) -> pd.DataFrame:

    records = []

    active_policies = policies_df[
        policies_df["policy_status"] == "ACTIVE"
    ]

    for claim_id in range(1, num_claims + 1):

        policy = active_policies.sample(1).iloc[0]
        provider = providers_df.sample(1).iloc[0]

        billed_amount = round(
            random.uniform(100, 10000),
            2,
        )

        claim_status = random.choices(
            CLAIM_STATUS,
            weights=[70, 10, 15, 5],
        )[0]

        approved_amount = (
            round(
                billed_amount * random.uniform(0.5, 0.95),
                2,
            )
            if claim_status == "APPROVED"
            else 0
        )

        denial_reason = (
            random.choice(DENIAL_REASONS)
            if claim_status == "DENIED"
            else None
        )

        risk_score = round(
            random.uniform(0, 100),
            2,
        )


        # realistic fraud logic
        fraud_probability = 0.03

        if billed_amount > 7000:
            fraud_probability += 0.12

        if risk_score > 70:
            fraud_probability += 0.15

        if claim_status in ["DENIED", "REVIEW"]:
            fraud_probability += 0.10

        fraud_flag = (
            random.random() < fraud_probability
        )


        records.append({
            "claim_id": claim_id,
            "member_id": int(policy["member_id"]),
            "provider_id": int(provider["provider_id"]),
            "policy_id": int(policy["policy_id"]),
            "claim_date": (
                pd.Timestamp.today().date()
                - timedelta(
                    days=random.randint(0, 730)
                )
            ),
            "claim_type": policy["policy_type"],
            "claim_status": claim_status,
            "billed_amount": billed_amount,
            "approved_amount": approved_amount,
            "denial_reason": denial_reason,
            "fraud_flag": fraud_flag,
            "risk_score": risk_score,
        })

    return pd.DataFrame(records)