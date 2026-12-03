def dsatur_coloring(G):

    colors = {}

    # Preserve node order for deterministic tie-breaking
    node_order = {
        node: index
        for index, node in enumerate(G.nodes())
    }

    while len(colors) < G.number_of_nodes():

        uncolored = [
            node for node in G.nodes()
            if node not in colors
        ]

        # Select node with highest saturation degree
        selected_node = max(
            uncolored,
            key=lambda node: (
                len({
                    colors[neighbor]
                    for neighbor in G.neighbors(node)
                    if neighbor in colors
                }),
                G.degree(node),
                -node_order[node]
            )
        )

        # Collect colours used by its neighbours
        used_colors = {
            colors[neighbor]
            for neighbor in G.neighbors(selected_node)
            if neighbor in colors
        }

        # Find the smallest available colour
        color = 0

        while color in used_colors:
            color += 1

        colors[selected_node] = color

    return colors