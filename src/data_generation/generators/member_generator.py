from faker import Faker
import pandas as pd
import random

fake = Faker("en_US")

STATES = ["CA", "TX", "NY", "FL", "IL", "OH", "PA", "GA", "NC", "AZ"]
GENDERS = ["Male", "Female", "Other"]
MEMBER_STATUS = ["Active", "Inactive", "Suspended"]
RISK_TIERS = ["Low", "Medium", "High"]


def generate_members(num_members: int = 1000) -> pd.DataFrame:
    records = []

    for member_id in range(1, num_members + 1):
        records.append({
            "member_id": member_id,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.unique.email(),
            "phone_number": fake.phone_number(),
            "date_of_birth": fake.date_of_birth(minimum_age=18, maximum_age=85),
            "gender": random.choice(GENDERS),
            "city": fake.city(),
            "state": random.choice(STATES),
            "enrollment_date": fake.date_between(start_date="-10y", end_date="today"),
            "member_status": random.choices(MEMBER_STATUS, weights=[85, 10, 5])[0],
            "risk_tier": random.choices(RISK_TIERS, weights=[60, 30, 10])[0],
        })

    return pd.DataFrame(records)