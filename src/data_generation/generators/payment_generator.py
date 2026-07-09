import random
import pandas as pd
from datetime import timedelta

PAYMENT_METHODS = ["EFT", "ACH", "CHECK"]
PAYMENT_STATUS = ["PAID", "PENDING", "FAILED"]


def generate_payments(claims_df: pd.DataFrame) -> pd.DataFrame:
    records = []

    for payment_id, (_, claim) in enumerate(claims_df.iterrows(), start=1):
        payment_amount = (
            float(claim["approved_amount"])
            if claim["claim_status"] == "APPROVED"
            else 0.0
        )

        payment_date = pd.Timestamp.today().date() + timedelta(days=random.randint(1, 14))
        records.append({
            "payment_id": payment_id,
            "claim_id": int(claim["claim_id"]),
            "payment_date": payment_date,
            "payment_amount": round(payment_amount, 2),
            "payment_method": random.choices(PAYMENT_METHODS, weights=[70, 20, 10])[0],
            "payment_status": random.choices(PAYMENT_STATUS, weights=[90,8,2])[0]
        })
    return pd.DataFrame(records)