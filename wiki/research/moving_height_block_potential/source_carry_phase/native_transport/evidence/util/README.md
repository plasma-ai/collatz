# research/moving_height_block_potential/source_carry_phase/native_transport/evidence/util

Native word inversion, bounded capacity flow, rational roots and exact original-source replay helpers.

These helpers implement the native population, exchange graph and capacity
checks described by the
[[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|evidence entry point]].
Run that entry point rather than using an old generated capacity file.
All proof obligations use explicit checks that remain active under Python
optimization. Integer bounds and capacity conservation guard the C++
arithmetic; Python integer flow supplies a separate finite cross-check.
