import random
import pandas as pd


def generate_claim_line_items(
    claims_df: pd.DataFrame,
    diagnoses_df: pd.DataFrame,
    procedures_df: pd.DataFrame,
) -> pd.DataFrame:
    records = []
    claim_line_id = 1

    for _, claim in claims_df.iterrows():
        num_lines = random.randint(1, 4)

        for _ in range(num_lines):
            diagnosis = diagnoses_df.sample(1).iloc[0]
            procedure = procedures_df.sample(1).iloc[0]

            units = random.randint(1, 3)
            billed_amount = round(float(procedure["average_cost"]) * units * random.uniform(0.9, 1.4), 2)

            approved_amount = (
                round(billed_amount * random.uniform(0.5, 0.95), 2)
                if claim["claim_status"] == "APPROVED"
                else 0
            )

            records.append({
                "claim_line_id": claim_line_id,
                "claim_id": int(claim["claim_id"]),
                "procedure_code": procedure["procedure_code"],
                "diagnosis_code": diagnosis["diagnosis_code"],
                "service_date": claim["claim_date"],
                "units": units,
                "billed_amount": billed_amount,
                "approved_amount": approved_amount,
            })

            claim_line_id += 1

    return pd.DataFrame(records)