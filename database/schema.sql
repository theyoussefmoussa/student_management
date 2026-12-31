
-- Create ENUM type
CREATE TYPE student_level AS ENUM (
    'fundamentals',
    'level_one',
    'level_two',
    'level_three',
    'level_four',
    'level_five',
    'level_six',
    'level_seven',
    'level_eight',
    'level_nine'
);

-- Create students table
CREATE TABLE IF NOT EXISTS students (
    username VARCHAR(50) PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    student_level student_level NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);