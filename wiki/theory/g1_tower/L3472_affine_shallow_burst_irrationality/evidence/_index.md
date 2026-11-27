---
name: theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence
desc: Exact finite source, cancellation, valuation and denominator checks for four shallow-burst parameter triples.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:49:45Z
---

# theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence

[[theory/g1_tower/L3472_affine_shallow_burst_irrationality/_index|..]]

[[theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence/main.py|main.py]]: ...

***

`main.py` regenerates every input by integer or rational arithmetic.
It checks $(B,C,D)=(7,0,3),(7,0,1),(8,2,5),(20,5,2)$, the complete
source conversion through degree 1600, Gaussian orders 1 through 3,
and order 4 for $(7,0,3)$. The grid varies the initial depth and
shallow intercept so that the source clocks and denominator factors
are checked away from their simplest specialization.

Each coefficient of the finite contact interval is zero. Each tested
following coefficient has the predicted unique least dyadic component.
Every polynomial coefficient clears under the stated odd denominator.
The first primitive certificate has precision 404 and maximum
coefficient bit length 363. Constant-bank cycle filters remain
captured in the three map controls.

From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence/main.py`.
The check takes a few seconds and is unchanged under `python -O`.
There are no external inputs or numerical tolerances. The infinite-tail
and all-parameter arguments are in the proof, not consequences of this
finite grid. No independent review is retained.
