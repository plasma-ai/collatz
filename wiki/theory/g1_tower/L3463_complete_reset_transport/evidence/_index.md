---
name: theory/g1_tower/L3463_complete_reset_transport/evidence
desc: Exact complete-reset transports, all retained same-orbit subintervals, cyclic distinctness control, and auxiliary sign and shadow checks.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3463_complete_reset_transport/evidence

[[theory/g1_tower/L3463_complete_reset_transport/_index|..]]

[[theory/g1_tower/L3463_complete_reset_transport/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3463_complete_reset_transport/evidence/main.py`.
Allow a few minutes. The full default run uses exact integer and rational
arithmetic and leaves no required output files. Its checks remain active
under `python -O`; failure returns nonzero.

The retained input is `burst_realization` in
`wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json`.
The program checks all 386 states and 77 even states in that prefix,
and all 3003 pairs of complete reset boundaries. It verifies the
carry-product identity and polynomial transport bound, with repeated
even state 2 as a countercontrol to omitting distinctness. Six source
directions are transported in each direction with complete bank maps,
contact windows and coefficient costs.

Auxiliary checks reproduce the pure-A quotient enclosures, zero
nonnegative-Q cone, infinite formal burst shadow upper bound, and
bounded two-shadow alignment tests described in the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/transport_residue_failures|failure analysis]].
The two fixed burst rows come from
`wiki/theory/g1_tower/L3455_real_tail_lift_bound/evidence/assets/burst_80_153.json`.
The binary and other-map shadow tests have their own explicitly
constructed finite banks; they are not joined into the retained burst
orbit or asserted to be infinite H1 orbits.

The helpers reuse the exact kernel and least-lift implementation in
L3453 and L3461. These are author checks, not independent verification
or evidence for the open cofinal estimate.
