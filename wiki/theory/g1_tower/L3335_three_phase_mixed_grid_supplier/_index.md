---
name: theory/g1_tower/L3335_three_phase_mixed_grid_supplier
desc: |
  A mixed-grid determinant has a positive cubic primitive margin and excludes the entire three-phase reset tape.
tags: []
sources: []
id: L3335
statement: |
  Fix d>=1 and eta in {1,-1}. Put q=3/2,
  phi(3b+s)=3b(b+1)/2+s(b+1), 0<=s<3, p_j=dj+phi(j),
  w_j(q,X)=q^p_j X-eta sum_(l=0..j)2^l q^(p_j-p_l), and
  rho=-eta 3^(-d) sum_(l>=0)2^l q^(-p_l), the sum taken in Q_2.
  Let P_n(M) be the primitive integer normalization of
  Z_n(q,-3^d M)=det(w_(i+3j)(q,-3^d M))_(0<=i,j<n), and
  V_n=v2(P_n(rho)), H_n=bit_length(||P_n||_1).
  For n divisible by 3, P_n has degree n and is nonzero at rho, and
  liminf_(n->infinity, 3|n) (V_n-H_n)/n^3
  >=7/6-(103/144)log2(3)>1/45.
  Consequently rho is irrational and no positive integer bank realizes
  the entire reset tape d_j=d+ceil(j/3), g_j=1, for multiplier 3 and offset eta.
  [map: shortcut T; this fixed-tape assertion does not settle L527 or L1467]
status: proved
tier: 0
depends_on: [L3162]
created: 2026-10-26T11:26:24Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L3335_three_phase_mixed_grid_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_proof|_proof]]: A unique least tail term, three column differences, and explicit primitive cancellation prove the mixed-grid margin.

[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/evidence/_index|evidence/]]: Exact primitive pencils, compatible-bank valuations, q-difference identities, and multiplier and sign controls.

***

**Standing.** Author-recorded proof, not independently examined. The
[argument](_proof.md) proves an exact dyadic valuation, a formal q-power
divisor, and a sufficient ordinary norm bound. It does not assume any
unproved estimate for specialized coefficient content. The
[evidence](evidence/_index.md) checks these identities and finite primitive
polynomials; finite checks do not replace the all-order argument.

**Dependency role.**
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162 supplies the same-bank reset coordinates and their compatible dyadic value]].
The polynomial here has degree n. It is distinct both from L3162's affine
normalized-tail pencil and from L1467's one-point Hankel polynomial.

The phase-block determinant with rows (s,l), 0<=s<3, 0<=l<n/3,
and entries y_(3(l+j)+s+1) is this mixed grid up to a row permutation
and a nonzero rational scalar. The scalar disappears on primitive
normalization. No claim about the complete integer gcd of the different
families is transferred between them.

For d=1 and eta=1 the first finite values are:

| n | V_n | H_n | V_n-H_n |
| --- | --- | --- | --- |
| 6 | 411 | 314 | 97 |
| 9 | 1224 | 963 | 261 |
| 12 | 2694 | 2183 | 511 |
| 15 | 5010 | 4126 | 884 |
| 18 | 8361 | 6983 | 1378 |

The general-tape limitation belongs to
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|the whole-L527 sketch's orbit-selection gap]].
The periodic tape supplies both the finite source operator and the exact
tail nodes. H1 alone has not supplied their replacement.

## Roadmap

The stated fixed-tape result is closed at author standing. An
orbit-selected construction for arbitrary H1 tapes remains separate and open.
