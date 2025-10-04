USE college;

SHOW TABLES;

CREATE TABLE dept (
	id INT PRIMARY KEY,
    name VARCHAR(50)
);

CREATE TABLE teacher (
	id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES dept(id) 
    ON DELETE CASCADE
    ON UPDATE CASCADE
);

INSERT INTO dept
VALUES
(101, "English"),
(102, "Science");

UPDATE dept
SET id = 103
WHERE id = 102;

INSERT INTO teacher
VALUES
(101, "Rahul", 101),
(102, "Raj", 102);

DROP TABLE teacher;

SELECT * FROM dept;
SELECT * FROM teacher;