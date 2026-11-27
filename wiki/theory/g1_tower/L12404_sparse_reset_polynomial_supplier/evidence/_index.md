---
name: theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence
desc: Exact mixed-minor Taylor orders, translated annihilator boundary checks and primitive sparse-reset polynomial prices.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T06:24:34Z
---

# theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence

[[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/_index|..]]

[[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence/main.py|main.py]]: ...

***

The driver reconstructs every polynomial and residue using exact integer
and rational arithmetic. It imports the retained polynomial construction
and modular series implementation from the polynomial-clocks evidence;
it reads no private files or cached outputs. Python-flint and the shared
Checker are the repository dependencies. Expected runtime is about two
minutes, within four GiB.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence/main.py
```

The complete domain is seven windows
(M,h)=(8,4),(16,8),(32,16),(8,6),(12,9),(16,12),(20,15), with
support M,3M,9M,..., plus (8,6),(12,9) with every earlier positive
index also in the support. Every divided derivative is compared with
the exact mixed-minor formula. The complete translated coefficient gcd,
the binary nonzero value, the ternary annihilator bound and the
degree-paid primitive lower bound are checked. Three binary equality
controls check that a Taylor tie cannot be treated as a unique minimum.
The row bounds are separately checked at and just above n=3L+M for
M=1,...,6 and L=0,...,4, with the complete dense past translation.

All binary valuations are certified below the declared residue precision.
An unused determinant evaluation checks interpolation. The small
coefficient tables and integer-bound calculations are recomputed; no
large witness is necessary for these finite statements. Disposable
results go only into ignored `output/`.

These author checks can refute an incorrect formula or finite price.
The general irrationality theorem is the mathematical proof on the
owning claim, not an inference from this finite domain. No independent
verification or whole-L527 conclusion is asserted.
