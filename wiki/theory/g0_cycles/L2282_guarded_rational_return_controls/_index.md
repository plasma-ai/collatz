---
name: theory/g0_cycles/L2282_guarded_rational_return_controls
desc: "Two explicit rational return cycles satisfy exact valuations, all first-return guards, rank rotation and large real gaps, while defeating fixed-prime and density shortcuts."
tags: []
sources: []
id: L2282
statement: "For P=(1,2), Q=(1,1,3), R=(1,3,1), there exist two primitive positive rational first-return cycles at H=14, each with 105 hole visits, 43 Q/R visits, expanded totals K=253 and E=401, rank rotation by 43, all sorted hole gaps greater than 60, and 4 min(h)-3 max(h)>240. Both have nonintegral odd denominators and satisfy the exact valuations and first-return inequalities defined in the proof. Their full-conductor gcds are respectively 53 and 1. The first has one Q and 42 R labels; the second has eight Q and 35 R labels and satisfies (43^43)^143>3^2530(8^8 35^35)^143."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T16:17:53Z
---

# theory/g0_cycles/L2282_guarded_rational_return_controls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2282_guarded_rational_return_controls/_proof|_proof]]: Compact 105-return recipes and exact checks for the two guarded rational controls.

[[theory/g0_cycles/L2282_guarded_rational_return_controls/evidence/_index|evidence/]]: Exact reconstruction of two compact rational return recipes, their guards, rank rotations and full conductors.

***

The [_proof.md](_proof.md) gives compact recipes for both witnesses. Their
arithmetic is checked by `evidence/main.py`, including every intermediate
state. They are nonintegral rational controls, not positive integer
Collatz countercycles. The statement and construction are author-recorded,
with no independent verification claimed.

The first witness shows why a binary adjacent-swap comparison cannot
ignore the location of a Q/R decoration. The second shows that the real
return geometry, even with rank rotation and gaps exceeding integer
spacing, does not force the density bound sufficient for the explicit
logarithmic-measure entropy argument. Neither witness refutes an
integer-only supplier or an entropy bound using the actual arrangement
of labels.

The [[research/g0_cycles/dyadic_hole_lifting/_index|literal hole-lifting sketch]]
explains the whole-target obligation. The
[[research/g0_cycles/dyadic_hole_lifting/context_complexity|context consumer]]
identifies the integrality that these controls lack.

## How to verify

From the repository root, run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2282_guarded_rational_return_controls/evidence/main.py`.
It uses exact integer and rational arithmetic, takes under a second, and
reads no external data. A successful run checks the finite constructions;
it does not prove an exclusion for arbitrary return cycles.

## Roadmap

The stated witnesses are complete. An ordinary integer cycle would need
full conductor divisibility; these witnesses do not supply it.
