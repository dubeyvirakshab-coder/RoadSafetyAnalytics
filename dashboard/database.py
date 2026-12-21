
import mysql.connector
import pandas as pd


def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Virakshab@454",
        database="road_safety_analytics"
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
