# 04 Database Design

## Project Name
Enterprise Insurance Intelligence Platform

## Purpose
Design a realistic insurance database that supports claims analytics, fraud detection, risk prediction, forecasting, dashboards, RAG, and future agentic AI workflows.

## Main Business Entities

### Member and Policy
1. members
2. policies
3. policy_coverage

### Provider Network
4. providers
5. hospitals
6. pharmacies

### Claims
7. claims
8. claim_line_items
9. payments

### Medical Reference
10. diagnoses
11. procedures

### Customer and Operations
12. customer_interactions
13. documents

### ML and AI Outputs
14. claim_predictions
15. forecast_results
16. model_metrics

## Primary ML Targets

### Claim Risk Prediction
Predict whether a claim is high risk, low risk, suspicious, or likely to be denied.

### Fraud Probability
Estimate likelihood that a claim may require fraud investigation.

### Claim Cost Prediction
Predict expected claim payout amount.

### Claim Volume Forecasting
Forecast future claim volume by date, provider, state, and policy type.

## Table Definitions - Phase 1

### 1. members
Stores insurance member demographic and enrollment information.

Columns:
- member_id
- first_name
- last_name
- email
- phone_number
- date_of_birth
- gender
- city
- state
- enrollment_date
- member_status
- risk_tier

### 2. policies
Stores insurance policy details.

Columns:
- policy_id
- member_id
- policy_type
- plan_name
- premium_amount
- deductible
- coverage_start_date
- coverage_end_date
- policy_status

### 3. providers
Stores healthcare provider information.

Columns:
- provider_id
- provider_name
- provider_type
- specialty
- city
- state
- network_status
- quality_score

### 4. claims
Stores insurance claim header information.

Columns:
- claim_id
- member_id
- provider_id
- policy_id
- claim_date
- claim_type
- claim_status
- billed_amount
- approved_amount
- denial_reason
- fraud_flag
- risk_score

## Table Definitions - Phase 2

### 5. claim_line_items
Stores procedure-level details for each claim.

Columns:
- claim_line_id
- claim_id
- procedure_code
- diagnosis_code
- service_date
- units
- billed_amount
- approved_amount

### 6. payments
Stores payment details for approved claims.

Columns:
- payment_id
- claim_id
- payment_date
- payment_amount
- payment_method
- payment_status

### 7. diagnoses
Stores diagnosis code reference data.

Columns:
- diagnosis_code
- diagnosis_description
- diagnosis_category
- chronic_condition_flag

### 8. procedures
Stores medical procedure code reference data.

Columns:
- procedure_code
- procedure_description
- procedure_category
- average_cost

## Table Definitions - Phase 3

### 9. hospitals
Stores hospital and facility information.

Columns:
- hospital_id
- hospital_name
- city
- state
- hospital_type
- bed_capacity
- quality_rating

### 10. pharmacies
Stores pharmacy network information.

Columns:
- pharmacy_id
- pharmacy_name
- city
- state
- network_status
- pharmacy_type

### 11. customer_interactions
Stores member support and call-center interactions.

Columns:
- interaction_id
- member_id
- interaction_date
- interaction_channel
- interaction_reason
- sentiment_score
- resolution_status

### 12. documents
Stores metadata for policy, claims, provider, and SOP documents for future RAG workflows.

Columns:
- document_id
- document_type
- title
- source_system
- created_date
- storage_path
- access_level

## Table Definitions - Phase 4 (AI & Analytics)

### 13. claim_predictions
Stores machine learning predictions for each claim.

Columns:
- prediction_id
- claim_id
- prediction_timestamp
- predicted_risk
- fraud_probability
- expected_claim_cost
- model_version
- prediction_status

### 14. forecast_results
Stores time-series forecasting results.

Columns:
- forecast_id
- forecast_date
- provider_id
- policy_type
- predicted_claim_volume
- lower_confidence
- upper_confidence
- model_version

### 15. model_metrics
Stores evaluation metrics for ML models.

Columns:
- metric_id
- model_name
- model_version
- evaluation_date
- precision
- recall
- f1_score
- roc_auc
- mae
- rmse
- mape

### 16. audit_logs
Stores application activity for security and traceability.

Columns:
- audit_id
- event_timestamp
- user_name
- module_name
- action
- status
- remarks