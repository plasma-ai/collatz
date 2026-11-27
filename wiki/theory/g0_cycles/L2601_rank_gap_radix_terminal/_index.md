---
name: theory/g0_cycles/L2601_rank_gap_radix_terminal
desc: Rank-gap excesses give exact radix coordinates for minimal lifts and force a terminal binary/ternary rectangle for every nonzero integer profile.
tags: []
sources: []
id: L2601
statement: |
  Let y be a nonempty finite vector of distinct positive rationals, each with odd
  numerator and denominator, with common denominator q prime to six. Let
  sigma order its coordinates increasingly and let L be a positive odd
  integer. Put h0_sigma(j)=L+2j, a0=(y_sigma(0)-L)/2 and
  aj=(y_sigma(j)-y_sigma(j-1))/2-1 for j>0. Let (Pv)_sigma(j)
  =sum_(s<=j) v_s. For every positive d prime to q, let rho_d take
  the least nonnegative integer residue of a rational modulo d, and let
  h_(2d) be the minimal increasing integer lift of y modulo 2d with
  first entry at least L. Then h_(2d)=h0+2P*rho_d(a). All single and
  ordered-pair residue floors pass iff a-rho_d(a) is coordinatewise
  nonnegative. Refinement d to pd, p in {2,3}, has threshold digits
  rho_p((a-rho_d(a))/d), and the two refinements commute. For any fixed
  positive weights w_i, put Phi(v)=sum w_i*v_i and Delta_M=Phi(y-h_M).
  The charge Phi(h_N-h_M) equals Delta_M-Delta_N whenever M divides N.
  If y is integral with minimum at least L, then a is nonnegative
  integral and h_(2d)=y iff d>max a. If also a is nonzero and d is
  dyadic with d<=max a<2d, then at M=2d one has h_M!=y and
  h_(2M)=h_(3M)=h_(6M)=y. Consequently the mixed increment
  Phi(h_(6M)-h_(2M)-h_(3M)+h_M)=-Delta_M<0, and the sums of
  squared threshold jumps, weighted by the corresponding upper-rank
  tails of w, are equal along the two paths M,2M,6M and M,3M,6M.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:33:17Z
---

# theory/g0_cycles/L2601_rank_gap_radix_terminal

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2601_rank_gap_radix_terminal/_proof|_proof]]: Least residue gap representatives yield separate threshold radix digits, an exact weighted budget and the terminal zero/one rectangle.

***

The [proof](_proof.md) derives every formula directly from the least
first representative and least positive adjacent gap representatives.
The single floor is the least integer at least L in a coordinate's
residue class; a pair floor is the least positive representative of
the corresponding positive difference. A threshold jump is the change
in the first coordinate, or in an adjacent gap, during one refinement.
Thus its square includes the square of that refinement's modulus.

**Standing.** Complete author-recorded proof, tier0. No independent
examination or formalization is claimed. The argument needs no external
theorem and does not exclude an ordinary cycle.

The lift agrees with the construction in
[[theory/g0_cycles/L2599_ordered_rank_carry_refinement/_index|L2599]],
whose actual row residuals compute the same digits. This is a comparison
of constructions; the proof here is self-contained. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/_index|Perron-cut analysis]]
uses the identities to distinguish an exact carry budget from the open
unit-row strictness supplier. Its exact evidence checks the digit and
terminal formulas on the retained sources and controls.

## Roadmap

The stated identities and terminal rectangle are proved at author
standing. The application to cycle exclusion still requires a
multiplier-three, forcing-one argument forbidding that terminal shape
on the actual shared ranks; this claim supplies no such prohibition.
