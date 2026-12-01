
import os
import mysql.connector
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

# Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME")
}

# Connect to MySQL
def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# Test database connection
if __name__ == "__main__":
    try:
        connection = get_connection()

        print("MySQL connected successfully!")

        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")

        print("Available tables:")
        for table in cursor.fetchall():
            print(table[0])

        cursor.close()
        connection.close()

    except mysql.connector.Error as error:
        print("Database Error:", error)