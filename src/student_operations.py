
from src.student_repository import deactivate_student as db_deactivate_student
from src.student_repository import (
    delete_student,
    get_student_by_username,
    get_students,
    insert_student,
)
from src.utils import (
    validate_student_level,
    validate_student_name,
    validate_student_username,
)


def add_student():
    username = validate_student_username(
        input("Enter the student's username: ")
    )

    student_name = validate_student_name(
        input("Enter the student's name: ")
    )

    student_level = validate_student_level(
        input("Enter the student's level: ")
    )

    try:
        if insert_student(username, student_name, student_level):
            print(f"Student {username} added successfully.")
        else:
            print("Database connection failed.")

    except Exception as e:  # noqa: BLE001
        print(f"Error adding student: {e}")


def deactivate_student():
    username = validate_student_username(
        input("Enter the student's username to deactivate: ")
    )

    try:
        result = db_deactivate_student(username)

        if result:
            print(f"Student {username} deactivated successfully.")
        else:
            print("Student not found, already deactivated, or connection failed.")

    except Exception as e:  # noqa: BLE001
        print(f"Error deactivating student: {e}")


def remove_student():
    username = validate_student_username(
        input("Enter the student's username to remove: ")
    )

    try:
        result = delete_student(username)

        if result:
            print(f"Student {username} removed successfully.")
        else:
            print("Student not found or database connection failed.")

    except Exception as e:  # noqa: BLE001
        print(f"Error removing student: {e}")


def view_students():
    try:
        students = get_students()

        if students is None:
            print("Database connection failed.")
            return

        if not students:
            print("No students found.")
            return

        print("\n========== Students List ==========")

        for username, name, level, is_active in students:
            status = "Active" if is_active else "Inactive"

            print(f"""
Username: {username}
Name: {name}
Level: {level}
Status: {status}
------------------------------------""")

    except Exception as e:  # noqa: BLE001
        print(f"Error fetching students: {e}")

def view_student_by_username():
    username = validate_student_username(
        input("Enter the student's username to view: ")
    )

    try:
        student = get_student_by_username(username)

        if student is None:
            print("Student not found or database connection failed.")
            return

        username, name, level, is_active = student
        status = "Active" if is_active else "Inactive"

        print(f"""
Username: {username}
Name: {name}
Level: {level}
Status: {status}
-------------------------------------
""")

    except Exception as e:  # noqa: BLE001
        print(f"Error fetching student: {e}")