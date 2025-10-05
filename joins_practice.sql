SHOW DATABASES;
USE college;

SHOW TABLES;
DROP TABLE student;

CREATE TABLE student (
	stu_id INT PRIMARY KEY,
    name VARCHAR(50)
);

CREATE TABLE course (
	stu_id INT PRIMARY KEY,
    course_name VARCHAR(50)
);

INSERT INTO student
VALUES
(101, "adam"),
(102, "bob"),
(103, "casey");

INSERT INTO course
VALUES
(102, "english"),
(105, "math"),
(103, "science"),
(107, "computer science");

TRUNCATE TABLE course;

SELECT * FROM student;
SELECT * FROM course;

SELECT * 
FROM student as s
INNER JOIN course as c
ON s.stu_id = c.stu_id;

SELECT * FROM course
LEFT JOIN student
ON student.stu_id = course.stu_id;

SELECT student.stu_id, student.name, course.course_name FROM student
RIGHT JOIN course
ON course.stu_id = student.stu_id;

SELECT *
FROM student
LEFT JOIN course
ON student.stu_id = course.stu_id
UNION
SELECT *
FROM student
RIGHT JOIN course
ON student.stu_id = course.stu_id;

SELECT *
FROM student
LEFT JOIN course
ON student.stu_id = course.stu_id
WHERE course.stu_id IS NULL;

SELECT *
FROM student
RIGHT JOIN course
ON student.stu_id = course.stu_id
WHERE student.stu_id IS NULL;

SELECT *
FROM student as s1
LEFT JOIN course as c1
ON s1.stu_id = c1.stu_id
WHERE c1.stu_id IS NULL
UNION
SELECT *
FROM student as s2
RIGHT JOIN course as c2
ON s2.stu_id = c2.stu_id
WHERE s2.stu_id IS NULL;

CREATE TABLE employee (
	id INT PRIMARY KEY,
    name VARCHAR(50),
    manager_id INT
);

INSERT INTO employee
VALUES
(101, "Rahul", 102),
(102, "Ravi", NULL),
(103, "Abhi", 101),
(104, "Abhay", 102),
(105, "Desi", 101);

SELECT a.name as Manager_Name, b.name
FROM employee as a
JOIN employee as b
ON a.id = b.manager_id;

SELECT stu_id FROM student
UNION
SELECT course_name FROM course;