from src.topology import build_topology

nodes = {
    "A": [0, 0],
    "B": [300, 0],
    "C": [900, 0]
}

G = build_topology(nodes)

print("Nodes:", list(G.nodes()))
print("Edges:", list(G.edges()))

print("Number of nodes:", G.number_of_nodes())
print("Number of edges:", G.number_of_edges())
