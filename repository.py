import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


class PostgresRepository:

    def __init__(self):
        self.database_url = os.getenv("DATABASE_URL")

        # Table create only once
        with psycopg.connect(self.database_url) as conn:
            with conn.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users(
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100),
                        email VARCHAR(100)
                    )
                """)
                conn.commit()

    def get_all_users(self):
        with psycopg.connect(self.database_url) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id, name, email FROM users"
                )

                rows = cursor.fetchall()

                users = []

                for row in rows:
                    users.append({
                        "id": row[0],
                        "name": row[1],
                        "email": row[2]
                    })

                return users

    def add_user(self, name, email):
        with psycopg.connect(self.database_url) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO users(name, email)
                    VALUES(%s, %s)
                    """,
                    (name, email)
                )
                conn.commit()

    def close(self):
        pass