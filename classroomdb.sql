DROP DATABASE IF EXISTS college_db;
CREATE DATABASE college_db;
USE college_db;

-- 1. Create Tables
CREATE TABLE Department (
    DepartmentID VARCHAR(10) PRIMARY KEY,
    DepartmentName VARCHAR(100)
);

CREATE TABLE Teacher (
    TeacherID VARCHAR(10) PRIMARY KEY,
    TeacherName VARCHAR(100),
    DepartmentID VARCHAR(10),
    FOREIGN KEY (DepartmentID) REFERENCES Department(DepartmentID)
);

CREATE TABLE Classroom (
    RoomID VARCHAR(10) PRIMARY KEY,
    RoomNumber VARCHAR(50),
    Capacity INT
);

CREATE TABLE Course (
    CourseID VARCHAR(10) PRIMARY KEY,
    CourseName VARCHAR(100),
    TeacherID VARCHAR(10),
    RoomID VARCHAR(10),
    FOREIGN KEY (TeacherID) REFERENCES Teacher(TeacherID),
    FOREIGN KEY (RoomID) REFERENCES Classroom(RoomID)
);

CREATE TABLE Student (
    StudentID VARCHAR(10) PRIMARY KEY,
    StudentName VARCHAR(100),
    Email VARCHAR(100)
);

CREATE TABLE Enrollment (
    EnrollmentID VARCHAR(10) PRIMARY KEY,
    StudentID VARCHAR(10),
    CourseID VARCHAR(10),
    Grade VARCHAR(5),
    FOREIGN KEY (StudentID) REFERENCES Student(StudentID),
    FOREIGN KEY (CourseID) REFERENCES Course(CourseID)
);

-- 2. Insert Initial Sample Data
INSERT INTO Department VALUES ('D01', 'Computer Science'), ('D02', 'Mathematics'), ('D03', 'Physics');
INSERT INTO Teacher VALUES ('T01', 'Dr. Sharma', 'D01'), ('T02', 'Prof. Gupta', 'D02'), ('T03', 'Dr. Patel', 'D01'), ('T04', 'Dr. Verma', 'D03');
INSERT INTO Classroom VALUES ('R01', 'A101', 40), ('R02', 'B205', 30), ('R03', 'Lab-C', 25), ('R04', 'C301', 35);
INSERT INTO Course VALUES ('C01', 'Database', 'T01', 'R01'), ('C02', 'Mathematics', 'T02', 'R02'), ('C03', 'Programming', 'T03', 'R03'), ('C04', 'Physics', 'T04', 'R04');
INSERT INTO Student VALUES ('S001', 'Raj Kumar', 'raj@college.edu'), ('S002', 'Maya Singh', 'maya@college.edu'), ('S003', 'Ali Khan', 'ali@college.edu'), ('S004', 'Priya Joshi', 'priya@college.edu');
INSERT INTO Enrollment VALUES ('E01', 'S001', 'C01', 'A'), ('E02', 'S002', 'C02', 'B+'), ('E03', 'S001', 'C03', 'A-'), ('E04', 'S003', 'C01', 'B'), ('E05', 'S002', 'C04', 'A'), ('E06', 'S004', 'C03', 'B+');

-- Task 1: Basic INSERT Operations
INSERT INTO Student (StudentID, StudentName, Email) 
VALUES ('S005', 'Sarah Ahmed', 'sarah@college.edu');

INSERT INTO Course (CourseID, CourseName, TeacherID, RoomID) 
VALUES ('C05', 'Artificial Intelligence', 'T01', 'R01');

INSERT INTO Teacher (TeacherID, TeacherName, DepartmentID) 
VALUES ('T05', 'Dr. Kumar', 'D01');

INSERT INTO Department (DepartmentID, DepartmentName) 
VALUES ('D04', 'Data Science');

SELECT * FROM Student;

SELECT * FROM Course;

SELECT * FROM Teacher;


SELECT Student.StudentName, Course.CourseName
FROM Student
JOIN Enrollment ON Student.StudentID = Enrollment.StudentID
JOIN Course ON Enrollment.CourseID = Course.CourseID;

SELECT Course.CourseName, Teacher.TeacherName 
FROM Course 
INNER JOIN Teacher ON Course.TeacherID = Teacher.TeacherID;

SELECT Student.StudentName, Course.CourseName, Enrollment.Grade 
FROM Enrollment 
INNER JOIN Student ON Enrollment.StudentID = Student.StudentID 
INNER JOIN Course ON Enrollment.CourseID = Course.CourseID;
