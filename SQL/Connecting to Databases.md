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

- Cursor Objects
    - To execute Database Queries
    - To scroll through result sets
    - To retrieve results