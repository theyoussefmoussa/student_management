from src.constants import (
    MAXIMUM_STUDENT_NAME_LENGTH,
    MAXIMUM_STUDENT_USERNAME_LENGTH,
    MINIMUM_STUDENT_NAME_LENGTH,
    MINIMUM_STUDENT_USERNAME_LENGTH,
    STUDENT_LEVELS,
)


def validate_student_name(student_name):
    while True:
        student_name = student_name.strip()
        student_name = student_name.title()
        if len(student_name) < MINIMUM_STUDENT_NAME_LENGTH:
            print(
                f"Student name must be at least "
                f"{MINIMUM_STUDENT_NAME_LENGTH} characters long."
            )
            student_name = input("Enter the student's name: ")

        elif len(student_name) > MAXIMUM_STUDENT_NAME_LENGTH:
            print(
                f"Student name cannot exceed "
                f"{MAXIMUM_STUDENT_NAME_LENGTH} characters."
            )
            student_name = input("Enter the student's name: ")

        else:
            return student_name


def validate_student_username(username):
    while True:
        username = username.strip().lower()

        if len(username) < MINIMUM_STUDENT_USERNAME_LENGTH:
            print(
                f"Username must be at least "
                f"{MINIMUM_STUDENT_USERNAME_LENGTH} characters long."
            )
            username = input("Enter the student's username: ")

        elif len(username) > MAXIMUM_STUDENT_USERNAME_LENGTH:
            print(
                f"Username cannot exceed "
                f"{MAXIMUM_STUDENT_USERNAME_LENGTH} characters."
            )
            username = input("Enter the student's username: ")

        else:
            return username


def validate_student_level(student_level):
    student_level = student_level.strip().lower()

    while student_level not in STUDENT_LEVELS:
        print(
            f"Invalid student level. Please choose from: "
            f"{', '.join(STUDENT_LEVELS)}"
        )
        student_level = input("Enter the student's level: ").strip().lower()

    return student_level