
import json
import xml.etree.ElementTree as ET
from pathlib import Path


def create_nem_mapping(node_names):
    """Map Node_01 to NEM ID 1, Node_02 to NEM ID 2, etc."""

    sorted_nodes = sorted(
        node_names,
        key=lambda name: int(name.split("_")[1])
    )

    return {
        node: index + 1
        for index, node in enumerate(sorted_nodes)
    }


def generate_emane_schedule(
    colors,
    output_file="outputs/tdma_schedule.xml",
    slot_duration=1000,
    bandwidth="1M",
    frequency="2.4G",
    datarate="1M",
    power="0"
):
    """Convert DSATUR colour assignments into EMANE TDMA XML."""

    if not colors:
        raise ValueError("Colour assignments cannot be empty.")

    for node, color in colors.items():
        if (
            not isinstance(color, int)
            or isinstance(color, bool)
            or color < 0
        ):
            raise ValueError(f"Invalid colour {color} for {node}")

    nem_mapping = create_nem_mapping(colors.keys())

    # Group nodes that share the same colour.
    slot_groups = {}

    for node, color in colors.items():
        slot_groups.setdefault(color, []).append(node)

    total_slots = max(slot_groups) + 1

    # Create XML root.
    root = ET.Element("emane-tdma-schedule")

    # Define TDMA structure.
    ET.SubElement(
        root,
        "structure",
        {
            "frames": "1",
            "slots": str(total_slots),
            "slotoverhead": "0",
            "slotduration": str(slot_duration),
            "bandwidth": bandwidth
        }
    )

    # Define radio parameters.
    multiframe = ET.SubElement(
        root,
        "multiframe",
        {
            "frequency": frequency,
            "power": power,
            "class": "0",
            "datarate": datarate
        }
    )

    frame = ET.SubElement(
        multiframe,
        "frame",
        {"index": "0"}
    )

    # Generate one XML slot for each colour.
    for slot_number in sorted(slot_groups):

        nem_ids = sorted(
            nem_mapping[node]
            for node in slot_groups[slot_number]
        )

        slot = ET.SubElement(
            frame,
            "slot",
            {
                "index": str(slot_number),
                "nodes": ",".join(map(str, nem_ids))
            }
        )

        ET.SubElement(slot, "tx")

    # Create output directory.
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write formatted XML.
    ET.indent(root, space="    ")

    tree = ET.ElementTree(root)
    tree.write(
        output_path,
        encoding="UTF-8",
        xml_declaration=True
    )

    # Save NEM mapping.
    mapping_path = output_path.parent / "nem_mapping.json"

    with open(mapping_path, "w") as file:
        json.dump(nem_mapping, file, indent=4)

    print("\nEMANE schedule generated.")
    print("XML file:", output_path)
    print("NEM mapping:", mapping_path)
    print("Total slots:", total_slots)

    return str(output_path), nem_mapping
