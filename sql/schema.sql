DROP TABLE IF EXISTS audit_logs, model_metrics, forecast_results, claim_predictions, documents, customer_interactions, pharmacies, hospitals, payments, claim_line_items, claims, procedures, diagnoses, providers, policies, members CASCADE;

CREATE TABLE members (
    member_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(255),
    phone_number VARCHAR(50),
    date_of_birth DATE,
    gender VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100),
    enrollment_date DATE,
    member_status VARCHAR(50),
    risk_tier VARCHAR(50)
);

CREATE TABLE policies (
    policy_id SERIAL PRIMARY KEY,
    member_id INT REFERENCES members(member_id),
    policy_type VARCHAR(100),
    plan_name VARCHAR(100),
    premium_amount NUMERIC(10,2),
    deductible NUMERIC(10,2),
    coverage_start_date DATE,
    coverage_end_date DATE,
    policy_status VARCHAR(50)
);

CREATE TABLE providers (
    provider_id SERIAL PRIMARY KEY,
    provider_name VARCHAR(255),
    provider_type VARCHAR(100),
    specialty VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    network_status VARCHAR(50),
    quality_score NUMERIC(4,2)
);

CREATE TABLE diagnoses (
    diagnosis_code VARCHAR(20) PRIMARY KEY,
    diagnosis_description VARCHAR(255),
    diagnosis_category VARCHAR(100),
    chronic_condition_flag BOOLEAN
);

CREATE TABLE procedures (
    procedure_code VARCHAR(20) PRIMARY KEY,
    procedure_description VARCHAR(255),
    procedure_category VARCHAR(100),
    average_cost NUMERIC(10,2)
);

CREATE TABLE claims (
    claim_id SERIAL PRIMARY KEY,
    member_id INT REFERENCES members(member_id),
    provider_id INT REFERENCES providers(provider_id),
    policy_id INT REFERENCES policies(policy_id),
    claim_date DATE,
    claim_type VARCHAR(100),
    claim_status VARCHAR(50),
    billed_amount NUMERIC(12,2),
    approved_amount NUMERIC(12,2),
    denial_reason VARCHAR(255),
    fraud_flag BOOLEAN,
    risk_score NUMERIC(5,2)
);

CREATE TABLE claim_line_items (
    claim_line_id SERIAL PRIMARY KEY,
    claim_id INT REFERENCES claims(claim_id),
    procedure_code VARCHAR(20) REFERENCES procedures(procedure_code),
    diagnosis_code VARCHAR(20) REFERENCES diagnoses(diagnosis_code),
    service_date DATE,
    units INT,
    billed_amount NUMERIC(12,2),
    approved_amount NUMERIC(12,2)
);

CREATE TABLE payments (
    payment_id SERIAL PRIMARY KEY,
    claim_id INT REFERENCES claims(claim_id),
    payment_date DATE,
    payment_amount NUMERIC(12,2),
    payment_method VARCHAR(50),
    payment_status VARCHAR(50)
);

CREATE TABLE hospitals (
    hospital_id SERIAL PRIMARY KEY,
    hospital_name VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    hospital_type VARCHAR(100),
    bed_capacity INT,
    quality_rating NUMERIC(4,2)
);

CREATE TABLE pharmacies (
    pharmacy_id SERIAL PRIMARY KEY,
    pharmacy_name VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    network_status VARCHAR(50),
    pharmacy_type VARCHAR(100)
);

CREATE TABLE customer_interactions (
    interaction_id SERIAL PRIMARY KEY,
    member_id INT REFERENCES members(member_id),
    interaction_date DATE,
    interaction_channel VARCHAR(50),
    interaction_reason VARCHAR(255),
    sentiment_score NUMERIC(4,2),
    resolution_status VARCHAR(50)
);

CREATE TABLE documents (
    document_id SERIAL PRIMARY KEY,
    document_type VARCHAR(100),
    title VARCHAR(255),
    source_system VARCHAR(100),
    created_date DATE,
    storage_path VARCHAR(500),
    access_level VARCHAR(50)
);

CREATE TABLE claim_predictions (
    prediction_id SERIAL PRIMARY KEY,
    claim_id INT REFERENCES claims(claim_id),
    prediction_timestamp TIMESTAMP,
    predicted_risk VARCHAR(50),
    fraud_probability NUMERIC(5,4),
    expected_claim_cost NUMERIC(12,2),
    model_version VARCHAR(50),
    prediction_status VARCHAR(50)
);

CREATE TABLE forecast_results (
    forecast_id SERIAL PRIMARY KEY,
    forecast_date DATE,
    provider_id INT REFERENCES providers(provider_id),
    policy_type VARCHAR(100),
    predicted_claim_volume INT,
    lower_confidence INT,
    upper_confidence INT,
    model_version VARCHAR(50)
);

CREATE TABLE model_metrics (
    metric_id SERIAL PRIMARY KEY,
    model_name VARCHAR(100),
    model_version VARCHAR(50),
    evaluation_date DATE,
    precision_score NUMERIC(6,4),
    recall_score NUMERIC(6,4),
    f1_score NUMERIC(6,4),
    roc_auc NUMERIC(6,4),
    mae NUMERIC(10,4),
    rmse NUMERIC(10,4),
    mape NUMERIC(10,4)
);

CREATE TABLE audit_logs (
    audit_id SERIAL PRIMARY KEY,
    event_timestamp TIMESTAMP,
    user_name VARCHAR(100),
    module_name VARCHAR(100),
    action VARCHAR(255),
    status VARCHAR(50),
    remarks TEXT
);