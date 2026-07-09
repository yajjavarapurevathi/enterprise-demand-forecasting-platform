import random
from datetime import timedelta
import pandas as pd

PLAN_RULES = {
    "Gold PPO": {
        "policy_type": "Medical",
        "premium_range": (450, 700),
        "deductible_range": (500, 1500),
    },
    "Silver HMO": {
        "policy_type": "Medical",
        "premium_range": (250, 450),
        "deductible_range": (1500, 3000),
    },
    "Bronze HDHP": {
        "policy_type": "Medical",
        "premium_range": (100, 250),
        "deductible_range": (3000, 7000),
    },
    "Dental Basic": {
        "policy_type": "Dental",
        "premium_range": (25, 80),
        "deductible_range": (50, 250),
    },
    "Vision Plus": {
        "policy_type": "Vision",
        "premium_range": (10, 40),
        "deductible_range": (0, 100),
    },
}

POLICY_STATUS = ["ACTIVE", "EXPIRED", "CANCELLED"]

def generate_policies(members_df: pd.DataFrame) -> pd.DataFrame:
    records = []

    for _, member in members_df.iterrows():
        plan_name = random.choice(list(PLAN_RULES.keys()))
        rules = PLAN_RULES[plan_name]
        start_date = pd.to_datetime(member.get("enrollment_date", pd.Timestamp.today())).date()
        end_date = start_date + timedelta(days=365)

        records.append({
            "member_id": int(member["member_id"]),
            "policy_type": rules["policy_type"],
            "plan_name": plan_name,
            "premium_amount": round(random.uniform(*rules["premium_range"]), 2),
            "deductible": round(random.uniform(*rules["deductible_range"]), 2),
            "coverage_start_date": start_date,
            "coverage_end_date": end_date,
            "policy_status": random.choices(POLICY_STATUS, weights=[80, 15, 5]) [0],
        })

    return pd.DataFrame(records)