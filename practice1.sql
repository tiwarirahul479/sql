CREATE DATABASE my_company1;

SHOW DATABASES;

USE my_company1;
CREATE TABLE employee (
	id INT PRIMARY KEY,
    name VARCHAR(50),
    salary FLOAT
);

INSERT INTO employee 
VALUES 
(1, "adam", 25000.00),
(2, "bob", 30000.00),
(3, "casey", 40000.00);

SELECT * FROM employee;
