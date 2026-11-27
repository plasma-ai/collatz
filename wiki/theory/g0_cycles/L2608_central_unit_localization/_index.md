---
name: theory/g0_cycles/L2608_central_unit_localization
desc: Central loss with unit forcing and surviving rank floors requires a negative top-to-small-value row and is excluded in specified small domains.
tags: []
sources: []
id: L2608
statement: |
  Let K>=2 distinct positive rational values y_i>1 with odd reduced
  numerators and denominators satisfy 2^e_i*y_(i+1)=3*y_i+1 in one cycle.
  Let q be their common reduced denominator, d>=1 with gcd(q,6d)=1,
  sigma their actual order, h0_sigma(j)=3+2j, and define rank excesses
  a0=(y_sigma(0)-3)/2 and aj=(y_sigma(j)-y_sigma(j-1))/2-1.
  Suppose a>=rho_(6d)(a), a!=rho_(6d)(a), and R=sum rho_(6d)(a)<2d.
  Put H_sigma(j)=3+2j+2*sum_(l<=j)rho_(6d)(a_l), M=12d and
  k=(A*H-1)/M, where A is the cyclic row matrix. Then some k_i<0,
  and every such row satisfies e_i>=2, H_i>=4d+9 and
  2^e_i*H_(i+1)<=6K-2. Consequently Hmin<=(6K-2)/4 and
  2d+4-K<=R<=2d-1. No such source exists for dyadic d and K<=12.
  For each d in {1,2,4,8,16}, the central budget R<2d is impossible
  even for distinct positive odd integer sources A*Y=c*1 with c>0,
  min(Y)>c and c=1 modulo 12d, without a primitivity assumption.
status: proved
tier: 0
depends_on: [L2606]
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:07Z
---

# theory/g0_cycles/L2608_central_unit_localization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2608_central_unit_localization/_proof|_proof]]: Central loss with unit forcing and surviving rank floors requires a negative top-to-small-value row and is excluded in specified small domains.

***

The [proof](_proof.md) gives the exact argument and its scope.

**Standing.** Complete author-recorded proof, tier 0. No independent
review, formal verification or weaker-keystone ruling is claimed.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|Exact executable evidence]] checks the retained
identities and witnesses; its finite tests do not replace the symbolic argument.

## Roadmap

The negative row follows from the literal unit, nonnegative actual
tail and connectedness. The finite graph and short descent exclude only
their stated domains. General central loss, zero loss, and positivity
propagation remain open. The nonprimitive central witness on the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/central_countercontrol|countercontrol page]]
shows why constant forcing cannot replace one.
