import random
import pandas as pd
from datetime import timedelta


CHANNELS = ["PHONE", "EMAIL", "CHAT", "PORTAL"]
REASONS = [
    "Claim Status",
    "Billing Question",
    "Policy Coverage",
    "Provider Network",
    "Prior Authorization",
    "Appeal Request",
]
RESOLUTION_STATUS = ["RESOLVED", "PENDING", "ESCALATED"]


def generate_customer_interactions(
    members_df: pd.DataFrame,
    num_interactions: int = 3000,
) -> pd.DataFrame:
    records = []

    for interaction_id in range(1, num_interactions + 1):
        member = members_df.sample(1).iloc[0]

        records.append({
            "interaction_id": interaction_id,
            "member_id": int(member["member_id"]),
            "interaction_date": pd.Timestamp.today().date() - timedelta(days=random.randint(0, 365)),
            "interaction_channel": random.choice(CHANNELS),
            "interaction_reason": random.choice(REASONS),
            "sentiment_score": round(random.uniform(-1.0, 1.0), 2),
            "resolution_status": random.choices(
                RESOLUTION_STATUS,
                weights=[75, 15, 10],
            )[0],
        })

    return pd.DataFrame(records)