# Day 4 – TDMA Schedule Generation and Validation

## Objective
Convert graph-colouring results into a structured TDMA schedule and verify that the schedule is conflict-free.

## Work Completed
- Implemented TDMA schedule generation.
- Converted node colour assignments into a slot-by-node matrix.
- Represented transmission allocation using binary values.
- Implemented schedule validation.
- Integrated the individual modules through the main execution script.
- Executed the complete scheduling workflow.

## Concepts Learned

### TDMA Schedule Matrix
The schedule is represented as a matrix:
- Rows represent TDMA slots.
- Columns represent radio nodes.
- 1 indicates that a node is assigned to the corresponding slot.
- 0 indicates that the node is not assigned to that slot.

### Schedule Validation
The validator checks whether conflicting nodes have been assigned the same slot.

A valid schedule must ensure that no connected pair in the conflict graph shares a colour.

## Implementation

Files:
- `src/scheduler.py`
- `src/validator.py`
- `src/main.py`

Implemented:
- `generate_schedule(colors)`
- `print_schedule(nodes, matrix)`
- `validate_schedule(H, colors)`

## Execution Results

- Total radio nodes: 16
- Original topology edges: 42
- Conflict graph edges: 90
- Generated frame length: 9 slots
- Validation result: Schedule verified conflict-free.

## Learning Outcome
Understood how to integrate graph-colouring results into a TDMA matrix and validate scheduling constraints.

## Next Step
Generate EMANE-compatible schedule configuration and node mapping files.
