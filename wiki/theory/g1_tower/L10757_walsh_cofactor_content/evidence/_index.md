---
name: theory/g1_tower/L10757_walsh_cofactor_content/evidence
desc: Exact field, Smith-divisor and complete primitive-cofactor checks including a one-symbol perturbation.
tags: []
sources: []
created: 2026-10-28T21:55:00Z
updated: 2026-10-28T22:24:20Z
---

# theory/g1_tower/L10757_walsh_cofactor_content/evidence

[[theory/g1_tower/L10757_walsh_cofactor_content/_index|..]]

[[theory/g1_tower/L10757_walsh_cofactor_content/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L10757_walsh_cofactor_content/evidence/main.py`
from the repository root. Runtime is normally several seconds. The driver
uses python-flint and exact integer/rational arithmetic. Explicit Checker
tests remain active under Python -O.

The driver constructs finite fields at r=3,4,5,6,8,10 and verifies each
chosen generator. Through r=6 it checks the inverse identity, complete
Smith form and the one-flip two-primary claim. The zero, first, central
and last flip indices distinguish the full
nonzero-index statement from the zero-index range; the trace projection
identity is checked too. Through r=10 it constructs
canonical pivot-cofactor vectors at balanced Padé orders, checks every
contact equation and full coefficient gcd, and verifies the stated
cofactor bounds by exact squared integer comparisons. Every binomial
partial-sum bound is checked at those r. No cached result is an input.

The infinite statements are proved in prose. Finite growth of the
displayed perturbed vectors is not an asymptotic lower bound on every
primitive approximant, and no positive integer source is inferred.
