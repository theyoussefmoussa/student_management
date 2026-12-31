import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():

    conn = psycopg.connect(
        dbname = os.getenv('dbname'),
        user = os.getenv('user'),
        password = os.getenv('password'),
        host = os.getenv('host'),
        port = os.getenv('port')
)
    return conn

connection = get_connection()

if connection is not None:
    print("Connection to the database was successful.")
    connection.close()
else: 
    print("Failed to connect to the database.")