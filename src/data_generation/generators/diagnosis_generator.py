import pandas as pd


DIAGNOSES = [
    ("D001", "Hypertension", "Cardiovascular", True),
    ("D002", "Type 2 Diabetes", "Endocrine", True),
    ("D003", "Asthma", "Respiratory", True),
    ("D004", "Back Pain", "Musculoskeletal", False),
    ("D005", "Migraine", "Neurology", False),
    ("D006", "Pneumonia", "Respiratory", False),
    ("D007", "Fracture", "Orthopedics", False),
    ("D008", "Anxiety Disorder", "Mental Health", True),
    ("D009", "Kidney Disease", "Renal", True),
    ("D010", "Skin Infection", "Dermatology", False),
]


def generate_diagnoses() -> pd.DataFrame:
    return pd.DataFrame(
        DIAGNOSES,
        columns=[
            "diagnosis_code",
            "diagnosis_description",
            "diagnosis_category",
            "chronic_condition_flag",
        ],
    )