import random
from datetime import datetime
from database.db_connection import create_connection
from models.machine import Machine


def insert_sensor_data(connection, data):

    cursor = connection.cursor()

    query = """
    INSERT INTO sensor_data
    (machine_id, timestamp, temperature, vibration,
     power_consumption, rpm, machine_status)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(query, data)
    connection.commit()


def main():

    connection = create_connection()

    if connection is None:
        return

    machines = [
        Machine("M001","Assembly Station","Line A","Assembly"),
        Machine("M002","Packing Station","Line B","Packing"),
        Machine("M003","Inspection Station","Line C","Inspection")
    ]
    for _ in range(100):
        for machine in machines:
            machine.generate_sensor_data()
            data = machine.get_database_tuple()

            insert_sensor_data(connection, data)

            print(f"Inserted: {data}")

    connection.close()


if __name__ == "__main__":
    main()