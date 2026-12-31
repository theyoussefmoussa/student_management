import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

conn = psycopg.connect(
    dbname = os.getenv('dbname'),
    user = os.getenv('user'),
    password = os.getenv('password'),
    host = os.getenv('host'),
    port = os.getenv('port')
)

print("Connection to the database established successfully!")
conn.close()