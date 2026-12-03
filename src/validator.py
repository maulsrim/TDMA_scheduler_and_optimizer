
def validate_schedule(H, colors):

    # Check whether all nodes are assigned
    if set(H.nodes()) != set(colors.keys()):
        return False, "Some nodes are missing from the schedule"

    # Check slot identifiers
    if any(
        type(slot) is not int or slot < 0
        for slot in colors.values()
    ):
        return False, "Invalid time slot assignment"

    # Check all conflict edges
    for node_a, node_b in H.edges():

        if colors[node_a] == colors[node_b]:
            return False, (
                f"Collision detected between "
                f"{node_a} and {node_b}"
            )

    return True, "Schedule verified conflict-free"
