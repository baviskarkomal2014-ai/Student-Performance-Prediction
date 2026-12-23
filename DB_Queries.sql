CREATE DATABASE Student_Performance_DB;
USE Student_Performance_DB;

SHOW DATABASES;

CREATE TABLE Student_Records(
	student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    roll_num VARCHAR(3) NOT NULL UNIQUE,
    course VARCHAR(10),
    current_year VARCHAR(20),
    study_hours INT,
    attempt1_marks FLOAT,
    attempt4_marks FLOAT,
    attempt8_marks FLOAT,
    attempt12_marks FLOAT,
    attempt16_marks FLOAT,
    attempt20_marks FLOAT,
    result VARCHAR(10)
);

DESC Student_Records;

SELECT * FROM Student_Records;

SELECT student_id, name, roll_num, result FROM Student_Records;