from database.connection import get_connection


def add_student():
    username = input("Enter the student's username: ")
    student_name = input("Enter the student's name: ")
    student_level = input("Enter the student's level:")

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