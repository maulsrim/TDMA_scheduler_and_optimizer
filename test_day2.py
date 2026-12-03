from src.topology import build_topology
from src.conflict_graph import build_conflict_graph
from src.coloring import dsatur_coloring


nodes = {
    "A": [0, 0],
    "B": [300, 0],
    "C": [600, 0],
    "D": [1200, 0]
}

# Step 1: Original graph
G = build_topology(nodes)

# Step 2: Conflict graph
H = build_conflict_graph(G)

# Step 3: Graph colouring
colors = dsatur_coloring(H)


print("Original Graph:", list(G.edges()))

print("Conflict Graph:", list(H.edges()))

print("\nNode to Slot Mapping:")

for node, color in colors.items():
    print(node, ":", color)