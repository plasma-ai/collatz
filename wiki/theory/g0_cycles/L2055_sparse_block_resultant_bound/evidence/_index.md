---
name: theory/g0_cycles/L2055_sparse_block_resultant_bound/evidence
desc: "Executable exact author evidence for L2055."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:24:46Z
---

# theory/g0_cycles/L2055_sparse_block_resultant_bound/evidence

[[theory/g0_cycles/L2055_sparse_block_resultant_bound/_index|..]]

[[theory/g0_cycles/L2055_sparse_block_resultant_bound/evidence/main.py|main.py]]: ...

***

The four fixed binary words in the proof are checked using exact integer
resultants from SymPy, including the predicted 2-adic valuation, divisor
relation, integer form of the norm bound and strict source inequality.
SymPy is an existing project dependency; no solver or network is used.

An auxiliary first test covers twelve unequal-block geometric-boundary words:
H=21, k in {7,9,15}, initial lengths 64 or 128, and surplus in either the
first or last letter of block zero. Rounding uses the rational log bounds
from L2053. The six (t,a) cells are (1402,2223),(4043,6409),(3286,5209),
(10084,15983),(48219,76426),(157588,249772), each with both placements.
Exact affine composition verifies closure, the normalized recurrence and
denominator equality. On 118 eligible all-one prefixes it checks
3^n(Y+1)=2^n(2^(A-H-n)X_next+1); every sample has some zeta<1 and
some (Y+1)/2^n<1. These are first tests of an extension, not a general
theorem. Runtime is seconds to a minute. Required shared arithmetic helpers
are retained with L2051 and L2053.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2055_sparse_block_resultant_bound/evidence/main.py
```

The entry point uses the shared `tools.Checker`; every required arithmetic
guard remains active under `python -O`. It has no reduced mode. Exact integers
and `fractions.Fraction` decide all comparisons. Decimal output is explanatory.
The checks are author evidence, not independent verification of the proof.
