---
name: theory/models_computation/L11195_quadratic_congruence_lattice_price/_proof
title: "Proof: An index bound for quadratic-congruence lattices"
desc: "Polarization gives an index lower bound and a precise limit on the common-denominator volume certificate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: An index bound for quadratic-congruence lattices

***

Let C be an integral basis matrix for L, with basis vectors as columns.
For any u,v in L, polarization gives

```text
2u^T T v=Q(u+v)-Q(u)-Q(v) in 2^K Z_2.
```

Thus every entry of C^T T C is divisible by 2^(K-1). Taking the
determinant yields
2v2(det C)+e>=N(K-1). Since |det C|=[Z^N:L] and
log_2|det C|>=v2(det C), the first inequality follows. Substituting
it into the defined score proves the second.

For clarity about its use, the Euclidean unit-ball volume V_N gives
the Minkowski sufficient squared radius in the G norm as

```text
R^2 > (2^N/V_N)^(2/N) * ([Z^N:L]^2 det G)^(1/N).
```

The dimension factor is at least one because the unit ball lies
inside the cube [-1,1]^N. Discarding its logarithm is optimistic.
The common odd denominator contributes Dlog_2(3). Binary clearing
contributes equally to valuation and logarithmic height. Any
individual odd-content refund is an additional term, which the
statement expressly does not bound. Failure of this sufficient
volume estimate says nothing about anomalously short vectors.
