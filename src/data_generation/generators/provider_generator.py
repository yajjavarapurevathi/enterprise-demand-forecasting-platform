import random
import pandas as pd
from faker import Faker

fake = Faker("en_US")

PROVIDER_TYPES = {
    "Hospital": [
        "Cardiology",
        "Emergency Medicine",
        "Neurology",
        "Orthopedics",
        "Oncology",
    ],
    "Clinic": [
        "Family Medicine",
        "Internal Medicine",
        "Pediatrics",
        "Dermatology",
    ],
    "Physician Group": [
        "Cardiology",
        "Orthopedics",
        "Neurology",
        "Family Medicine",
    ],
    "Laboratory": [
        "Pathology",
        "Diagnostics",
    ],
    "Pharmacy": [
        "Retail Pharmacy",
        "Specialty Pharmacy",
    ],
}

NETWORK_STATUS = ["IN_NETWORK", "OUT_OF_NETWORK"]


def generate_providers(num_providers: int = 500) -> pd.DataFrame:
    records = []

    provider_type_list = (
        ["Hospital"] * 80
        + ["Clinic"] * 150
        + ["Physician Group"] * 170
        + ["Laboratory"] * 50
        + ["Pharmacy"] * 50
    )

    random.shuffle(provider_type_list)

    for provider_id in range(1, num_providers + 1):

        provider_type = provider_type_list[provider_id - 1]

        specialty = random.choice(PROVIDER_TYPES[provider_type])

        records.append(
            {
                "provider_id": provider_id,
                "provider_name": fake.company() + " " + provider_type,
                "provider_type": provider_type,
                "specialty": specialty,
                "city": fake.city(),
                "state": fake.state_abbr(),
                "network_status": random.choices(
                    NETWORK_STATUS,
                    weights=[90, 10],
                )[0],
                "quality_score": round(random.uniform(3.0, 5.0), 2),
            }
        )

    return pd.DataFrame(records)