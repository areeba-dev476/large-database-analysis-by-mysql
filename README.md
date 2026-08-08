# 📊 40K People Database Analysis

## 📌 Project Overview

This project is a practice project for learning **data generation, data handling, and SQL analysis** using a large synthetic dataset.

I used **Python and Faker** to generate approximately **40,000 fake people records**, saved the data as a CSV file, and used **MySQL** to store and analyze the data.

The project combines:

* 🐍 Python
* 🎲 Faker
* 📊 Pandas
* 🔢 NumPy
* 🗄️ MySQL
* 💻 SQL
* 🐙 Git & GitHub

---

## 📁 Project Files

### 1. `database mysql.py`

This Python script generates approximately **40,000 synthetic people records** using the Faker library.

The generated data includes information such as:

* Person ID
* First name
* Last name
* Gender
* Age
* Email
* Phone number
* City
* Country
* Job title
* Department
* Salary
* Hire date

The data is then stored in a CSV file named:

```text
people_data.csv
```

### 2. `people_data.csv`

This file contains the generated synthetic dataset.

The dataset contains approximately **40,000 records** and can be imported into MySQL for database analysis.

The data is completely synthetic and does not represent real people.

### 3. `large database analysis.sql`

This file contains the SQL queries used to practice analyzing and handling the dataset in MySQL.

The queries cover operations such as:

* `SELECT`
* `WHERE`
* `ORDER BY`
* `GROUP BY`
* `HAVING`
* `COUNT()`
* `AVG()`
* `SUM()`
* `MIN()`
* `MAX()`
* Filtering
* Sorting
* Aggregation
* Data analysis

---

## 🐍 Data Generation

The dataset was generated using Python with the **Faker** library.

Example workflow:

```text
Python
   ↓
Faker
   ↓
Generate ~40,000 people
   ↓
Pandas DataFrame
   ↓
people_data.csv
   ↓
MySQL
   ↓
SQL Analysis
```

---

## 🗄️ MySQL Analysis

The generated CSV data can be imported into MySQL and analyzed using SQL.

For example:

```sql
SELECT COUNT(*) AS total_people
FROM people;
```

Other analysis queries can be found in:

```text
large database analysis.sql
```

---

## 📊 Example Analysis

Some of the questions explored using SQL include:

### How many people are in the database?

```sql
SELECT COUNT(*) AS total_people
FROM people;
```

### What are the highest salaries?

```sql
SELECT *
FROM people
ORDER BY salary DESC
LIMIT 10;
```

### What is the average salary?

```sql
SELECT AVG(salary) AS average_salary
FROM people;
```

### How many people are in each department?

```sql
SELECT department,
       COUNT(*) AS total_people
FROM people
GROUP BY department;
```

### What is the average salary by department?

```sql
SELECT department,
       AVG(salary) AS average_salary
FROM people
GROUP BY department;
```

---

## 🛠️ How to Run the Project

### Step 1 — Install Python libraries

```bash
pip install faker pandas numpy
```

### Step 2 — Generate the dataset

Run:

```bash
py -3.12 "database mysql.py"
```

The script will generate:

```text
people_data.csv
```

containing approximately 40,000 synthetic records.

### Step 3 — Import the CSV into MySQL

Create a database and table in MySQL, then import `people_data.csv` into the table.

### Step 4 — Run SQL analysis

Open:

```text
large database analysis.sql
```

and execute the queries in MySQL Workbench.

---

## 🎯 Project Goals

The main purpose of this project is to practice:

* Generating synthetic data
* Handling large datasets
* Working with CSV files
* Creating and managing MySQL databases
* Writing SQL queries
* Filtering and sorting data
* Performing aggregation
* Understanding database analysis
* Using Git and GitHub for project management

---

## 📚 What I Learned

Through this project, I practiced connecting different parts of a data workflow:

**Python → CSV → MySQL → SQL Analysis**

This project is part of my learning journey in **Data Science, Python, SQL, and Data Handling**.

---

## ⚠️ Dataset Note

All people in this dataset are **synthetically generated** using Faker.

The dataset does not contain real personal information.

The Python generator can reproduce the dataset whenever needed.

---

## 👩‍💻 Author

**Areeba**

Student of Economics with Data Science.

This project was created for learning and practicing data handling and SQL.
