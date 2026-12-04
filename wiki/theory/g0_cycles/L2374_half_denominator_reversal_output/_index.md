---
name: theory/g0_cycles/L2374_half_denominator_reversal_output
desc: "Normal runs with endpoint sum at most the actual denominator decrease an ordinary source phase; three or more reversals force an output above half that denominator."
tags: []
sources: []
id: L2374
statement: |
  Let H>=3, B=2^H and d<B be odd and prime to three. A normal word
  2^alpha_i z_(i+1)=3z_i-d, from positive odd r<d to -s with s>0,
  with its final exact exponent greater than H and r+s<=d, has gain
  mu=3^n/2^A<1. In a forcing-one ordinary constant-height source,
  with actual normalization W=((B-1)/d)z, the selected positive odd
  source phase at the reversed endpoint does not increase; it strictly
  decreases if the two phases have different original primitive indices.
  Consequently a primitive positive ordinary source with at least three
  height reversals per normalized half-word has a positive reversal
  output s>d/2 and H<Lambda_half(d), where Lambda_half uses the same
  seed-generated magnitude union as L2017 and eligibility 2s>d.
status: proved
tier: 0
depends_on: [L1084, L2017]
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:44:45Z
---

# theory/g0_cycles/L2374_half_denominator_reversal_output

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2374_half_denominator_reversal_output/_proof|_proof]]: Exact argument and qualifications for L2374.

***

Use the original ordinary source, its normalized sum S, and its odd
oriented difference W. A height reversal has normalized exponent greater
than H. The actual reduced denominator of W/(B-1) is d, hence d divides
B-1 and is prime to three. The selected phase is (S-W)/(2B), with the
physical row exchanged at a height reversal.

Define S(d) as the union of normal magnitude orbits
Y -> oddpart(3Y+d) started at oddpart(d-3r), over odd crossing seeds
0<3r<d. Define Lambda_half(d) as the supremum of nu_2(3Y+d) over
Y in this union with 2*oddpart(3Y+d)>d. The union need not be finite.

**Dependency roles.**
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 supplies the small-numerator classification and actual-phase identity]], extended below from crossing seeds to endpoints with r+s<=d.
[[theory/g0_cycles/L2017_first_large_event_valuation/_index|L2017 supplies existence of a crossing seed and the actual-denominator seed union]].

The three-reversal hypothesis is part of the statement. Its application to
any residual obtained from a reversal-count theorem retains that theorem's
source qualifications. No new unconditional reversal-count bound is asserted.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** Read [[theory/g0_cycles/L2374_half_denominator_reversal_output/_proof|the complete argument and its scope]] and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/_index|The evidence contract states the exact finite coverage and dependencies]].

## Roadmap

The stated result is complete at its stated scope. The full-source compensating
gain bound and primitive-sum cancellation remain open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/_index|the ordinary phase-charge argument]].
