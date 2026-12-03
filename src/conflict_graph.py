import networkx as nx


def build_conflict_graph(G):

    H = nx.Graph()

    # Add all original nodes
    H.add_nodes_from(G.nodes())

    # Check nodes within two hops
    for node in G.nodes():

        paths = nx.single_source_shortest_path_length(
            G,
            node,
            cutoff=2
        )

        for neighbour, distance in paths.items():

            if node != neighbour:
                H.add_edge(node, neighbour)

    return H