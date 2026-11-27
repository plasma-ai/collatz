---
name: theory/g1_tower/L3288_positive_linear_cone
desc: |
  Positive linear height savings detect exactly the exclusion of
  nonnegative rational centers; bounded odd index alone does not force them.
tags: []
sources: []
id: L3288
statement: |
  Let rho be in Z_2 and let Lambda_U={(a,b) in Z^2:
  v2(a*rho+b)>=U}, for integers U>=1, with v2(0)=infinity.
  Set P_U=min{a+b:(a,b) in Lambda_U, a>0, b>0}, and let
  lambda_U be the shortest nonzero Euclidean length in Lambda_U.
  Then P_U<=16*2^U/lambda_U. Moreover P_U/2^U tends to zero
  if and only if rho is not a nonnegative rational. For rho=r/t>=0
  in lowest terms with t>0 odd, P_U>=2^U/max(r,t); for rho=r/t<0,
  P_U<=t-r. For a finite set of primitive integer linear forms
  L_j=c_j+b_j X whose valuations v_j=v2(L_j(rho)) are positive
  and finite, with at least two distinct values, put V=max_j v_j and
  Gamma=sum_j Z*2^(V-v_j)*L_j. If two fixed forms in the set are
  independent and d0 is the odd part of their determinant, then
  Gamma is contained in {L in Z[X]_(degree<=1):v2(L(rho))>=V},
  its index there is odd and divides d0, and it contains d0 times
  that congruence lattice. The equality of these lattices at rho=1
  does not imply any unbounded positive-coefficient height surplus.
status: proved
tier: 0
depends_on: [L3286]
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# theory/g1_tower/L3288_positive_linear_cone

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3288_positive_linear_cone/_proof|_proof]]: A rounded Gauss fundamental cell supplies a positive vector; rational
evaluation and aligned determinant minors prove the converse and index bounds.

[[theory/g1_tower/L3288_positive_linear_cone/evidence/_index|evidence/]]: Exact Gauss reduction, positive rounding, rational controls, and
bounded odd-index aligned unions, with no infinite-realizer inference.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes the equivalence and the finite-index statement directly.
The [evidence](evidence/_index.md) checks exact Gauss reduction,
positive rounding, rational controls and aligned integer unions.

**Dependency role.**
[[theory/g1_tower/L3286_odd_run_quartic_normal_form/_index|L3286 supplies the Gauss-basis norm estimate, the nested-lattice rationality criterion, and the zero-defect degree-one odd-run lattice]].
Thus the positive cone applies to the actual padded lattice of two
consecutive odd states. All earlier affine data stay at the same bank.

This sharpens the positive-quadratic condition: a negative rational
seed has a fixed positive linear form that vanishes, whereas a
polynomial positive on the whole real line cannot vanish there.
Neither statement proves exclusion of any H1 positive integer seed.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape|coupled-phase sketch]]
uses this equivalence to identify its missing arithmetic input.

## Roadmap

The stated cone and union results are closed at author standing.
The remaining research problem is an H1-specific exclusion of a
nonnegative rational center, or a positive supplier constructed from
the particular word with adequate height. Abstract lattice saturation
does not supply that exclusion.
