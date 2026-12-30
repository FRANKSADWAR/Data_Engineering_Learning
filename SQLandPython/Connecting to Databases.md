# Connecting to Databases
In data engineering tasks and pipelines, more often than not, we will need to connect to databases
that are hosted remotely or on on cloud, fetch data from databases or push data to databases.

To conduct these activities, we need to connect to the databases safely and efficiently.

## Python DB API
Python offers a standard way of connecting to databases through the DB API.
Several databases have implemented the DB API for uses in different DBMS.

- PostgreSQL - psycopg2
- MySQL / MariaDB - MySQL Connector Python
- MongoDB - pyMongo
- IBM Cloud DB DB - ibm_db API

The two main concepts of the DB API are:
- Connection Objects
    - Database connections 
    - To manage transactions
    - The connect objects has methods: cursor(), commit(), rollback(), close() 

- Cursor Objects
    - To execute Database Queries
    - To scroll through result sets
    - To retrieve results

```
from dbmocule import connect

# Create a connection object
connection = connect('database_name','username','password')

## Create a cursor object
cursor = connection.cursor()

## Execute queries using the cursor object
cursor.execute("SELECT * FROM my_table")
result_set = cursor.fetchall()

## Free resourses
cursor.close()
connection.close()
```


## Connecting to databases using IBM_db API
Provides Python functions for accessing and amanipulating data in an IBM data server Database.

It uses the IBM Data Server Driver for ODBC and CLI APIs to connect to IBM DB2 and INformix.

```ibm_db.exec_immediate(), ibdm_db.fetch_both(statement)```

## SQLAlchemy API
SQLAlchemy provides an abstraction around database connectivity, which includes creating a connection, creating a cursor, executing SQL,
retrieving rows, closing the connection, handling failures and managing multiple connections.

SQLAlchemy itself is not a database driver, it can work with database drivers such as PyMYSQL (MySQL), psycopg2 (POstgreSQL), pyodbc (SQL Server).

We can use SQLAlchemy to write ETL code, but the underlying database changes.

An underlying advantageos using SQLAlchemy is connection pooling. Suppose that we want to extract data from 100 ERPNext tables, using mymysql alone
could mean establisging a connection for every table, which is inefficient.
SQLAlchemy can maintain a connection pool. The connection does not get destroyed, but it gets available for another operation.

Connection pooling is very important for ETL / ELT because repeated database connections/TCP have a lot of overhead. Connection pooling allows reusing
established connections.

SQLAlchemy uses engine to manage connections, connection gives access to executing SQL on the database. It will be a database access layer
inside our ETL/ELT systems, rather than a library for executing SQL code.

### Creating engine
```
from sqlalchemy import create_engine, text

engine = create_engine("mysql+pymysql://etl_user:password@localhost:3306/erpnext_db")
engine_pg = create_engine("postgresql+psycopg2://dw_user:password@localhost:5432/erp_dw")

query = text(""" SELECT * FROM `tabSales Invoice` WHERE modified >= :last_update_date""")

with engine.connect() as connection:
    result = connection.execute(query, {"last_update_date": "2026-12-10"})
```

Using the text to write the SQL queries, we can also write parameters i.e :last_update_date

### Connection Pooling - context manager
engine = create_engine("mysql+pymysql://etl_user:password@localhost:3306/erpnext_db", pool_size=5, max_overflow=10)


```
with engine.connect() as connection:
    connection.execute(query)
    df.read_sql(query, connection)
    df.to_parquet("file_name.parquet", index=False)
```

### Executing Statements
Here we present a full example of using sqlalchemy to handle connections and extracting data from a MySQL database

```
```

### Using parquet, DuckDB and SQLAlchemy for moving data into the database  (POstgreSQL, MySQL)
PyMYSQL is the driver for connecting to MySQL databases.

SQLAlchemy is the database access/connection management layer.

Pandas handles the data processing and parquet is the storage format.

DuckDB handles moving the data to PostgreSQL into the raw staging layer.

### Logging
Logging is one of the most important aspects of a data engineering project.

Logging allows us to know what is happening, when it is happening and whether it is succeeding, and where it fails.

- Logging - What happened, records events that happen during the pipeline's execution.
- Monitoring - How is it performing: Measures the health of the pipeline
- Alerting - What needs attention ? Sends notifications when something happens i.e failure of a stage/step in the pipeline.

Logging should not be used only where failure is expected, instead it is to be used event when something succeds.

For example:

<table>
    <thead>
        <tr>
            <th>Pipeline Stage</th>
            <th>What to log</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Database Connection</td>
            <td>Connection established or failed</td>
        </tr>
        <tr>
            <td>Extraction</td>
            <td>Table names, rows extracted, duration of time</td>
        </tr>
        <tr>
            <td>Validation</td>
            <td>Validation results, rejected records</td>
        </tr>
        <tr>
            <td>Parquet writing</td>
            <td>File path, file size, rows written</td>
        </tr>
        <tr>
            <td>Contabo S3 Object Storage Upload</td>
            <td>Object name and rows status</td>
        </tr>
        <tr>
            <td>S3 to PostgreSQL loading</td>
            <td>Rows inserted / updated, duration of time</td>
        </tr>
        <tr>
            <td>Pipeline completion</td>
            <td>Overall status and total duration</td>
        </tr>
    </tbody>
</table>