# Day 2 – Network Topology and Conflict Graph

## Objective
Represent the radio network using graph structures and identify potential communication conflicts.

## Work Completed
- Implemented network topology construction.
- Used the configured radio range of 500 metres.
- Represented radio nodes as graph vertices.
- Represented connectivity between nodes as graph edges.
- Implemented conflict graph construction.
- Applied a two-hop interference assumption to identify conflicting nodes.

## Concepts Learned

### Graph Theory
A graph consists of:
- Vertices: Represent radio nodes.
- Edges: Represent relationships between nodes.

### Network Topology
The topology graph represents connectivity between radio nodes based on their calculated distances.

### Conflict Graph
The conflict graph represents which nodes should not transmit in the same TDMA slot.

The two-hop interference assumption was used while constructing the conflict graph.

## Implementation

Files:
- `src/topology.py`
- `src/conflict_graph.py`

Implemented:
- `build_topology(nodes)`
- `build_conflict_graph(G)`

## Learning Outcome
Understood how graph theory can model wireless network connectivity and interference relationships.

## Next Step
Apply graph colouring to allocate transmission slots.
