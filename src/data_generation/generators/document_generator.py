import random
import pandas as pd
from datetime import timedelta


DOCUMENT_TYPES = [
    "POLICY_DOCUMENT",
    "CLAIM_MANUAL",
    "PROVIDER_CONTRACT",
    "STANDARD_OPERATING_PROCEDURE",
    "MEDICAL_GUIDELINE",
    "EXPLANATION_OF_BENEFITS",
]

SOURCE_SYSTEMS = [
    "POLICY_ADMIN_SYSTEM",
    "CLAIMS_SYSTEM",
    "PROVIDER_PORTAL",
    "DOCUMENT_MANAGEMENT_SYSTEM",
]

ACCESS_LEVELS = [
    "PUBLIC",
    "INTERNAL",
    "CONFIDENTIAL",
]


def generate_documents(num_documents: int = 2000) -> pd.DataFrame:
    records = []

    for document_id in range(1, num_documents + 1):
        document_type = random.choice(DOCUMENT_TYPES)

        records.append({
            "document_id": document_id,
            "document_type": document_type,
            "title": f"{document_type}_{document_id}",
            "source_system": random.choice(SOURCE_SYSTEMS),
            "created_date": pd.Timestamp.today().date() - timedelta(days=random.randint(0, 1000)),
            "storage_path": f"/documents/{document_type.lower()}/{document_id}.pdf",
            "access_level": random.choice(ACCESS_LEVELS),
        })

    return pd.DataFrame(records)