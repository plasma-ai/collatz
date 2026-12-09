---
name: theory/g0_cycles/L2603_mixed_residual_dependence
desc: Surviving mixed residual dependence either forces integer closure, bounds the common denominator, or identifies three equal minimal rank profiles.
tags: []
sources: []
id: L2603
statement: |
  Let K distinct positive rational values y_i, with odd reduced numerators
  and denominators, satisfy 2^e_i*y_(i+1)=m*y_i+c in one connected cycle,
  where m>=3 is odd, c is an odd integer and e_i>=1. Let q be their
  common reduced denominator, let L>=1 be odd, and let sigma order the
  actual values increasingly. Define h0_sigma(j)=L+2j,
  a0=(y_sigma(0)-L)/2, aj=(y_sigma(j)-y_sigma(j-1))/2-1 for j>=1,
  (Pv)_sigma(j)=sum_(k<=j)v_k, (Av)_i=2^e_i*v_(i+1)-m*v_i and B=AP.
  For integer d>=1 with gcd(q,6d)=1, write rho_s for coordinatewise least
  nonnegative rational residue modulo s. Suppose a>=rho_(6d)(a).
  Put b=(a-rho_d(a))/d, b2=(b-rho_2(b))/2, b3=(b-rho_3(b))/3,
  and h_(2s)=h0+2P*rho_s(a). If B*b2 and B*b3 are dependent,
  either a quotient vector is zero, in which case q=1, or b2=lambda*b3
  for lambda>0. In the nonzero case lambda=3/2 if and only if
  h_(4d)=h_(6d)=h_(12d). If lambda!=3/2, setting
  beta=2lambda/(2lambda-3), t=rho_3(b)-rho_2(b), and S=sum_j|t_j|,
  the nonzero vector t has one sign, q divides every coordinate of B*t,
  and q<=max_i|(B*t)_i|<=max(m,2^max(e_i))*S<=2K*max(m,2^max(e_i)).
status: proved
tier: 0
lean: Collatz.L2603.claim
depends_on: []
created: 2026-10-27T21:10:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2603_mixed_residual_dependence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2603_mixed_residual_dependence/_proof|_proof]]: The full shared incidence turns noncentral dependence into denominator divisibility; the exceptional slope is equality of actual rank lifts.

***

The [proof](_proof.md) is a conditional classification of dependence, not an
exclusion theorem. The denominator bound allows q=1. Equality of profiles
also occurs on positive integer offset cycles, so that alternative requires
an additional argument specific to the literal unit.

**Standing.** Complete author-recorded proof, tier 0. The declaration named
in the `lean:` field, `Collatz.L2603.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded; no independent review or weaker-keystone ruling is claimed. The
proof uses
integral constant forcing and the same actual vertex in both incident rows;
it does not use that the forcing is exactly one.

The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/_index|first-loss analysis]]
retains exact controls, the bounded replay and the primitive-content
supplier refuted by
[[theory/g0_cycles/L2605_primitive_central_exclusion/_index|L2605]].
The stronger total-residue-budget repair in
[[theory/g0_cycles/L2611_primitive_prefix_central_exclusion/_index|L2611]]
remains open. The
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|initial strict-area lemma]]
supplies positivity only at the initial scale. No implication propagating
that positivity follows from the present classification.

## Roadmap

The stated dependence classification is closed at author standing (tier 0), with `Collatz.L2603.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Propagate strict initial area positivity and resolve [[theory/g0_cycles/L2611_primitive_prefix_central_exclusion/_index|the open total-residue-budget repair L2611]] in [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/_index|the first-loss analysis]].
