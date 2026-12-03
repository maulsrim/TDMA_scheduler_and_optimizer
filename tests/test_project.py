
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_complete_tdma_pipeline():
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "src.main",
            "--input",
            "inputs/nodes.json"
        ],
        cwd=ROOT,
        capture_output=True,
        text=True
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "Schedule verified conflict-free" in result.stdout

    xml_file = ROOT / "outputs" / "tdma_schedule.xml"
    mapping_file = ROOT / "outputs" / "nem_mapping.json"

    assert xml_file.exists()
    assert mapping_file.exists()

    root = ET.parse(xml_file).getroot()

    assert root.tag == "emane-tdma-schedule"

    structure = root.find("structure")
    assert structure is not None
    assert structure.attrib["slots"] == "9"
    assert structure.attrib["slotduration"] == "1000"

    mapping = json.loads(mapping_file.read_text())
    assert len(mapping) == 16
    assert mapping["Node_01"] == 1
    assert mapping["Node_16"] == 16
