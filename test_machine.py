from models.machine import Machine
assembly = Machine(
    "M001",
    "Assembly Station",
    "Line A",
    "Assembly"
)
assembly.generate_sensor_data()

print(assembly.temperature)
print(assembly.vibration)
print(assembly.power)
print(assembly.rpm)
print(assembly.timestamp)
print(assembly.status)