# Data Engineering Learning

What is Data Engineering ?

Is the process involving the flow and access of data, including the development, implementation and 
maintenance of systems and processes that take in raw data and produce high quality, consistent data that
supports downstream applications such as analytics and machine learning.

## Data Engineering Life Cycle 
The data engineering lifecycle involves stages that turn raw data into useful end products ready for consumption by end users.

![Data Engineering Lifecycle](images/data_engineering_lifecycle.png)

- Generation of data (from source systems)
- Storage [ Ingestion, Transformation, Serving]


### Data Pipeline
Refers to the systems, infrastructure and processes involved in moving data through the data engineering lifecycle.

### Data Integration
Refers to the process of extracting, transforming, merging and delivering quality data for analytical purposes.

## Big Data
Refers to the dynamic, large and disperate volumes of data being created by people, tools and machines.
The V's of Big Data:

- Velocity : The speed at which data accumulates
- Volume : is the scale of the data and increase in the amount of the data stored
- Variety: Is the diversity of the data and different sources of the data
- Veracity: is the quality and the origin of the data, its facts and accuracy
- Value: is the ability and need to turn data into value

## Layers and architecture of a data platform
1. Data Ingestion / collection layers
2. Data storage and integration layer
3. Data Processing Layer
4. Analysis and user interface Layer: Data visualization tools
5. Data Pipeline layer

## Data Governance & Compliance
- Data governance in data engineerng ensures that pipelines produce secure, trustworthy, traceable and legally compliant data 
  through proper ownership, quality controls, metadata management and access policies.

- Without governance, there is riks of data chaos, security risks, legal vilocations or unreliable analytics.

- Data governance is a collection of principles, practices and processes to maintain security, privacy and integrity of data 
through it's lifecycle.

## ELT Project Basic Structure

MariaDB - SQLAlchemy - Extract - Parquet - ContaboS3/MinIO - Spark/DuckDB - Transformations - PostgreSQL - Metabase