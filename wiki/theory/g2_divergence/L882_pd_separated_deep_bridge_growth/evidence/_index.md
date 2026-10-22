---
name: theory/g2_divergence/L882_pd_separated_deep_bridge_growth/evidence
desc: |
  Exhaustive short-word deposit checks and exact positive-orbit
  controls of run bridges, the full pd predicate and the depth-rise
  bound. No convergent control is a divergent-orbit counterexample.
tags: []
sources: []
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:42:44Z
---

# theory/g2_divergence/L882_pd_separated_deep_bridge_growth/evidence

[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|..]]

[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
Default and `--quick` coverage agree: all binary words through length
twelve, their concatenation cuts, and every pair of maximal odd-run
anchors before the first `1` on positive orbits from seeds 1 through
1000. The driver explicitly checks arrival at `1`; it then uses the
known `1,2` tail to compute the infinite-future pd envelope backwards.
It never treats a truncated horizon as a decision of `pd`.

The seed 447 supplies a named depth-rise control: starts at times 0 and
23 have depths 6 and 8, and time 9 is pd with depth 1. Its bridge is
`01110010111100100`, with `(L,J,m,m',Q)=(17,9,7,3,220947)`.
This is a convergent orbit. The driver checks the parameters from
literal iteration, not from a stored success record.

For the linked research route, the driver also checks depths `D=2..100`
in the L829 completion of `1 0^ceil(3D/2) 1^D 0`. It verifies
every prescribed parity guard, the endpoint inequality controlling
the entire unknown future, the pd separator at time one, and the
sharp deposit `2^ceil(3D/2)-1`. These seeds vary with `D`; no
convergence, H2 or divergence conclusion is inferred for them.

The boundary controls include `Q_00=3`, ruling out an unsupported
coprimality with three, and `Q_10=2`, showing that the first-zero
hypothesis matters for oddness. The all-zero words attain the stated
sharp bound. No files are written, and the explicit checks survive
Python optimization. Cofinal selection is justified by the proof.
