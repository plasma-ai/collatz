---
name: theory/g0_cycles/L2610_cyclic_interval_propagation
desc: Open sufficient propagation of strict cyclic-interval residual area on a positive rational unit source with surviving rank floors.
tags: []
sources: []
id: L2610
statement: |
  Let K>=2 distinct positive rational values y_i>1 with odd reduced
  numerators and denominators form one cycle 2^e_i*y_(i+1)=3*y_i+1.
  Let q be their common reduced denominator, sigma their actual order,
  a0=(y_sigma(0)-3)/2, aj=(y_sigma(j)-y_sigma(j-1))/2-1,
  Q the permutation from rank to cycle, C the cumulative-sum matrix,
  A the cyclic row matrix and B=AQC. Let R_r rotate rank coordinates,
  T_r=CR_r and L_s(v)=(v-rho_s(v))/s using least integer rational residues.
  For dyadic d, stack B*L_(pd)(a) and
  B*T_r^(-1)*L_(pd)(T_r*a), r=0,...,K-1, to obtain W_(p,d), p=2,3.
  Let I_d be the Gram determinant of W_(2,d),W_(3,d).
  If I_d>0 and a>=rho_(12d)(a) coordinatewise, then I_(2d)>0.
status: open
depends_on: []
created: 2026-10-27T23:34:10Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2610_cyclic_interval_propagation

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. This is a sufficient propagation assertion,
not a proved consequence of the rank floors. All moduli are coprime to q
because q is prime to six. The coordinate inequality is exactly survival
of the original modulus-24d rank floors.

## Roadmap

The construction and initial strictness are supplied by
[[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_index|L2607]], using
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|L2602]]. An
ordinary nontrivial source passes all floors and has eventual zero area,
so this propagation statement would exclude it. Its rational domain may
be stronger than needed; a proof of ordinary first-loss exclusion would
also suffice. Neither is known here.

The rational propagation assertion remains open. The ordinary noncentral
branch is excluded by
[[theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion/_index|L2612]], while
[[theory/g0_cycles/L2608_central_unit_localization/_index|L2608]] localizes
the nonzero unit central branch. The exact 41-letter word in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/failures|rational-domain witness]]
passes the modulus-24 floors and is strict at d=1 and d=2, so this domain
is nonempty. It does not test central-size loss. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/_index|research sketch]]
states the surviving construction and the exact failed suppliers. No
independently confirmed weaker-keystone status is claimed.
