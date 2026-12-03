import networkx as nx

G = nx.Graph()

G.add_edge("Radio_A", "Radio_B")
G.add_edge("Radio_B", "Radio_C")

print("Nodes:", G.nodes())
print("Edges:", G.edges())
