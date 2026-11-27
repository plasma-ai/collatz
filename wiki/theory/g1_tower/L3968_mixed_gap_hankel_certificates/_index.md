---
name: theory/g1_tower/L3968_mixed_gap_hankel_certificates
desc: A fully paid polynomial Hankel certificate excludes the slope-six mixed-gap word beyond the rectangular affine-product window.
tags: []
sources: []
id: L3968
statement: |
  Concatenate the shortcut parity blocks 1^(7+6i)0(11010)^(5+i), i>=0.
  Put q=2^11/3^9, R=32/27, z0=2^39/3^28, z1=R*z0,
  c0=-51/5, c1=(56/5)R^5, f_i=q^binom(i,2)(c0*z0^i+c1*z1^i),
  F=sum_(i>=0)f_i in Q_2, and h_(k-1)=sum_(i<k)f_i. The formal
  original source is s=-1-(2/3)^7 F. For N=2n, n>=1, define
  D_N(X)=det(q^(-binom(i+j,2))(X-h_(i+j-1)))_(0<=i,j<N),
  E_N=N(N-1)(4N-5)/6, C_N=22N^2-29N+7, and
  P_N=2^(11E_N)3^C_N D_N. Then P_N is an integer polynomial of
  degree N with odd leading coefficient, exact nonzero valuation
  v2(P_N(F))=77n^3+(195n^2-115n)/2, and coefficient 1-norm at most
  N! 28^N 3^(48n^3+34n^2-43n+7). Consequently F and s are irrational
  over Q. Complete pullback through any fixed shortcut prefix preserves
  unbounded precision minus log height per degree after full primitive
  division. The word satisfies tending formal H1, including all shallow
  runs. No arbitrary-H1 certificate supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:00:54Z
updated: 2026-10-28T09:00:54Z
---

# theory/g1_tower/L3968_mixed_gap_hankel_certificates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3968_mixed_gap_hankel_certificates/_proof|_proof]]: Complete mixed-gap deposits, a unique least Cauchy-Binet term, integer polynomial clearing, original-prefix price and rational-source exclusion.

[[theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence/_index|evidence/]]: Exact polynomial reconstruction, complete content and original-source valuation checks, with signed, multiplier-five and bounded-defect controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary determinant argument with no imported irrationality theorem.
The finite evidence checks coefficient clearing, full content, exact
source values, complete original prefixes and the controls. It supplies
no independent verification or whole-L527 conclusion.

The certificate has growing degree. Its integer ceiling pays that degree:
`v2(P(M))-log2||P||_1 <= deg(P) log2 max(1,M)` when `P(M)!=0`.
It is not a short direction in the affine quotient of L3966.

[[theory/g1_tower/L3967_mixed_gap_certificates/_index|L3967 supplies the neighboring slope-five affine-product calibration]].
The present proof derives its own complete slope-six deposits and replaces
the affine product with a polynomial determinant. Its positive cubic
budget does not use the additional odd content observed in finite orders.

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence/main.py
```

## Roadmap

The stated calibration has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/hankel_replacement|replacement sketch]]
keeps the bounded-defect source and arbitrary-H1 selection open and
records the failure of the unchanged determinant on the defect test.
