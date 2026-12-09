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

### Establisging database Connection

### Connection Pooling - conext manager

### Executing Statements

#### Create table

#### Insert data into the table

#### Update data in the table

#### Fetch data from the table

#### Delete data from the table

#### Using parquet, DuckDB and SQLAlchemy for moving data into the database  (POstgreSQL, MySQL)

