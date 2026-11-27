---
name: theory/g0_cycles/L2288_deep_minimum_window_shadow
desc: "A primitive far-cell rational cycle has an ordinary minimum-window witness beyond two specified logarithmic depths."
tags: []
sources: []
id: L2288
statement: "The exponent word f, followed by 8624 ones, 5023, and p, with f and p specified in the proof, defines a primitive positive rational 3x+1 odd cycle of length 8679 and exponent sum 13756. Its unique minimum at index zero is strictly between 30.9 and 31. It has the far Bezout choice h=7867,u=12469. The ordinary source 31 follows the same 24 incoming and 30 outgoing exponents, with every corresponding dyadic binade equal and every ordinary state at least 31. The mixed arithmetic class is 31 modulo 1242138237552981939585024. These depths exceed respectively min{m:3^m>2K^2}=18 and ceil(log2 K)=14. The next ordinary exponent is 4 while the word requests 1, so the witness is not an integer cycle."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:42:26Z
---

# theory/g0_cycles/L2288_deep_minimum_window_shadow

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2288_deep_minimum_window_shadow/_proof|_proof]]: A primitive far-cell rational cycle has an ordinary minimum-window witness beyond two specified logarithmic depths.

[[theory/g0_cycles/L2288_deep_minimum_window_shadow/evidence/_index|evidence/]]: A primitive far-cell rational cycle has an ordinary minimum-window witness beyond two specified logarithmic depths.

***

The compact construction and exact replay are in [_proof.md](_proof.md).
The finite result is proved at author-recorded tier 0. It defeats the
specified single-minimum window test even after adding all local binade
and minimality guards. It does not refute all-boundary compatibility,
an adaptive choice of locations, or every possible logarithmic depth.

[[research/g0_cycles/dyadic_hole_lifting/minimum_shadows|The minimum-shadow analysis]]
gives the local rational completion mechanism and identifies the missing
global continuation. [[theory/g0_cycles/L2284_guarded_boundary_gluing/_index|L2284]]
requires enough information at every boundary; its hypothesis is not
asserted for this single occupied gate.

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2288_deep_minimum_window_shadow/evidence/main.py`.
The compact word is an explicit input in the checker. Exact integer
arithmetic reconstructs every rational row and both ordinary contexts;
no floating estimate or cached orbit is needed. Allow seconds and less
than 512 MiB. No independent verification is claimed.

## Roadmap

The finite counterexample is complete. A globally consistent continuation
of one ordinary integer, or a different adaptive exclusion, remains open.
