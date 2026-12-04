---
name: theory/g0_cycles/L7930_detached_prefix_translation
desc: "An exact affine square root remains attached to its primitive source; retaining an exponent prefix gives a precise detached correction equation."
tags: []
sources: []
id: L7930
statement: |
  Let a primitive positive ordinary 3x+d source have 2t odd steps,
  total exponent 2a, positive odd d and D=2^a-3^t>0. Put M=2^a+3^t,
  and rho(v)=sum_j 3^(len(v)-1-j)*2^(v_0+...+v_(j-1)). The matrix
  (3^t,D*x_0; 0,2^a) squares to the full source return matrix and
  cannot be the matrix of a positive literal native t-word of total a.
  Fix any source phase and k=t-r, 1<=r<=t. Set E=sum_(j<k)e_j,
  A=a-E>=r and n=2^A*x_0-3^r*x_k. For every positive r-word u of
  total A, v=(e_0,...,e_(k-1),u) defines a positive ordinary native
  periodic target if and only if d*rho(u)-n=2D*m for an integer m.
  Then y_0=x_0+2^(E+1)*m, and every retained prefix value differs by
  3^j*2^(E+1-sum_(i<j)e_i)*m. For r=1, acceptance is exactly D|U_0
  where h=sum_(j<t)e_j-a, P_0=2^max(-h,0)*x_0,
  Q_0=2^max(h,0)*x_t, U_0=P_0-Q_0 and S_0=P_0+Q_0.
  It therefore requires S_0>M.
  All these are acceptance criteria, not source-conditioned existence.
status: proved
tier: 0
depends_on: [L7900]
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7930_detached_prefix_translation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7930_detached_prefix_translation/_proof|_proof]]: An exact affine square root remains attached to its primitive source; retaining an exponent prefix gives a precise detached correction equation.

***

The [proof](_proof.md) separates an available integer matrix root from the
literal factorization that would return an original source value. Translation
changes the fixed point and gives an exact detaching operation.

**Dependency roles.** [[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 supplies the full-D ordinary cyclic target consumer]].

**Standing.** Complete author-recorded argument, tier 0; no independent review.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/finite_repairs|finite examples]] retain native forcing and separate
full unit divisibility, complete envelopes, signed charges and ranks.

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/_index|source-root and prefix-correction evidence]].

## Roadmap

The exact consumer is proved. Choosing a successful tail from both closed
ordinary unit modes remains open. Allowing arbitrary tails is equivalent to
target selection; no strictly weaker keystone is asserted.
