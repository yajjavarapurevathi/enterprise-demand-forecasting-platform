import pandas as pd


PROCEDURES = [
    ("P001", "Office Visit", "General Care", 150.00),
    ("P002", "Blood Test", "Diagnostics", 75.00),
    ("P003", "X-Ray", "Imaging", 250.00),
    ("P004", "MRI Scan", "Imaging", 1200.00),
    ("P005", "Physical Therapy Session", "Therapy", 180.00),
    ("P006", "Emergency Room Visit", "Emergency", 1800.00),
    ("P007", "Surgery Consultation", "Specialist", 400.00),
    ("P008", "Medication Review", "Pharmacy", 90.00),
    ("P009", "Cardiology Screening", "Specialist", 650.00),
    ("P010", "Dermatology Procedure", "Specialist", 500.00),
]


def generate_procedures() -> pd.DataFrame:
    return pd.DataFrame(
        PROCEDURES,
        columns=[
            "procedure_code",
            "procedure_description",
            "procedure_category",
            "average_cost",
        ],
    )