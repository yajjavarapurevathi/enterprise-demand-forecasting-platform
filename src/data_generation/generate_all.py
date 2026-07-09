from src.data_generation.generators.member_generator import generate_members
from src.data_generation.generators.policy_generator import generate_policies
from src.data_generation.validators.member_validator import validate_members
from src.data_generation.validators.policy_validator import validate_policies
from src.database.member_repository import MemberRepository
from src.database.postgres_loader import PostgreSQLLoader
from src.data_generation.generators.provider_generator import generate_providers
from src.data_generation.validators.provider_validator import validate_providers
from src.data_generation.generators.diagnosis_generator import generate_diagnoses
from src.data_generation.generators.procedure_generator import generate_procedures
from src.data_generation.validators.diagnosis_validator import validate_diagnoses
from src.data_generation.validators.procedure_validator import validate_procedures
from src.data_generation.generators.claim_generator import generate_claims
from src.data_generation.validators.claim_validator import validate_claims
from src.database.policy_repository import PolicyRepository
from src.database.provider_repository import ProviderRepository
from src.data_generation.generators.claim_line_item_generator import generate_claim_line_items
from src.data_generation.validators.claim_line_item_validator import validate_claim_line_items
from src.database.claim_repository import ClaimRepository
from src.database.reference_repository import ReferenceRepository
from src.data_generation.generators.payment_generator import generate_payments
from src.data_generation.validators.payment_validator import validate_payments
from src.database.payment_repository import PaymentRepository
from src.data_generation.generators.customer_interaction_generator import generate_customer_interactions
from src.data_generation.validators.customer_interaction_validator import validate_customer_interactions
from src.database.customer_repository import CustomerRepository
from src.data_generation.generators.document_generator import generate_documents
from src.data_generation.validators.document_validator import validate_documents

def main():
    loader = PostgreSQLLoader()

    members_df = generate_members(num_members=1000)
    validate_members(members_df)

    loader.truncate_table("members")
    loader.load_dataframe(
        dataframe=members_df,
        table_name="members",
    )

    member_repository = MemberRepository()
    members_from_db = member_repository.get_members()

    policies_df = generate_policies(members_from_db)
    validate_policies(policies_df)

    loader.truncate_table("policies")
    loader.load_dataframe(
        dataframe=policies_df,
        table_name="policies",
    )
    providers_df = generate_providers(num_providers=500)
    validate_providers(providers_df)

    loader.truncate_table("providers")
    loader.load_dataframe(
        dataframe=providers_df,
        table_name="providers",
    )
    diagnoses_df = generate_diagnoses()
    validate_diagnoses(diagnoses_df)

    loader.truncate_table("diagnoses")
    loader.load_dataframe(
        dataframe=diagnoses_df,
        table_name="diagnoses"
    )

    procedures_df = generate_procedures()
    validate_procedures(procedures_df)

    loader.truncate_table("procedures")
    loader.load_dataframe(
        dataframe=procedures_df,
        table_name="procedures"
    )

    policy_repository = PolicyRepository()
    provider_repository = ProviderRepository()

    policies_from_db = policy_repository.get_policies()
    providers_from_db = provider_repository.get_providers()

    claims_df = generate_claims(
    policies_df=policies_from_db,
    providers_df=providers_from_db,
    num_claims=5000,
)

    validate_claims(claims_df)

    loader.truncate_table("claims")
    loader.load_dataframe(
    dataframe=claims_df,
    table_name="claims",
)
    claim_repository = ClaimRepository()
    reference_repository = ReferenceRepository()

    claims_from_db = claim_repository.get_claims()
    diagnoses_from_db = reference_repository.get_diagnoses()
    procedures_from_db = reference_repository.get_procedures()

    claim_line_items_df = generate_claim_line_items(
    claims_df=claims_from_db,
    diagnoses_df=diagnoses_from_db,
    procedures_df=procedures_from_db,
)

    validate_claim_line_items(claim_line_items_df)
    loader.truncate_table("claim_line_items")
    loader.load_dataframe(
    dataframe=claim_line_items_df,
    table_name="claim_line_items",
)
    payment_repository = PaymentRepository()
    claims_for_payment = payment_repository.get_claims_for_payment()

    payments_df = generate_payments(claims_for_payment)
    validate_payments(payments_df)

    loader.truncate_table("payments")
    loader.load_dataframe(
    dataframe=payments_df,
    table_name="payments",
)
    customer_repository = CustomerRepository()
    members_for_interactions = customer_repository.get_members_for_interactions()

    customer_interactions_df = generate_customer_interactions(
    members_df=members_for_interactions,
    num_interactions=3000,
)

    validate_customer_interactions(customer_interactions_df)

    loader.truncate_table("customer_interactions")
    loader.load_dataframe(
    dataframe=customer_interactions_df,
    table_name="customer_interactions",
)
    documents_df = generate_documents(num_documents=2000)
    validate_documents(documents_df)

    loader.truncate_table("documents")
    loader.load_dataframe(
    dataframe=documents_df,
    table_name="documents",
)

print("Documents pipeline completed successfully.")

print("Customer interactions pipeline completed successfully.")
print("Payments pipeline completed successfully.")

print("Claim line items pipeline completed successfully.")
print("Claims pipeline completed successfully.")
print("Members, policies, and providers, diagnoses procedures and claims pipelines completed successfully.")
   


if __name__ == "__main__":
    main()