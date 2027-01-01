
from database.connection import get_connection


def insert_student(username, student_name, student_level):
    conn = get_connection()

    if conn is None:
        return False

    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO students (username, student_name, student_level)
                VALUES (%s, %s, %s)
                """,
                (username, student_name, student_level)
            )

        return True

    finally:
        conn.close()


def deactivate_student(username):
    conn = get_connection()

    if conn is None:
        return None

    try:
        with conn, conn.cursor() as cursor:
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
            return result[0] if result else None

    finally:
        conn.close()


def delete_student(username):
    conn = get_connection()

    if conn is None:
        return None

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
            return result[0] if result else None

    finally:
        conn.close()


def get_students():
    conn = get_connection()

    if conn is None:
        return None

    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT username, student_name, student_level, is_active
                FROM students
                ORDER BY username
                """
            )

            return cursor.fetchall()

    finally:
        conn.close()

def get_student_by_username(username):
    conn = get_connection()

    if conn is None:
        return None

    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT username, student_name, student_level, is_active
                FROM students
                WHERE username = %s
                """,
                (username,)
            )

            return cursor.fetchone()

    finally:
        conn.close()