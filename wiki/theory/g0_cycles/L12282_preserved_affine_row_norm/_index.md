---
name: theory/g0_cycles/L12282_preserved_affine_row_norm
desc: "Preserving an actual affine row gives nonzero native norm remainders, a complete coefficient lattice and an exact two-adic ceiling."
tags: []
sources: []
id: L12282
statement: >-
  Let mu be 3 or 5, c a nonzero odd integer, w a positive exponent word of
  length K>=2 and total A with gcd(A,K)=1. Let its closed rational labels,
  prefix sums B_j and cofactor T=sum_j 2^B_j*x_j*X^(K-1-j) be as in L12281,
  and set theta=2^(A/K). Choose j<K-1, put d=K-1-j and E_j=K*B_j+d*A.
  For every integer e with 0<=e<=E_j there is P in Z[X] of degree below K
  with p_(d-1)=mu*p_d, N(T(theta)-P(theta)) nonzero,
  e<=v_2 N(T-P)<=E_j, and v_mu N(T-P)>=v_mu N(T).
  Such P can be constructed in the complete affine lattice defined by
  the row relation, p_i=[X^i]T modulo 2^max(0,ceil((e-i*A)/K)), and
  T(theta)^(-1)*P(theta) in Z_mu[theta]. Every integer P preserving that
  row satisfies the same nonvanishing and upper ceiling E_j, without
  a height assertion. Here N is the degree-K field norm and Z_mu denotes
  the mu-adic integers.
status: proved
tier: 0
depends_on: [L12281]
created: 2026-10-29T13:16:33Z
updated: 2026-10-29T13:16:33Z
---

# theory/g0_cycles/L12282_preserved_affine_row_norm

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12282_preserved_affine_row_norm/_proof|_proof]]: The actual row fixes nonvanishing; distinct valuations give the ceiling and coprime local constraints give the complete affine lattice.

***

Author-recorded, tier 0. [[theory/g0_cycles/L12281_closed_cofactor_scope/_index|L12281
supplies the closed cofactor and its field interpretation at coprime totals]].
The [proof](_proof.md) constructs the full coefficient class, not a bounded
search. It proves no uniformly strict height estimate.

## How to verify

Read the proof and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/_index|The
finite evidence]] retains the successful degree-six certificate, its literal
clearing, native controls and the stress word on which the two tested
height-selection rules fail. Those rules do not exhaust the class.

## Roadmap

The stated lattice and valuation interface has no open obligation at author
standing. [[research/g0_cycles/cyclic_lag_minors/affine_row_norms/_index|The
whole-source sketch]] leaves uniform source-conditioned height and a
noncoprime cover open. Neither a weaker keystone nor a pillar solution is claimed.
