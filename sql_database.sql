CREATE DATABASE employee_db;

USE employee_db; 
CREATE TABLE employees(
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_name VARCHAR(100),
    experience INT,
    projects_completed INT,
    attendance FLOAT,
    training_hours INT,
    performance_score FLOAT
);

ALTER TABLE employees
ADD COLUMN predicted_score FLOAT;

SELECT * FROM employees;