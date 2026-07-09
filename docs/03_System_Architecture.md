# 03 System Architecture

## Project Name
Enterprise Insurance Intelligence Platform

## Fictional Company
NovaCare Insurance Solutions

## High-Level Architecture

Synthetic Insurance Data Generator
↓
PostgreSQL Enterprise Database
↓
ETL and Data Validation
↓
Feature Engineering Layer
↓
Machine Learning Models
↓
MLflow Experiment Tracking
↓
Prediction and Forecast Tables
↓
FastAPI Service
↓
Dashboard Layer
↓
RAG and Agentic AI Layer
↓
Monitoring and Observability
↓
Azure and AWS Cloud Mapping

## Core Components

### 1. Data Generation Layer
Generates realistic synthetic insurance data from scratch.

Data includes:
- members
- policies
- providers
- claims
- claim line items
- payments
- diagnoses
- procedures
- documents
- customer interactions

### 2. Database Layer
Stores structured enterprise insurance data in PostgreSQL.

### 3. ETL Layer
Cleans, validates, transforms, and prepares raw data for analytics and machine learning.

### 4. Feature Engineering Layer
Creates ML-ready datasets for claim risk prediction, fraud detection, churn prediction, and cost forecasting.

### 5. Machine Learning Layer
Trains models for:
- claim risk prediction
- fraud probability
- claim cost prediction
- claim volume forecasting

### 6. MLOps Layer
Tracks experiments, metrics, parameters, artifacts, and model versions using MLflow.

### 7. API Layer
Exposes predictions, claim insights, and forecasts through FastAPI.

### 8. Dashboard Layer
Provides claims, provider, member, fraud, and forecasting insights.

### 9. RAG Layer
Uses policy documents, claim manuals, provider contracts, and SOPs for document-grounded question answering.

### 10. Agentic AI Layer
Uses multiple agents for claims review, fraud investigation, SQL analysis, policy lookup, and report generation.

### 11. Monitoring Layer
Tracks data quality, model performance, API latency, drift, and LLM evaluation metrics.

### 12. Cloud Layer
Maps the local platform to Azure and AWS services.