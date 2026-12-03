# Day 3 – DSATUR Graph Colouring Algorithm

## Objective
Implement a graph-colouring algorithm to allocate TDMA slots while avoiding conflicts.

## Work Completed
- Studied the graph-colouring problem.
- Explored the DSATUR (Degree of Saturation) algorithm.
- Implemented DSATUR-based slot assignment.
- Assigned a colour to each node in the conflict graph.
- Used graph degree as a tie-breaking criterion.
- Assigned the smallest available colour to each selected node.

## Concepts Learned

### Graph Colouring
Graph colouring assigns colours to vertices so that adjacent vertices do not receive the same colour.

In this project:
- Each vertex represents a radio node.
- Each colour represents a TDMA slot.
- Adjacent vertices represent conflicting nodes.

### DSATUR Algorithm
DSATUR selects the next uncoloured vertex based on its saturation degree.

The implementation follows these steps:
1. Select the uncoloured node with the highest saturation degree.
2. If there is a tie, consider graph degree.
3. Assign the smallest available colour.
4. Repeat until all nodes are coloured.

## Implementation

File: `src/coloring.py`

Implemented:
- `dsatur_coloring(G)`

## Learning Outcome
Understood how graph colouring can solve resource-allocation problems and how DSATUR helps assign slots while avoiding conflicts.

## Next Step
Convert the colour assignments into a TDMA schedule matrix and validate the result.
