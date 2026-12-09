---
name: theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound/_proof
desc: "Proof of L8994."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound/_proof

***

A residue modulo 2^H determines the first H parity letters. Given
the first u source bits, changing bit u changes the value at time u by
the odd integer 3^o_u, so exactly one choice of that bit gives each next
parity. Induction gives a bijection between residues and binary words;
a fixed cylinder fixes exactly the corresponding word prefix. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Under the uniform law the free letters are independent fair bits. Thus
lambda is a positive martingale: its next ratio is 1/2 or 3/2, each
with probability one half. Stop at the first value at least R or at H.
The bounded stopping identity follows directly by summing the conditional
mean-zero increments multiplied by the indicator that stopping has not
occurred. Its expectation is one. Nonnegativity then gives
R*Pr(max lambda>=R)<=1. Apply the same argument to the relative
coefficient after a fixed cylinder and multiply by its cardinality.

No passage from this residue average to one fixed positive integer is
used. For native five the fair mean multiplier is 3/2 instead of one;
already at H=3, five residues have maximum at least two, exceeding 8/2.
The native-three result is compatible with negative expanding cycles,
which form individual atoms rather than positive-density residue sets.
