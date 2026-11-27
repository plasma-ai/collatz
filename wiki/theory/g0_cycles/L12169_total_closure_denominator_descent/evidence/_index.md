---
name: theory/g0_cycles/L12169_total_closure_denominator_descent/evidence
desc: "Exact affine-family checks, prime orders and positive rational target windows calibrating the total-closure denominator theorem."
tags: []
sources: []
created: 2026-10-29T12:15:27Z
updated: 2026-10-29T12:15:27Z
---

# theory/g0_cycles/L12169_total_closure_denominator_descent/evidence

[[theory/g0_cycles/L12169_total_closure_denominator_descent/_index|..]]

[[theory/g0_cycles/L12169_total_closure_denominator_descent/evidence/main.py|main.py]]: ...

***

Run the deterministic [main.py](main.py) from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12169_total_closure_denominator_descent/evidence/main.py

The driver retains its exact words and rational coefficient inputs in code.
It uses integer and rational arithmetic, the shared evidence harness, and
trial division for the eight listed primes. It checks 400 word identities
for r from 1 through 40, two prefix/suffix pairs and five coefficients.
For the physical coefficient and two repaired coefficients it checks 240
positive ordinary source windows and every corresponding rational target
valuation. It also checks the naive rescaling failures and the surviving
successor poles. The output is reproducible JSON on stdout; no file is read
from private storage or written outside the checker.

Runtime is a few seconds. Failure remains nonzero under Python optimization.
The proof supplies the universal denominator argument; these finite checks
do not prove partial-graph closure, an ordinary target cycle or the complete
half-target implication. They confer no independent verification tier.
