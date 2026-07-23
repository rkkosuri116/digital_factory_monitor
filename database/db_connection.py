import mysql.connector
from mysql.connector import Error
from config.settings import DB_CONFIG

def create_connection():
    """
    Create and return a connection to the Digital Factory database.
    """

    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            print("✅ Successfully connected to Digital Factory Database!")

        return connection

    except Error as error:
        print(f"❌ Database connection failed: {error}")
        return None


if __name__ == "__main__":
    conn = create_connection()

    if conn:
        conn.close()
        print("🔒 Connection closed.")