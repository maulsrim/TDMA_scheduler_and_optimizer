import networkx as nx
from .distance import calculate_distance

RADIO_RANGE = 500

def build_topology(nodes):

    G = nx.Graph()

    # Add all radios as nodes
    for node in nodes:
        G.add_node(node)

    # Check every pair of radios
    node_names = list(nodes.keys())

    for i in range(len(node_names)):
        for j in range(i + 1, len(node_names)):

            node_a = node_names[i]
            node_b = node_names[j]

            distance = calculate_distance(
                nodes[node_a],
                nodes[node_b]
            )

            if distance <= RADIO_RANGE:
                G.add_edge(node_a, node_b)

    return G
