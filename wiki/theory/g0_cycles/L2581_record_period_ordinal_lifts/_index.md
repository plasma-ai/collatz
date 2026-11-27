---
name: theory/g0_cycles/L2581_record_period_ordinal_lifts
desc: >-
  L2581: upper-record periods admit ordinary nonclosing integer paths
  matching a positive rational cycle's full order and any finite smooth
  residue precision, with an exact return defect.
tags: []
sources: []
id: L2581
statement: >-
  Let distinct positive rational y_i=n_i/q, 0<=i<K, K>=2, be a
  literal-unit Collatz cycle with positive exponent word e, common
  reduced denominator q, E=sum e_i and rho=3^K/2^E<1. Suppose that
  for every 1<=l<K the least dyadic power strictly above 3^l, divided
  by 3^l, is greater than 2^E/3^K. Then the complete order of the
  y_i equals the order of A_i=3^i/2^(sum_(j<i)e_j), from any start.
  For every r,s>=0, all sufficiently large positive integers x_0
  congruent to n_0*q^(-1) modulo L=2^(E+r+1)*3^s follow the exact
  K exponent labels on positive odd integers x_i, have the same full
  rank order, satisfy q*x_i=n_i modulo M=2^r*3^s, and place x_K and
  x_0 in the same rank gap relative to x_1,...,x_(K-1). Nevertheless
  x_0-x_K=(D/q)*2^(r+1)*3^s*j>0, where D=2^E-3^K and
  j=(q*x_0-n_0)/L>0. Thus these finite rank and residue data do not
  imply actual closure or a positive congruent gap below M.
status: proved
tier: 0
depends_on: [L2186]
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2581_record_period_ordinal_lifts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2581_record_period_ordinal_lifts/_proof|_proof]]: Record inequalities determine order; integer cylinders preserve it but retain a nonzero metric defect.

***

The [proof](_proof.md) uses the affine constants' positive sign, an exact
record inequality, and the integer cylinder of the whole exponent word.
There is no fixed-window qualification: the full period's ordinal data
are preserved. The constructed paths are explicitly nonperiodic.

**Dependency role.**
[[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186]]
supplies q dividing D and prime to six. These are the denominator facts
used in the cylinder and return-defect formula.

**Verification record.** Complete author-recorded proof, tier 0. No
independent review or formalization. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|exact
evidence]] checks all proper lengths for the periods (17,27) and
(15601,24727), every integer row, all ranks, the residue correlations,
and the real-window failure. The uniform lemma follows from the proof,
not from these finite cases.

**Scope.** This refutes replacing actual closing equality solely by rank
and finite residue summaries in a short-gap supplier. It does not refute
a nonlinear estimate that retains the same actual integer in the closing
row and its outgoing row. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|weighted
threshold construction]] retains that metric obligation.

## Roadmap

The stated lift and its scope are proved. A strict bound on actual closed
sources remains open; the lift is not an integer countercycle.
