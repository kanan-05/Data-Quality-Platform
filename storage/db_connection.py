import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

def get_connection():
    """
    Creates and returns a connection to the MySQL database.
    Any file in the project can call this function to get a connection.
    """
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),         # localhost
        user=os.getenv("DB_USER"),         # root
        password=os.getenv("DB_PASSWORD"), # your password from .env
        database=os.getenv("DB_NAME")      # data_quality_db
    )
    return connection