import random
from datetime import datetime
from database.db_connection import create_connection


def generate_sensor_data(machine_id):

    temperature = round(random.uniform(35, 60), 2)
    vibration = round(random.uniform(0.10, 1.20), 2)
    power = round(random.uniform(4.5, 8.5), 2)
    rpm = random.randint(1450, 1550)

    status = "Running"

    return (
        machine_id,
        datetime.now(),
        temperature,
        vibration,
        power,
        rpm,
        status
    )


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

    machines = ["M001", "M002", "M003"]

    for machine in machines:

        data = generate_sensor_data(machine)

        insert_sensor_data(connection, data)

        print(f"Inserted: {data}")

    connection.close()


if __name__ == "__main__":
    main()