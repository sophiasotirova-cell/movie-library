from mariadb import connect
from os import environ
from dotenv import load_dotenv

load_dotenv()

def _get_connection():
    return connect(
        user=environ["DB_USER"],
        password=environ["DB_PASSWORD"],
        host=environ.get("DB_HOST", "localhost"),
        port=int(environ.get("DB_PORT", "3306")),
        database=environ["DB_NAME"],
    )

def read_query(sql: str, sql_params= ()) -> list[tuple]:
    with _get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql, sql_params)
        return list(cursor)
    
def insert_query(sql: str, sql_params = ()) -> int:
    with _get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql, sql_params)
        connection.commit()
        return cursor.lastrowid
    
def update_query(sql: str, sql_params = ()) -> int:
    with _get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql, sql_params)
        connection.commit()
        return cursor.rowcount