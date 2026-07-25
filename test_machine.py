from models.machine import Machine
assembly = Machine(
    "M001",
    "Assembly station",
    "Line A",
    "Assembly"
)

print(assembly.machine_id)
print(assembly.name)
print(assembly.temperature)
print(assembly.status)
