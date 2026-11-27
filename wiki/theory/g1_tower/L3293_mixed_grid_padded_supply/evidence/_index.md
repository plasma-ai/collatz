---
name: theory/g1_tower/L3293_mixed_grid_padded_supply/evidence
desc: |
  Modular Smith elimination on rebuilt integer matrices checks all local
  invariants, with a concrete short repeated-factor countermodel.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# theory/g1_tower/L3293_mixed_grid_padded_supply/evidence

[[theory/g1_tower/L3293_mixed_grid_padded_supply/_index|..]]

[[theory/g1_tower/L3293_mixed_grid_padded_supply/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3293_mixed_grid_padded_supply/evidence/main.py
```

The driver imports the exact recurrence constructor from L3291's retained
evidence by relative path. It rebuilds seven actual coefficient matrices:
(h,n)=(3,6),(4,8),(5,10),(5,15),(5,20),(6,12), all at d=1,
eta=1,c=3, and (3,6) at d=2,eta=-1,c=5. Direct modular Smith
elimination uses precision V+1, resolves every pivot, and compares every
invariant with the formula. It never uses the dyadic Taylor matrix to
compute those invariants. The h=5 index orders are respectively 13325,
59050 and 173475; their largest invariant orders are 3075,9475,21350.

The explicit n=10 model at M=1 checks a squarefree basis, every uniform
jet inequality, and an independent short pair with gcd (X-1)^9 up to
a nonzero scalar. The quick mode keeps three varied Smith computations
and the whole countermodel. Exact Python integers and python-flint are
the only arithmetic dependencies. Runtime is expected to be seconds to
a few minutes. The default runs all seven matrices; nothing is read
from cached output. Finite agreement is evidence for the formulas, not
their all-order proof or an independent review.
