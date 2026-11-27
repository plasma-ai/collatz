---
name: theory/g1_tower/L3350_root_pinned_quotient
desc: Exact original-bank precision, root ideals and guarded metric bounds in the complete odd-saturated source quotient.
tags: []
sources: []
id: L3350
statement: |
  At a normal cut n of an integral full odd-index source f, use
  K_n={P:deg P<=n, [Pf]_k=0 for n<k<2n}, C=[Pf]_(<=n),
  w=a^n(P(2/a),C(2/a)), weights omega_l=2^l a^(n-l), and the
  complete odd-saturated image Lambda with its unique-lift metric Q.
  Here a is an odd prime. For an actual integer bank Y, every image
  value Yw_1+w_2 is divisible by 2^M, M=2n+J_(n-1), where J_m
  counts all even steps through odd ordinal m. If a Hermite basis is
  (a2,b2),(0,c2), then g=gcd(a2 Y+b2,c2) and c=a2 c2/g satisfy
  L_Y(Lambda)=g Z and Lambda intersect Q(1,-Y)=Z c(1,-Y).
  Put S_m=sum_(i<=m)f_i(2/a)^i. Write Pi for the weighted
  coefficient plane, s_l=S_(n-l),
  z=Y one+s, ell=||c(1,-Y)||_Q, and d=covol_Q(Lambda).
  Then ell=c|z_Pi|/|one_Pi wedge s_Pi| and d=ell g/|z_Pi|.
  The minimum mu over w in Lambda with a|w_1 and a not dividing w_2
  obeys g/|z_Pi|<=mu<=sqrt(g^2/|z_Pi|^2+a^2 ell^2/4).
  For the positive-offset actual source, its normalized weighted
  one-norm is at least 2^M/(Y+S_n), and
  mu>=2^M/((Y+S_n)sqrt(n+1)). These are lower ceilings on any
  proposed upper supplier, not an H1 exclusion or an upper estimate.
status: proved
tier: 0
depends_on: [L3348, L3349]
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:27:20Z
---

# theory/g1_tower/L3350_root_pinned_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3350_root_pinned_quotient/_proof|_proof]]: Complete odd saturation preserves source precision; the root ideal fixes the perpendicular distance and the paid integer ceiling.

[[theory/g1_tower/L3350_root_pinned_quotient/evidence/_index|evidence/]]: Exact rational root geometry, complete integer kernels, source precision and sparse least-realizer controls.

***

Author-recorded, tier 0. All statements retain the complete original
source and the same integer bank. Coefficient content is not image
content. No independent review or cofinal arithmetic upper bound is
claimed.

**Area frame.** [[theory/g1_tower/_index|The g1 chapter frames the use of source precision and primitive height in positive-integer H1 exclusion]].

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/root_pinning|The root-pinning sketch identifies the cofinal upper estimate still needed after these exact lower bounds]].

## Roadmap

The [proof](_proof.md) computes the root ideal and metric exactly,
extends the source precision through odd saturation, and proves the
integer ceiling. It also records the current-value identity, the sparse
finite-prefix obstruction to a proposed duality, and the precise limited
conclusion of cross-cut determinant pinning.

[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348 supplies the quotient and rank-two unique lift]].
[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349 supplies the positive-integer source budget and whole-target reduction]].
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 is the intended exclusion target]].

The [evidence driver](evidence/main.py) uses exact rational arithmetic
for root ideals, metric guard bounds, source identities and sparse
counterexamples, with both control maps. It also supplies the arithmetic
utilities used by the neighboring source calculations.
