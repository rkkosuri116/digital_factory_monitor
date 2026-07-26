from models.machine import Machine

assembly = Machine(
    "M001",
    "Assembly Station",
    "Line A",
    "Assembly"
)

for i in range(20):

    assembly.generate_sensor_data()

    print(f"\nIteration {i+1}")
    print(f"Status      : {assembly.status}")
    print(f"Temperature : {assembly.temperature}")
    print(f"Vibration   : {assembly.vibration}")
    print(f"Power       : {assembly.power}")
    print(f"RPM         : {assembly.rpm}")
    print(f"Timestamp   : {assembly.timestamp}")