from src.scheduler import generate_schedule, print_schedule

colors = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 0
}

result = generate_schedule(colors)

nodes, matrix = result

print("Node to Slot Mapping:")
print(colors)

print_schedule(nodes, matrix)