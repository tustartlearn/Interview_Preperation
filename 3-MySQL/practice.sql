-- ==========================================
-- SQL Practice File (3-MySQL)
-- Run this file using: python run_sql.py
-- ==========================================

-- 1. Clean up existing tables (safe re-run)
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

-- 2. Create tables
CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL,
    location TEXT
);

CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    role TEXT,
    salary INTEGER,
    dept_id INTEGER,
    hire_date TEXT,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);

-- 3. Insert sample data
INSERT INTO departments (dept_id, dept_name, location) VALUES
    (1, 'Engineering', 'Bengaluru'),
    (2, 'Product', 'Mumbai'),
    (3, 'Data Science', 'Hyderabad'),
    (4, 'HR', 'Delhi');

INSERT INTO employees (emp_id, name, role, salary, dept_id, hire_date) VALUES
    (101, 'Aarav', 'Backend Engineer', 120000, 1, '2023-04-10'),
    (102, 'Diya', 'Product Manager', 135000, 2, '2022-09-15'),
    (103, 'Rohan', 'Data Analyst', 95000, 3, '2024-01-20'),
    (104, 'Meera', 'Frontend Engineer', 110000, 1, '2023-11-01'),
    (105, 'Kabir', 'ML Engineer', 150000, 3, '2021-06-30'),
    (106, 'Ananya', 'HR Specialist', 75000, 4, '2024-03-12');

-- ==========================================
-- Practice Queries (Edit or add your own below!)
-- ==========================================

-- Query 1: View all employees
SELECT * FROM employees;

-- Query 2: Employees earning more than 100,000, sorted highest first
SELECT name, role, salary
FROM employees
WHERE salary > 100000
ORDER BY salary DESC;

-- Query 3: Join employees with their department names
SELECT e.name, e.role, d.dept_name, d.location
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;

-- Query 4: Average salary and headcount per department
SELECT d.dept_name,
       COUNT(e.emp_id) AS headcount,
       ROUND(AVG(e.salary), 2) AS avg_salary
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name
ORDER BY avg_salary DESC;
