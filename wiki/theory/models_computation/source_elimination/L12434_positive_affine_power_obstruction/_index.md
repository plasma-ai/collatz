---
name: theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction
title: "A positive source with no affine-zero power-exit merger"
desc: "The ordinary source 719 reaches 1 but has no coefficient-zero merger with any power exit, at any clocks; a cycle cocycle reduces the exclusion to 26 exact trajectories."
tags: []
sources: []
id: L12434
statement: >-
  For the shortcut Collatz map let U_i and V_l be the actual parity
  prefixes of 719=3^6-10 and 3^F-1 respectively, where F>=1.
  Write T^i(719)=(3^(6+a_i)+K_i)/2^i and
  T^l(3^F-1)=(3^(F+b_l)+J_l)/2^l, with a_i and b_l the odd counts.
  There are no F>=1 and i,l>=0 for which both
  2^l*3^(6+a_i)=2^i*3^(F+b_l) and 2^l*K_i=2^i*J_l.
  Nevertheless the canonical ranks R=320 and Q=2 satisfy Q<R and
  T^37(R-1)=T^2(Q-1)=1, with T^2(R-1)=719.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:44:27Z
---

# A positive source with no affine-zero power-exit merger

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_proof|_proof]]: Equal homogeneous coefficients force a terminal cycle charge; an elementary size inequality bounds its possible power exponents.

[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/evidence/_index|evidence/]]: Exact literal replay of the source and the complete 26-exponent charge table, the nonzero ordinary merger, and the four control cycles.

***

The [proof](_proof.md) excludes every positive exponent and both arbitrary
finite clocks. It does not exclude ordinary common-future mergers. The
explicit ranks 320 and 2 supply one such merger with nonzero leading
defect, exactly canceled by the affine constants.

This refutes the assertion that positivity and ordinary integrality alone
make every source 3^A-10 enter the affine-zero power-suffix language.
The counterexample has A=6, hence even the restriction A=2 modulo 4 does
not repair that assertion. It is not a member of the special arithmetic
progression of exponents in
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|the guarded packet payer]],
and does not refute that progression's open ordinary merger supplier.

The consequence for the full argument is recorded in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence|the source-conditioned suffix sketch]].
The result has author standing, tier 0, with no independent review.

## Roadmap

The displayed exclusion and the concrete merger are complete. No general
donor classification or Collatz conclusion is claimed.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/evidence/main.py
```

The retained witness contains the full source word and all 26 donor words.
The checker replays their parities and endpoints, regenerates their odd
counts, verifies the finite cocycle table and checks the ordinary merger.
The proof supplies the reduction from all exponents and all clocks to that
finite table; no general convergence hypothesis enters it.
