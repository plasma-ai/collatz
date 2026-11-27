---
name: theory/g0_cycles/L2611_primitive_prefix_central_exclusion
desc: Open primitive central exclusion with the stronger total-residue budget supplied by the full prefix residuals.
tags: []
sources: []
id: L2611
statement: |
  Let distinct positive odd integers Y_i form one connected cycle
  2^e_i*Y_(i+1)=3*Y_i+c, with e_i>=1, c>0, min(Y)>c and
  gcd(c,Y_0,...,Y_(K-1))=1. Let d>=1 satisfy c=1 modulo 12d.
  In actual increasing order sigma define a0=(Y_sigma(0)-3)/2 and
  aj=(Y_sigma(j)-Y_sigma(j-1))/2-1. If
  sum_j rho_(6d)(a_j)<2d, then a=rho_(6d)(a), where rho_s denotes
  coordinatewise least nonnegative residue modulo s.
status: open
depends_on: []
created: 2026-10-27T23:34:10Z
updated: 2026-10-27T23:37:07Z
---

# theory/g0_cycles/L2611_primitive_prefix_central_exclusion

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. Primitivity, connectedness, actual increasing
order and the literal rows are all retained; none may be replaced by
independent residue choices.

## Roadmap

The premise is exactly the full-prefix central relation by
[[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606]]. It is stronger
than equality of the three separate rank profiles, whose analogous
exclusion is refuted by
[[theory/g0_cycles/L2605_primitive_central_exclusion/_index|L2605]]. All
five witnesses fail this premise. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|complete bounded word test]]
finds no counterexample in its stated domain, which is not a proof.

Dropping primitive content is false, even at a dyadic scale, by the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/central_countercontrol|central clearing]].
The negative-row lemma in L2608 concerns the exact unit and its actual
nonnegative tail; it cannot be applied directly to an arbitrary offset.
Success here would address only the nonzero central branch. Zero and
noncentral first loss would still remain.
