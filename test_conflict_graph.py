from src.topology import build_topology
from src.conflict_graph import build_conflict_graph

nodes = {
    "A": [0, 0],
    "B": [300, 0],
    "C": [600, 0]
}

G = build_topology(nodes)

H = build_conflict_graph(G)

print("Original Graph Edges:", list(G.edges()))

print("Conflict Graph Edges:", list(H.edges()))

print("Conflict Graph Nodes:", list(H.nodes()))