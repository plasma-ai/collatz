---
name: theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence
desc: Exact anchor compression, Gaussian cancellations, denominator exponents, positive evaluations and cyclic roots.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:18:18Z
---

# theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence

[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/_index|..]]

[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence/main.py
```

The driver constructs twelve deep blocks of the actual shallow-burst word,
checks every compressed endpoint and its two-ladder specialization, and checks
the positional clearance formulas. It checks the full denominator-exponent
bound through n=25, then constructs the exact Gaussian pairs at n=1,2,4,8.
Formal cancellation, integral clearing, both positive evaluation signs, the
first error valuation, and the strictly larger next error valuation are
checked over integers and rationals. The three actual constant-bank cycles
retain their roots after compression. The positive leading comparison is the
exact integer inequality 2^46>3^29.

| n | denominator exponent V | exact error valuation e | e-V log2(3) |
|---|---|---|---|
| 1 | 199 | 322 | 6.592462 |
| 2 | 909 | 1473 | 32.269087 |
| 4 | 3895 | 6259 | 85.571060 |
| 8 | 16131 | 25767 | 199.969901 |

The displayed decimals describe exact integer quantities. The infinite-tail
valuation, positive sign at every order and cofinal norm contradiction rest on
the written proof, not on testing only the next error coefficient.

The declared repository environment supplies python-flint; no outside files
or stored output are needed. All guards use the shared Checker and remain
active under python -O. The quick option leaves these modest grids unchanged.
The run takes seconds. These are author checks, not independent verification.
