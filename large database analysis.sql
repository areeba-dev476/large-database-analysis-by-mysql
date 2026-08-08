create database people_db;
use people_db;

CREATE TABLE people (
    person_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    gender VARCHAR(10),
    age INT,
    email VARCHAR(100),
    phone VARCHAR(30),
    city VARCHAR(100),
    country VARCHAR(100),
    job_title VARCHAR(100),
    department VARCHAR(50),
    salary INT,
    hire_date DATE
);
SELECT * FROM people;

SELECT COUNT(*) AS total_records
FROM people;

SELECT MIN(person_id) AS first_id,
       MAX(person_id) AS last_id
FROM people;

SELECT * FROM people
WHERE age > 40;

SELECT * FROM people
ORDER BY salary DESC
LIMIT 10;

SELECT  AVG(salary) AS average_salary FROM people;
