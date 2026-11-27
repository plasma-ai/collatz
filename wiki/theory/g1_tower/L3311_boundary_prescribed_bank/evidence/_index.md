---
name: theory/g1_tower/L3311_boundary_prescribed_bank/evidence
desc: Exact tests of both values, finite literal prefixes, correction bits, positive coefficients and the seed-seven bank.
created: 2026-10-27T22:10:23Z
updated: 2026-10-27T22:17:51Z
---

# theory/g1_tower/L3311_boundary_prescribed_bank/evidence

[[theory/g1_tower/L3311_boundary_prescribed_bank/_index|..]]

[[theory/g1_tower/L3311_boundary_prescribed_bank/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L3311_boundary_prescribed_bank/evidence/main.py
~~~

The domain is the Thue, square and slow Thue supports, prefix lengths
0,1,4,8,16, and parameter pairs (a,d)=(3,1),(3,3),(5,1). Each case
checks 24 final coefficients and the look-ahead needed for its boundary
correction. An additional prescribed M=1 case retains Y=8 at d=3.

The checks verify the odd negative-tail induction, the positive margins,
the vanishing polynomials at 2/a, every correction bit, exact residual
orders at both rational points, and the nonliteral cumulative carry.
All inputs are reconstructed from the formulas. Arithmetic is exact,
failures remain active with Python optimization, and the shared Checker
reports the result. There is no cached witness or reduced-range mode.
The infinite construction, convergence and nonrationality use the proof;
these finite tests confer no independent standing.
