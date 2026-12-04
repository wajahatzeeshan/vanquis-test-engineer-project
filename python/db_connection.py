
import logging
import os

import pyodbc

# Update SERVER with the server name shown in SSMS.
# Examples: localhost, .\SQLEXPRESS


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

SERVER = os.getenv("DB_SERVER", r"WZNITRO\WZDEVMSSQLSVR")
DATABASE = os.getenv("DB_NAME", "BankingTestDB")
DRIVER = os.getenv(
    "DB_DRIVER",
    "ODBC Driver 18 for SQL Server"
)


def get_connection():

    connection_string = (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
        "Connection Timeout=30;"
    )

    return pyodbc.connect(connection_string)


if __name__ == "__main__":

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT DB_NAME()")

    result = cursor.fetchone()

    print("Successfully connected to:", result[0])

    cursor.close()
    connection.close()
