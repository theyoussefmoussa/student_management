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


def deactivate_student():
    username = validate_student_username(
        input("Enter the student's username to deactivate: ")
    )

    conn = get_connection()

    if conn is None:
        print("Database connection failed.")
        return

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE students
            SET is_active = FALSE
            WHERE username = %s AND is_active = TRUE
            RETURNING username
            """,
            (username,)
        )

        result = cursor.fetchone()

        if result:
            conn.commit()
            print(f"Student {username} deactivated successfully.")
        else:
            print("Student not found or already deactivated.")

    except Exception as e:  # noqa: BLE001
        print(f"Error deactivating student: {e}")

    finally:
        if cursor:
            cursor.close()
        conn.close()

def remove_student():
    username = validate_student_username(
        input("Enter the student's username to remove: ")
    )

    conn = get_connection()

    if conn is None:
        print("Database connection failed.")
        return

    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                """
                    DELETE FROM students
                    WHERE username = %s
                    RETURNING username
                    """,
                (username,)
            )

            result = cursor.fetchone()

            if result:
                print(f"Student {username} removed successfully.")
            else:
                print("Student not found.")

    except Exception as e:  # noqa: BLE001
        print(f"Error removing student: {e}")

    finally:
        conn.close()
def view_students():
    conn = get_connection()

    if conn is None:
        print("Database connection failed.")
        return

    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT username, student_name, student_level, is_active
                FROM students
                ORDER BY username
                """
            )

            students = cursor.fetchall()

            if not students:
                print("No students found.")
                return

            print("\n========== Students List ==========")

            for student in students:
                username, name, level, is_active = student

                status = "Active" if is_active else "Inactive"

                print(f"""
Username: {username}
Name: {name}
Level: {level}
Status: {status}
------------------------------------""")

    except Exception as e:  # noqa: BLE001
        print(f"Error fetching students: {e}")

    finally:
        conn.close()