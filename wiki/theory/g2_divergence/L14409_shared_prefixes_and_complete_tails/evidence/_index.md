---
name: theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence
desc: |
  Invert both heads at 76 initial offsets each. Check the only
  crossing, the two block maps and the branching constants.
tags: []
sources: []
created: 2026-12-23T03:03:38Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence

[[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/_index|..]]

[[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/main.py --quick
~~~

Both modes run the full check in a few seconds or less. It
uses the repository tools, Python integers and exact fractions
with no external data.

For [[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/_proof|§1 of the proof]],
compute the two word numerators. Start at every offset in
(1) for $0\le d\le4$ and invert one step at a time. Before
the eighth odd inversion the code tests the integer numerator
for the odd branch modulo three. It checks the signs of the
constant terms and the zero offset at unit slope. It stops
on a coefficient below one, at the eighth odd inversion or
when the lower bounds (2) apply. The only first crossing
must be the two odd inversions at $d=z_0=0$ on B, with
constant term $489/1024$. The program also checks (2) at
the least initial numerator for $d\ge5$.

For §§3 to 5 it checks the two power inequalities, coincidence
of the ideal head offsets, the position of the initial point,
the affine maps at zero and one, the four endpoint inequalities
in (10) and the approach to the final interval. The proof
supplies the reduction to finite trees, error estimates and
counts over all exponents. This check does not test an escape
or the merger tables of L14403.
