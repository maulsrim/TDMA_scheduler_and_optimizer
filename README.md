# TDMA Schedule Planner and Optimizer

A Python-based TDMA (Time Division Multiple Access) scheduling tool that uses graph modelling and the DSATUR graph-colouring algorithm to generate conflict-free transmission schedules. The project also includes an EMANE integration bridge that generates TDMA schedule XML and NEM mapping files.

## 1. Project Objective

The objective is to allocate transmission slots to radio nodes while avoiding interference between nodes that may conflict with one another.

The project models the network as graphs, applies graph colouring to assign slots, validates the schedule, and generates output files for EMANE integration.

## 2. Technologies Used

- Python
- NetworkX
- Graph Theory
- DSATUR Graph Colouring
- JSON
- XML
- EMANE 1.5.3

## 3. Project Workflow

1. Read radio node coordinates from the JSON input file.
2. Calculate distances between nodes.
3. Build the network topology using the configured radio range.
4. Construct a conflict graph using the two-hop interference assumption.
5. Apply DSATUR graph colouring to assign TDMA slots.
6. Generate the slot-by-node schedule matrix.
7. Validate that conflicting nodes are not assigned the same slot.
8. Generate EMANE TDMA schedule XML and NEM mapping files.

## 4. Algorithm

The project uses the DSATUR (Degree of Saturation) graph-colouring heuristic.

The algorithm:
- Selects the uncoloured node with the highest saturation degree.
- Uses graph degree as a tie-breaker.
- Assigns the smallest available colour.
- Repeats until all nodes are assigned.

Each colour represents a TDMA slot.

## 5. Project Results

| Metric | Result |
|---|---:|
| Radio nodes | 16 |
| Configured radio range | 500 m |
| Original topology edges | 42 |
| Conflict graph edges | 90 |
| Optimized frame length | 9 slots |
| Slot duration in generated XML | 1 ms |

The schedule validator reported: **Schedule verified conflict-free.**

The DSATUR algorithm is a heuristic; the generated 9-slot schedule is not a proof of globally minimum frame length.

## 6. Project Structure

```text
TDMA_scheduler_and_optimizer/
├── inputs/
│   └── nodes.json
├── outputs/
│   ├── tdma_schedule.xml
│   └── nem_mapping.json
├── src/
│   ├── main.py
│   ├── distance.py
│   ├── topology.py
│   ├── conflict_graph.py
│   ├── coloring.py
│   ├── scheduler.py
│   ├── validator.py
│   └── emane_bridge.py
├── tests/
├── requirements.txt
└── README.md
```

## 7. Setup and Execution

Clone the repository:

```bash
git clone https://github.com/maulsrim/TDMA_scheduler_and_optimizer.git
cd TDMA_scheduler_and_optimizer
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project from the repository root:

```bash
python3 -m src.main --input inputs/nodes.json
```

## 8. Generated Outputs

- `tdma_schedule.xml` – generated EMANE TDMA schedule configuration.
- `nem_mapping.json` – mapping between radio node names and EMANE NEM IDs.

## 9. EMANE Integration Status

EMANE 1.5.3 was installed, and the project generated the TDMA schedule XML and NEM mapping files. The generated XML was checked for syntactic validity.

Full runtime integration, including EMANE platform configuration and verification of schedule acceptance by running NEMs, remains pending.

## 10. Future Enhancements

- Complete EMANE runtime configuration and validation.
- Test the scheduler with larger network topologies.
- Compare DSATUR with other graph-colouring algorithms.
- Evaluate scheduling performance under different interference assumptions.
- Add visualisation of network topology and TDMA slot allocation.

## 11. Author

Developed as part of the Vaan Megam Networks project assignment.
