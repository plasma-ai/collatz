---
name: theory/g0_cycles/L2729_one_exception_s_conductor/evidence
desc: "Exact anticycle, S-block coefficients, positive lower bound, conductor identities and multiple-exception controls."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:26:26Z
---

# theory/g0_cycles/L2729_one_exception_s_conductor/evidence

[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|..]]

[[theory/g0_cycles/L2729_one_exception_s_conductor/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2729_one_exception_s_conductor/evidence/main.py`.
It takes under a minute and 512 MiB, uses standard-library exact arithmetic
and the shared Checker/parser, and writes nothing.

`assets/anticycle.json` is the explicit integer path used in the proof.
It was obtained by exact finite full-U reachability restricted to odd
physical exponents; discovery bounds are not hypotheses of the theorem.
The checker verifies every edge, constructs the padded blocks, derives
their affine S coefficients and the commutator, and checks every finite
phase inequality at the block fixed point. It reconstructs representative
members from their full cyclic numerators and checks the displayed
multiple-exception and native controls. The infinite statement follows
from the algebra, primitivity count, monotonicity and conductor inequality
in the proof, not from sampling J.
