
import json
import argparse

from .emane_bridge import generate_emane_schedule
from .topology import build_topology
from .conflict_graph import build_conflict_graph
from .coloring import dsatur_coloring
from .scheduler import generate_schedule, print_schedule
from .validator import validate_schedule


def main():

    parser = argparse.ArgumentParser(
        description="TDMA Schedule Planner and Optimizer"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to radio coordinates JSON file"
    )

    args = parser.parse_args()

    # Read JSON input
    with open(args.input, "r") as file:
        nodes = json.load(file)

    # Validate input
    if len(nodes) != 16:
        parser.error("Exactly 16 radio nodes are required")

    for name, coordinates in nodes.items():

        if (
            not isinstance(coordinates, list)
            or len(coordinates) != 2
            or not all(
                isinstance(value, (int, float))
                and not isinstance(value, bool)
                for value in coordinates
            )
        ):
            parser.error(f"Invalid coordinates for {name}")

    # Step 1: Build original topology
    G = build_topology(nodes)

    # Step 2: Build conflict graph
    H = build_conflict_graph(G)

    # Step 3: Assign colours / time slots
    colors = dsatur_coloring(H)

    # Step 4: Generate TDMA matrix
    result = generate_schedule(colors)

    if not result:
        parser.error("Unable to generate schedule")

    schedule_nodes, matrix = result

    # Step 5: Validate schedule
    valid, message = validate_schedule(H, colors)

    # Step 6: Display report
    print("\n" + "=" * 65)
    print("       TDMA TOPOLOGY OPTIMIZATION REPORT")
    print("=" * 65)

    print("\nTotal Nodes Processed:", len(nodes))
    print("Configured Radio Range: 500 meters")
    print("Original Graph Edges:", G.number_of_edges())
    print("Conflict Graph Edges:", H.number_of_edges())

    print(
        "Optimized Frame Length:",
        len(matrix),
        "unique time slots"
    )

    print("\nNODE -> SLOT ASSIGNMENTS:\n")

    for node, slot in colors.items():
        print(f"{node}: Slot {slot}")

    print_schedule(schedule_nodes, matrix)

    print("\n" + message)

    print("=" * 65)

    # Stop if schedule is invalid
    if not valid:
        raise SystemExit(1)

    # Step 7: Generate EMANE schedule
    xml_file, nem_mapping = generate_emane_schedule(
        colors,
        output_file="outputs/tdma_schedule.xml",
        slot_duration=1000,
        bandwidth="1M",
        frequency="2.4G",
        datarate="1M",
        power="0"
    )

    print("\nEMANE INTEGRATION")
    print("Generated XML:", xml_file)
    print("NEM mapping:", nem_mapping)


if __name__ == "__main__":
    main()

