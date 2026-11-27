---
name: theory/g1_tower/L3442_gaussian_pencil_height/evidence
desc: Exact Gaussian polynomial, scalar-pair, original-bank, content-divisor and ordinary-height checks.
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:57:57Z
---

# theory/g1_tower/L3442_gaussian_pencil_height/evidence

[[theory/g1_tower/L3442_gaussian_pencil_height/_index|..]]

[[theory/g1_tower/L3442_gaussian_pencil_height/evidence/compare.py|compare.py]]: ...

[[theory/g1_tower/L3442_gaussian_pencil_height/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3442_gaussian_pencil_height/evidence/main.py
```

The checker reconstructs every input from the formulas. It tests the
Pell and Wronskian identities as exact integer polynomials through
K=13, then uses N=3,4,6,8,9,12 and m in {N+3,2N,3N}. The checks
include the numerator in the scalar identity, exact dyadic and ternary
normalization, full evaluated content, the original reset bank, both
ordinary-height inequalities, and the rational coefficients that
identify the dyadic row spans. It also checks the complete three-basis
minor, the all-pairings integer index divisor, and the actual N=9
counterexample to dropping its residual gcd. The original bank is rebuilt directly
from the reset clocks through the required precision; every omitted
term has larger valuation. The optional `--quick` reduces both grids.

These are author checks, not independent review. No finite content
table or success count is a premise of the all-order identities, and
the checker reads no cached success output.

The separate `compare.py` entry point compares the actual two-row
pencil, adjacent scalar rows, and all three primitive pairings at
N=3,4,6,8,12, m=2N. It uses the retained L3440 character minimizer
under the research evidence owner and replays each HNF combination.
For each full image it constructs a bank-one control with the same
complete index and verifies that its character minimum is 2^E.
The positive finite margins of the actual images therefore do not
warrant an index-only cofinal estimate.
