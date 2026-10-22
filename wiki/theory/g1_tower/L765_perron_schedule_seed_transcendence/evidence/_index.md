---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence
desc: |
  Exact finite controls for L765: cone inequalities, recurrence matrix,
  support and valuation conventions, TENDING clearance formulas, and
  literal, block, and ten-variable seed residues modulo 2^16384,
  with sign, normalization, and matrix mutations.
tags: []
sources: []
created: 2026-10-20T01:15:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|..]]

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/_index|verify/]]: Durable adverse L765 review and passing contract grade, preserving the near-unit/exact-unit boundary and isolation ruling.

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/main.py
```

The default precision is 16384 binary digits; `--quick` uses 2048.
The arithmetic is exact Python integer arithmetic, with the repository's
`tools.Checker` and `tools.evidence_parser` as the shared dependencies.
The full check takes about 15 seconds on a single thread; runtime varies
with the machine and load.
The retained exact inputs are the explicit witness, its double, and
a nonproportional point of the same finite cone. There are no downloaded
inputs or output files. The shared Checker gives explicit, optimization-safe
checks and a nonzero exit on failure.

The driver checks the six finite inequality rows, positivity and recurrence
propagation in a finite window, the polynomial and matrix certificates,
the signed valuation columns, and the finite clearance calculation. It
computes the seed independently by literal letters and the cylinder carry,
by the unshifted block sum, and by iterating the ten-variable monomial point.
The carrier computation retains the extra N_0 digits before dividing by
2^{N_0}; this checks the rational normalization rather than treating it as
a 2-adic unit. A natural representative of the residue is iterated to
confirm all the requested parity digits.

Controls deliberately omit the normalization, reverse the seed sign,
transpose the recurrence matrix, and replace 5a by 4a in the clearance
test. Each must disagree with its unmutated calculation on an actual
checked input. These checks protect conventions and finite identities.
They prove neither source theorems nor the infinite or transcendence
claims, whose arguments are in
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof|the proof]].
