## SQL Order of execution: 

1. FROM - The source tables for the query
2. WHERE - Row filters for individual rows
3. GROUP BY - Grouping of the data
4. HAVING - Group filters, filters entire groups
5. SELECT - defines the expresion that the query will return
6. ORDER BY - defines the presentation order, by default the ascending order
7. OFFSET FETCH - paging of the result set i.e LIMIT

#### LIKE

- with the wildcard at the end, means match columns starting with the character i.e 'R%'
- '%R' wildcard at the start means match for columns that end with the character i.e '%R'

#### Range
We can use oerators i.e >= and <= 

We can use the *BETWEEN ... AND ...* clause

#### Inclusion
We can use the IN operator i.e country IN ('SA','KEN','UG')

#### Remove duplicates
We use DISTINCT

#### Ordering
Use ORDER BY clause followed by ASC or DESC. By default ASC is used.

#### Group aggregates
Use HAVING clause. Having is used whenever we want to filter for grouped data.
It works only with the GROUP BY clause.

     
     SELECT 
          country, 
          COUNT(country) AS country_count
     FROM authors GROUP BY country
     HAVING COUNT(country) > 4
     
     SELECT
	     DEP_ID,
          COUNT(*) AS NUM_EMPLOYEES,
          ROUND(AVG(SALARY),2) AS AVG_SALARY
     FROM EMPLOYEES
     GROUP BY DEP_ID
     HAVING COUNT(*) < 4
     ORDER BY AVG_SALARY DESC;


### In-built functions
These are functions that come with the databases by default. Different databases have different ways of dealing with specific functions i.e date functions, string functions may differ depending on the DBMS being used.

- Aggregate functions: MIN(), MAX(), AVG()
- Scalar functions: ROUND()
- Strings functions: UCASE(), LCASE(), LENGTH()
- Date functions: 
     - **MySQL - MONTH(), YEAR(), DAY(), DAYOFMONTH(), DAYOFWEEK(), DAYOFYEAR(), WEEK(), MINUTE(), SECOND()**
     - **PostgreSQL - DATEPART('hour', column_name)**
     - Date functions can also be used in arithmetic   i.e ```SELECT DATE_ADD(rescue_date, INTERVAL 3 DAY) FROM pet_rescue;```   
     - Special registers such as **CURRENT_DATE** and **CURRENT_TIME** also exist. 

     ```
     SELECT 
          RESCUEDATE, 
          DAY(RESCUEDATE), 
          month(rescuedate), YEAR(RESCUEDATE),
          DATE_ADD(RESCUEDATE, INTERVAL 3 DAY) AS after_3_days,
          DATE_ADD(RESCUEDATE, INTERVAL 1 YEAR) AS target_give_date,
          DATE_SUB(RESCUEDATE, INTERVAL 3 DAY) AS before_3_days,
          DATEDIFF(CURDATE(), RESCUEDATE) AS days_difference,
     FROM_DAYS(DATEDIFF(CURRENT_DATE, RESCUEDATE)) AS since_yy_mm_dd
	FROM PETRESCUE;
     ```


### Sub-queries
Is basically a query inside another query.

There are several use cases for sub-queries such as: 
- Filtering in where clauses using aggregate functions
- Substitute a column
- Derived tables or table expressions


1. We can use sub-queries for filtering 
     ```
     SELECT * from EMPLOYEES 
     WHERE SALARY < (SELECT AVG(SALARY) FROM EMPLOYEES)
     ```
     Another example is:

     ```
     SELECT 
          F_NAME, 
          L_NAME
          FROM EMPLOYEES 
     WHERE B_DATE = (SELECT MIN(B_DATE) FROM EMPLOYEES);
     ```

2. We can also use a sub-query when we need to add another column, and even use it for comparison purposes:


     ```
     WITH sub_comparison AS (
          SELECT 
 		EMP_ID, 
    	     SALARY, 
    	     (SELECT MAX(SALARY) FROM EMPLOYEES) AS MAX_SALARY,
    	     (SELECT AVG(SALARY) FROM EMPLOYEES) AS AVG_SALARY
 	FROM EMPLOYEES 
     )
     SELECT
   	     EMP_ID,
          SALARY,
          MAX_SALARY,
          AVG_SALARY,
          MAX_SALARY - SALARY AS max_difference,
          SALARY - AVG_SALARY AS mean_difference
   	FROM sub_comparison;
     ```

3. We can use sub-queries for derived tables. For example, get the average salary of the top 5 highest earners in the company.

     ```
     SELECT 
	AVG(SALARY)
     FROM (
        SELECT 
          SALARY 
          FROM EMPLOYEES ORDER BY SALARY DESC LIMIT 5
    ) AS SALARY_TABLE;
     ```

4. Find the employees whose age is older than the average age of all employees.

     ```
     SELECT 
	     F_NAME,
          L_NAME,
          SALARY,
          (DATEDIFF(CURRENT_DATE, B_DATE) / 365) AS computed_years,
          YEAR(FROM_DAYS(DATEDIFF(CURRENT_DATE, B_DATE))) AS  years
     FROM
          EMPLOYEES
          WHERE (DATEDIFF(CURRENT_DATE, B_DATE) / 365) > 
     (SELECT AVG((DATEDIFF(CURRENT_DATE, B_DATE) / 365)) AS average_age FROM EMPLOYEES)
     ```
5. We can also use sub-queries to create a column, just like a window function would do.

     ```
     SELECT 
	     JOBS_ID,
          YEAR(FROM_DAYS(DATEDIFF(CURRENT_DATE, START_DATE))) AS years_of_service,
          (SELECT AVG(YEAR(FROM_DAYS(DATEDIFF(CURRENT_DATE, START_DATE)))) FROM JOB_HISTORY)
     FROM JOB_HISTORY;
     ```