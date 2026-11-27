---
name: theory/g1_tower/L3450_integral_pade_image_escape
desc: The full integral Padé image has an exact two-dimensional mod-three minimum and a positive-quadrant bound retaining its odd index.
tags: []
sources: []
id: L3450
statement: |
  For an integer series Phi, L>D and 0<=J<=D, let K be the full
  integral kernel of q_1=...=q_J=0 and [X^n]Q Phi=0 for D<n<L,
  with deg Q<=D. Put P=[Q Phi]_(<=D), x=2/3, and
  Lambda={(3^D P(x),3^D Q(x)):Q in K}. Every image vector has an
  integral polynomial lift and dyadic contact at least L. Suppose
  Lambda has rank two. In the norm sqrt(a^2 A^2+b^2 B^2) with positive
  a,b, let v,w be a Gauss-reduced integer basis. The shortest vector
  with A=1 mod 3 has the norm of v if v_A is a unit mod 3, the norm
  of w if only w_A is a unit, and does not exist if both vanish mod 3.
  There is also an image vector with A,B>0 and aA+bB<5 delta/lambda,
  where delta=ab[Z^2:Lambda] and lambda=||v||. For an exact reset
  source with original prefix (S,T,E,d), a=2^T, b=3^d(E+3^S), and
  a proved uniform precision e, either such root guard gives
  M>=2^(e+T)/(a|A|+b|B|) for every compatible positive integer M.
  If [Z^2:Lambda]=2^nu m with m odd, the positive construction implies
  M>lambda 2^(e-nu)/(5bm). No uniform odd-index bound or cofinal
  escape estimate for arbitrary H1 tapes is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3444]
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3450_integral_pade_image_escape

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3450_integral_pade_image_escape/_proof|_proof]]: Exact Gauss reduction decides the nonzero character minimum; positive rounding keeps the full index and prefix in the bank norm.

[[theory/g1_tower/L3450_integral_pade_image_escape/evidence/_index|evidence/]]: Complete integral-image certificates, source-bit flows, odd-index and cyclic controls.

***

**Standing.** Author-recorded proof, tier 0. The nine finite complete-image
certificates do not imply an asymptotic supplier.

**Dependency role.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444
identifies the tail series with the one original bank]]. The integral image,
Gauss minimum and positive-quadrant construction are re-derived in
[_proof.md](_proof.md). This is a concrete integral Padé family, not an
assertion that every small source-congruence vector has a cheap coefficient lift.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3450_integral_pade_image_escape/evidence/main.py`.
Every finite image is checked for completeness using a primitive full-rank
integer kernel, not merely a selected sublattice.

## Roadmap

The exact finite-dimensional statements are proved. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images|integral-image argument]] retains the cofinal orientation and original-prefix gap.
[[theory/g1_tower/L3451_periodic_reset_image_index/_index|L3451 exhibits an exponentially growing odd index and a paid complete-block repair]], so an odd-unit
shortcut is unavailable in general. The raw modulo-three class can also be
empty before complete original-bank content is removed.
