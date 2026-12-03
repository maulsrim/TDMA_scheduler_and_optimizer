
def generate_schedule(colors):

    if not colors:
        return [], []

    # Preserve the node ordering
    nodes = list(colors.keys())

    # Find the total number of slots
    total_slots = max(colors.values()) + 1

    # Initialize Slot x Node matrix with zeros
    matrix = []

    for slot in range(total_slots):

        row = []

        for node in nodes:

            if colors[node] == slot:
                row.append(1)
            else:
                row.append(0)

        matrix.append(row)

    return nodes, matrix


def print_schedule(nodes, matrix):

    print("\nSTRUCTURAL TDMA SCHEDULE MATRIX")

    header = "Slot | " + " | ".join(nodes)

    print(header)

    print("-" * len(header))

    for slot, row in enumerate(matrix):

        values = " | ".join(map(str, row))

        print(f"{slot:4} | {values}")
