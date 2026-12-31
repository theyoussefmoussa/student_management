from database.connection import get_connection
from src.utils import (
    validate_student_level,
    validate_student_name,
    validate_student_username,
)


def add_student():
    username = validate_student_username(input("Enter the student's username: "))
    student_name = validate_student_name(input("Enter the student's name: "))
    student_level = validate_student_level(input("Enter the student's level: "))

    conn = get_connection()

    if conn is not None:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students (username, student_name, student_level) VALUES (%s, %s, %s)",
            (username, student_name, student_level)
        )
        print(f"Student {username} added successfully.")
        conn.commit()
        cursor.close()
        conn.close()