import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():

    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


def get_students():

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                SELECT student_id, student_name, email
                FROM students
            """)

            return cur.fetchall()



def get_student_by_id(student_id: int):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                SELECT student_name, email
                FROM students
                WHERE student_id = %s;
            """, (student_id,))

            result = cur.fetchone()

            return result
