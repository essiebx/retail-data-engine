# Product Requirements Document (PRD)

## 1. Objectives
The primary objective of this project is to provide a scalable and automated process for getting retail data into a queryable format in Snowflake. This enables downstream analytics and reporting on product catalogs, pricing, and categories.

## 2. Scope
The system handles:
- Ingestion of product data from the FakeStore API.
- Secure storage of raw JSON data in Snowflake.
- Transformation of semi-structured JSON into flat, typed relational tables.
- Daily orchestration of the entire pipeline.

## 3. Functional Requirements
- **Data Fetching:** Must retrieve a full list of products from the source API.
- **Data Landing:** Must upload the retrieved data to a Snowflake internal stage and copy it into a raw landing table.
- **Idempotency:** The ingestion script must be able to run multiple times without causing duplicate infrastructure errors (e.g., using CREATE IF NOT EXISTS).
- **Data Flattening:** dbt models must parse the Snowflake VARIANT column into standard SQL types (Integer, String, Float, etc.).
- **Automated Infrastructure:** The ingestion script should handle the creation of its own required Snowflake objects (Table, Stage).

## 4. Non-Functional Requirements
- **Maintainability:** Code must be modular, with clear separation between ingestion, orchestration, and transformation.
- **Reliability:** The system must handle session-level warehouse selection and connection management.
- **Observability:** Key stages of the pipeline must provide console feedback during execution.
