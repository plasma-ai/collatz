---
name: theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence
desc: Exact coefficient kernels, unimodular transformations, original-bank errors and root controls for parameter-polynomial suppliers.
tags: []
sources: []
created: 2026-10-26T23:45:00Z
updated: 2026-10-27T00:03:55Z
---

# theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence

[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|..]]

[[theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3444_parameter_polynomial_suppliers/evidence/main.py
```

The driver reconstructs the full integral coefficient kernel for
D=12,24,48,96, both at released order floor(9D/5)+1 and at diagonal order
2D+1. It verifies unimodular HNF and coefficient-LLL transformations,
formal cancellation, evaluated contents, original-reset-bank errors and
the ranks of the returned short evaluations. LLL is used to find vectors;
the mathematical evidence consists of the subsequent exact checks, not
a numerical claim about lattice minima. The retained L3442 original-bank
expansion and the L3440 exact Gauss routine are imported by repository path.

The same released-order test is run on the bounded-digit analytic control.
Root-line equalities are checked over the integers, not inferred from
finite modular zeroes. Separate checks cover rational-root factor
contraction, the explicit pigeonhole count through D=1024, the sparse
series identity, exact carry telescoping, original-bank parameter clocks,
the shallow-burst coefficient cost and all three actual cyclic controls.

All inputs are formulas in the retained scripts; no cached output or private
path is read. The standard quick option leaves these modest grids intact.
The run takes seconds on ordinary hardware. Failed checks still fail under
`python -O`. These finite author checks do not prove cofinal nonvanishing
or independent review standing.
