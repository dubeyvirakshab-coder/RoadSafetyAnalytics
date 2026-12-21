
import os
import mysql.connector
import pandas as pd
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return connection


def load_injury_data():
    connection = get_connection()

    try:
        query = """
            SELECT
                state_ut,
                year,
                injured_persons
            FROM rural_injuries
        """

        df = pd.read_sql(query, connection)
        return df

    finally:
        connection.close()
