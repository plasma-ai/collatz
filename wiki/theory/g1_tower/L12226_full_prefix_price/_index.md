---
name: theory/g1_tower/L12226_full_prefix_price
desc: "Complete literal-prefix pullback preserves actual roots and can improve primitive price through full odd content and bounded signed cancellation."
id: L12226
statement: |
  Let p be 3 or 5 and fix a positive integer shortcut p x+1 source
  C=(p-2)x0+1. A complete prefix of T=E+O letters has
  F=P+2^E z^O F_e, Pi=p^O P(2/p) integral, and
  p^O C+Pi=2^T C_e. For a nonzero integral degree-at-most-k tail
  polynomial J_e(Z)=sum a_j Z^j, k>=1, define
  J_s(X)=sum a_j 2^((k-j)T)(p^O X+Pi)^j.
  Then J_s(C)=2^(kT)J_e(C_e). A tail contact of order N and
  coefficient cap D_e lifts integrally to cap D_e+kO, formal order
  N+kO, and actual binary precision N+kT. For the full coefficient
  contents g_e,g_s, odd(g_s)/odd(g_e)=p^kappa with 0<=kappa<=kO.
  In the original norm ||J||_C=sum |[X^j]J| C^j and S=Pi/p^O,
  (1+2S/C)^(-k)<=||J_s||_C/(2^(kT)||J_e||_(C_e))<=1.
  The exact primitive-margin gain is kappa log2(p) plus
  log2(2^(kT)||J_e||_(C_e)/||J_s||_C), hence is nonnegative.
  Successive complete-prefix operators compose with
  Pi=p^(O2)Pi1+2^(T1)Pi2, T=T1+T2 and O=O1+O2.
status: proved
tier: 0
depends_on: [L12222]
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:40:36Z
---

# theory/g1_tower/L12226_full_prefix_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12226_full_prefix_price/_proof|_proof]]: Integral full-prefix lift, complete content jets, two-sided original norm bounds, composition, and a strict finite primitive gain.

***

The [proof](_proof.md) keeps every prefix letter, every original coefficient,
and the full coefficient gcd. The exact coefficient-jet formula for
$\kappa$ identifies the payable odd content. Divisibility of one evaluated
value is insufficient.

**Dependency role.**
[[theory/g1_tower/L12222_primitive_original_image_price/_index|L12222 supplies the complete primitive-margin consumer]].
The polynomial lift norm is not the original image norm used here.

**Standing.** Author-recorded, tier 0. No independent or formal verification
is claimed. This is an identity and norm bound, not a cofinal escaping-class
estimate for an H1 orbit.

**Controls.** Algebraic pullback and root preservation hold also on signed
integer sources. The positive-source norm inequalities require $C,C_e>0$
and the nonnegative prefix $P$. The same full clearing works for five with
$C=3x_0+1$. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|exact replay]]
includes signed cycles, seed seven, five, composition, and a literal
staggered-band counterexample to equality of primitive prices.

## Roadmap

The transport formula is complete. Selecting a cofinally short nonroot class
on one actual H1 source remains the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/_index|open source-conditioned price problem]].
