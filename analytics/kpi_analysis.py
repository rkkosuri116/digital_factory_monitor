from database.db_connection import create_connection

def average_temperature(cursor):

    query = """
    SELECT machine_id,
    AVG(temperature) AS average_temperature
    FROM sensor_data
    GROUP BY machine_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Average Temperature")
    print("-" * 35)

    for row in results:
        print(f"{row[0]:<10}{row[1]:.2f} °C")

def average_power(cursor):

    query = """
    SELECT machine_id,
    AVG(power_consumption) AS Average_Power
    FROM sensor_data
    GROUP BY machine_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Average Power")
    print("-" *35)

    for row in results:
        print(f"{row[0]:<10}{row[1]:.2f} Kwh")

def average_vibration(cursor):

    query = """
    SELECT machine_id,
    AVG(power_consumption) AS Average_Vibration
    FROM sensor_data
    GROUP BY machine_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Average Vibration")
    print("-" *35)

    for row in results:
        print(f"{row[0]:<10}{row[1]:.2f} Hz")


def average_rpm(cursor):

    query = """
    SELECT machine_id,
    AVG(rpm) AS Average_RPM
    FROM sensor_data
    GROUP BY machine_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Average RPM")
    print("-" *35)

    for row in results:
        print(f"{row[0]:<10}{row[1]:.2f} rpm")

def total_sensor_record(cursor):

    query = """
    SELECT COUNT(*) 
    FROM sensor_data;
    """

    cursor.execute(query)
    results = cursor.fetchone()
    print("\n Total Sensor Record")
    print("-" *35)

    print(results[0])

def record_per_machine(cursor):
    query = """
    SELECT machine_id,
    COUNT(*)
    FROM sensor_data
    GROUP BY machine_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Record Per Machine")
    print("-" * 30)

    for row in results:
        print(f"{row[0]:<10}{row[1]:<10}")

def machine_state_distribution(cursor):
    query = """
    SELECT machine_status,
    COUNT(*) AS record_count
    FROM sensor_data
    GROUP BY machine_status;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Machine State Distribution")
    print("-"*35)

    for row in results:
        print(f"{row[0]:<15}{row[1]:<15}")

def machine_utilization(cursor):
    query = """
    SELECT machine_id,
    COUNT(*) AS total_records,
    SUM(CASE
    WHEN machine_status = 'running'
    THEN 1
    ELSE 0
    END) AS running_records
    FROM sensor_data
    GROUP BY machine_id;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Machine Utilization")
    print("-"* 30)

    for row in results:
        total_records = row[1]
        running_records = row[2]
        utlization = (running_records/total_records)*100
        print(f"{row[0]:<10}{utlization:.2f}%")

def fault_percentage(cursor):
    query = """
    SELECT machine_id,
    COUNT(*) AS total_records,
    SUM(CASE
    WHEN machine_status = 'fault'
    THEN 1
    ELSE 0
    END) AS fault_records
    FROM sensor_data
    GROUP BY machine_id;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Fault Percentage")
    print("-"* 30)

    for row in results:
        total_records = row[1]
        fault_records = row[2]
        fault_percentage = (fault_records/total_records)*100
        print(f"{row[0]:<10}{fault_percentage:.2f}%")

def idle_percentage(cursor):
    query = """
    SELECT machine_id,
    COUNT(*) AS total_records,
    SUM(CASE
    WHEN machine_status = 'idle'
    THEN 1
    ELSE 0
    END) AS idle_records
    FROM sensor_data
    GROUP BY machine_id;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Idle Percentage")
    print("-"* 30)

    for row in results:
        total_records = row[1]
        idle_records = row[2]
        idle_percentage = (idle_records/total_records)*100
        print(f"{row[0]:<10}{idle_percentage:.2f}%")

def maintenance_percentage(cursor):
    query = """
    SELECT machine_id,
    COUNT(*) AS total_records,
    SUM(CASE
    WHEN machine_status = 'maintenance'
    THEN 1
    ELSE 0
    END) AS maintenance_records
    FROM sensor_data
    GROUP BY machine_id;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Maintenance Percentage")
    print("-"* 30)

    for row in results:
        total_records = row[1]
        maintenance_records = row[2]
        maintenance_percentage = (maintenance_records/total_records)*100
        print(f"{row[0]:<10}{maintenance_percentage:.2f}%")
def maximum_temperature_per_machine(cursor):
    query = """
    SELECT machine_id,
    MAX(temperature) AS max_temperature
    FROM sensor_data
    GROUP BY machine_id;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Maximum Temperature Per Machine")
    print("-"*30)

    for row in results:
        print(f"{row[0]:<10}{row[1]:.2f}")

def maximum_vibration_per_machine(cursor):
    query = """
    SELECT machine_id,
    MAX(vibration) AS max_vibration
    FROM sensor_data
    GROUP BY machine_id;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n Maximum Vibration Per Machine")
    print("-"*30)

    for row in results:
        print(f"{row[0]:<10}{row[1]:.2f}")
def hottest_machine(cursor):
    query ="""
    SELECT machine_id,
    temperature
    FROM sensor_data
    ORDER BY temperature DESC
    LIMIT 1;
    """

    cursor.execute(query)
    results = cursor.fetchone()
    print("\n Hottest Machine")
    print("-"*30)

    print(f"\n Hottest Machine:{results[0]}")
    print(f"\n Temperature:{results[1]:.2f}°C")
def highest_power_consumer(cursor):
    query ="""
    SELECT machine_id,
    power_consumption
    FROM sensor_data
    ORDER BY power_consumption DESC
    LIMIT 1;
    """

    cursor.execute(query)
    results = cursor.fetchone()
    print("\n Highest Power Consumer")
    print("-"*30)

    print(f"\n Highest Power Consumer:{results[0]}")
    print(f"\n Power Consumption: {results[1]:.2f}Kwh")
def main():

    connection = create_connection()

    if connection is None:
        return
    
    cursor = connection.cursor()

    # Average KPIs
    average_temperature(cursor)
    average_power(cursor)
    average_vibration(cursor)
    average_rpm(cursor)

    # Record KPIs
    total_sensor_record(cursor)
    record_per_machine(cursor)
    machine_state_distribution(cursor)

    # Performance KPIs
    machine_utilization(cursor)
    fault_percentage(cursor)
    idle_percentage(cursor)
    maintenance_percentage(cursor)

    #Peak KPIs
    maximum_temperature_per_machine(cursor)
    maximum_vibration_per_machine(cursor)
    hottest_machine(cursor)
    highest_power_consumer(cursor)

    connection.close()

if __name__ == "__main__":
    main()