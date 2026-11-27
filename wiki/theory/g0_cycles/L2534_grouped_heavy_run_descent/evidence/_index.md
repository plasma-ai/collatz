---
name: theory/g0_cycles/L2534_grouped_heavy_run_descent/evidence
desc: "Exact grouped-unit identities, peak envelopes, rational two-prime witnesses and ordinary controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:51:11Z
---

# theory/g0_cycles/L2534_grouped_heavy_run_descent/evidence

[[theory/g0_cycles/L2534_grouped_heavy_run_descent/_index|..]]

[[theory/g0_cycles/L2534_grouped_heavy_run_descent/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L2534_grouped_heavy_run_descent/evidence/main.py`
from the repository root. Runtime is a few seconds. The explicit checks
remain active under Python optimization.

The finite algebraic identities support the written induction. A grid
with $3\le r\le30$, $0\le j\le15$ checks full block compositions
and the exact peak envelopes. Retained cyclic words include the two
sources singular at seven and seventeen with off-residue cut points,
a coprime-total source and an odd-gcd source. The input file stores
their exact block words; no search or scratch file is needed.

The numerical boundary law is additionally tested on every phase of
the named ordinary controls, with forcing scaled in its constant term.
These finite checks do not establish coverage outside the theorem's
grammar. The uniform result rests on the written proof.
