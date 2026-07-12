CREATE DATABASE internship_tracking_systemdb;

USE internship_tracking_systemdb;

CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    department VARCHAR(100),
    semester VARCHAR(20)
);

CREATE TABLE internships (
    internship_id INT AUTO_INCREMENT PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL,
    position VARCHAR(100) NOT NULL,
    location VARCHAR(100),
    duration VARCHAR(50),
    stipend VARCHAR(50),
    deadline DATE
);

CREATE TABLE applications (
    application_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    internship_id INT,
    application_date DATE,
    status VARCHAR(50),

    FOREIGN KEY (student_id) REFERENCES students(student_id)
    ON DELETE CASCADE,

    FOREIGN KEY (internship_id) REFERENCES internships(internship_id)
    ON DELETE CASCADE
);

INSERT INTO students(full_name,email,phone,department,semester)VALUES
    ('Suhana Paudel','suhana@gmail.com','9877655111','BCA','4th'),
    ('Sita KC','sita11@gmail.com','9876543210','BCA','4th'),
    ('Hari Bahadur','hari123@gmail.com','9876523102','BCA','4th');

INSERT INTO internships(company_name,position,location,duration,stipend,deadline)
VALUES
    ('ABC Tech','Python Intern','Kathmandu','3 Months','10000','2026-08-15'),
    ('XYZ Solutions','Web Developer Intern','Pokhara','6 Months','15000','2026-08-20'),
    ('CodeTech','SQL Intern','Chitwan','5 months','12000','2026-07-13');

INSERT INTO applications(student_id,internship_id,application_date,status)VALUES
    (1,1,'2026-07-10','Pending'),
    (2,2,'2026-07-13','Pending'),
    (3,3,'2026-07-08','Pending');