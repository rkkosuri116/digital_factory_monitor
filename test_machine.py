from models.machine import Machine
assembly = Machine(
    "M001",
    "Assembly Station",
    "Line A",
    "Assembly"
)

for i in range(10):
    assembly.generate_sensor_data()
    print(assembly.status)