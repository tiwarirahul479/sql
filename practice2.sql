USE college;

SHOW TABLES;

DROP TABLE student;

CREATE TABLE student (
	rollno INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT NOT NULL,
    grade VARCHAR(1),
    city VARCHAR(50)
);

INSERT INTO student (rollno, name, marks, grade, city) 
VALUES 
(101, "anil", 78, "C", "Pune"),
(102, "bhumika", 93, "A", "Mumbai"),
(103, "chetan", 85, "B", "Mumbai"),
(104, "dhruv", 96, "A", "Delhi"),
(105, "emanuel", 12, "F", "Delhi"),
(106, "farah", 82, "B", "Delhi");

INSERT INTO student VALUES (107, "raju", 75, "B", "Delhi");

SELECT * FROM student;
SELECT DISTINCT city, grade FROM student;
SELECT * FROM student WHERE city = "delhi";
SELECT * FROM student WHERE marks BETWEEN 80 AND 90 LIMIT 1;

SELECT * FROM student 
WHERE city NOT IN ("Pune")
ORDER BY grade DESC;

SELECT MIN(marks) FROM student;

SELECT grade, COUNT(grade) FROM student
WHERE city IN ("Delhi", "Mumbai")
GROUP BY grade
ORDER BY grade
LIMIT 5;

SELECT city, avg(marks) FROM student
GROUP BY city
ORDER BY city;

SELECT city, count(rollno) FROM student
GROUP BY city
HAVING max(marks) > 95;

SELECT city, count(rollno) FROM student
WHERE grade = "A"
GROUP BY city
HAVING max(marks) > 90
ORDER BY city ASC;

SET SQL_SAFE_UPDATES = 0;

UPDATE student
SET grade = "O"
WHERE grade = "A";

SELECT * FROM student;

UPDATE student
SET marks = marks + 1;

DELETE FROM student
WHERE marks < 35;

DELETE FROM student;

ALTER TABLE student
ADD COLUMN age INT DEFAULT 18;

ALTER TABLE student
DROP COLUMN age;

ALTER TABLE student
RENAME TO college_student;

TRUNCATE TABLE student;

SELECT * FROM student
WHERE marks > (SELECT AVG(marks) FROM student);

SELECT name, rollno FROM student
WHERE rollno IN (SELECT rollno FROM student
WHERE rollno % 2 = 0);

SELECT rollno FROM student
WHERE rollno % 2 != 0;

SELECT * FROM student
WHERE marks = (SELECT MAX(marks) FROM student
WHERE city = "delhi");

SELECT MAX(marks)
FROM (SELECT * FROM student WHERE city = "delhi") AS temp;

CREATE VIEW stud_view AS
SELECT rollno, name, marks FROM student;

SELECT * FROM stud_view;

DROP VIEW stud_view;