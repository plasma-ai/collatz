# Exact arithmetic helpers

Exact word, residue, carry, necklace, block and pair-spacing arithmetic with explicit failure guards.

`exact.py` implements the finite procedures described by the
[[research/g0_cycles/integer_root_arithmetic/evidence/_index|evidence contract]].
It uses exact integers and rational numbers; its explicit failure guards
remain active with Python optimization enabled. Run the owner's entry point
instead of importing a prior output file as evidence.
