CREATE TABLE IF NOT EXISTS students (
    username VARCHAR(50) PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    student_level VARCHAR(50) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);