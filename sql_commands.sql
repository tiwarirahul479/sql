CREATE DATABASE college;
CREATE DATABASE IF NOT EXISTS college;

DROP DATABASE test1;
DROP DATABASE IF EXISTS test1;

USE college;

SHOW DATABASES;
SHOW TABLES;

CREATE TABLE student (
	roll INT PRIMARY KEY,
    name VARCHAR(50)
);

INSERT INTO student VALUES (101, "Rahul");
INSERT INTO student VALUES (102, "Rishabh");

INSERT INTO student
(roll, name) 
VALUES 
(101, "Rahul"),
(102, "Rishabh"),
(103, "Aman");

SELECT * FROM student;

DROP TABLE student;

CREATE TABLE stud1 (
	id INT PRIMARY KEY,
    name VARCHAR(50),
    city VARCHAR(50),
    age INT DEFAULT 18,
    CONSTRAINT age_check CHECK (age >= 18 AND city = "Delhi")
);

INSERT INTO stud1 VALUES (101, "rahul", "Delhi", 19);
INSERT INTO stud1 (id, name, city) VALUES (102, "tarun", "delhi");
INSERT INTO stud1 (id, name, city) VALUES (103, "ram", "delhi");

SELECT * FROM stud1;

SHOW DATABASES;
