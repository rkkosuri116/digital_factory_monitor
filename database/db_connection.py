import mysql.connector
from mysql.connector import Error


def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="digital_factory_user",
            password="Factory@2026",
            database="digital_factory"
        )

        if connection.is_connected():
            print("✅ Successfully connected to Digital Factory Database!")

        return connection

    except Error as e:
        print(f"❌ Error: {e}")
        return None


if __name__ == "__main__":
    conn = create_connection()

    if conn:
        conn.close()
        print("🔒 Connection closed.")