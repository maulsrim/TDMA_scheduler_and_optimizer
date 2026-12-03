# Day 1 – Project Understanding and Distance Calculation

## Objective
Understand the TDMA scheduling problem and identify how radio nodes can be represented in a network.

## Work Completed
- Studied the project objective: allocating transmission time slots to radio nodes while avoiding interference.
- Understood the role of TDMA (Time Division Multiple Access).
- Explored how radio nodes can be represented using their geographical coordinates.
- Worked with the `nodes.json` input file.
- Implemented distance calculation between two nodes using the Euclidean distance formula.

## Concepts Learned

### TDMA
TDMA divides communication time into separate slots. Different nodes are assigned slots to organize their transmissions.

### Euclidean Distance
For two nodes with coordinates (x1, y1) and (x2, y2):

Distance = sqrt((x2 - x1)^2 + (y2 - y1)^2)

This calculation helps determine whether two nodes are within the configured radio range.

## Implementation
File: `src/distance.py`

Implemented:
- `calculate_distance(node1, node2)`

## Learning Outcome
Understood the basic TDMA scheduling problem, coordinate-based node representation, and distance calculation.

## Next Step
Use distance calculations to construct the network topology.
