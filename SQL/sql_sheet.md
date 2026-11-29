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
