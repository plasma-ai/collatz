---
name: theory/g0_cycles/L2367_compensated_repeated_word_descent
desc: "Two uniform complete-word compensations preserve the original forcing and lower original cycle rank."
tags: []
sources: []
id: L2367
statement: |
  In the positive paired construction of L2368 with multiplier three,
  let H>=3 and f be positive odd, and suppose the original source is ordinary.
  If gamma=(H+2,2,H+2), beta=gamma^2 and the flags are {0,3,5}, replace
  gamma by (4,3,2H-1) and the flags by {2}, except when 509 divides
  m=(X^2+729)/gcd(X^2+729,f(2^H-1)), X=2^(2H+6); then use
  (32,40,2H-66) with flags {2}. The exceptional case requires
  H=201 modulo 508. If instead gamma=(H+2,2,3,H+2) with flags
  {0,4,7}, replace it by (3,3,3,2H) for H<=6 or
  (3,4,6,2H-4) for H>=7, with flags {3}. In both families the new
  source at the same f is positive ordinary, keeps H, normalized length
  and total, and strictly lowers the original rank. The primitive literal
  periods are respectively 12 and 16 before and after replacement.
status: proved
tier: 0
depends_on: ["L2368"]
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:57:03Z
---

# theory/g0_cycles/L2367_compensated_repeated_word_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2367_compensated_repeated_word_descent/_proof|_proof]]: Exact argument and scope for L2367.

***

These are restricted constructions in changed forcing. In the four-letter
family the actual common-mean denominator exceeds 3*2^H, so it fails the
forcing-one height divisor condition. Neither family excludes a new region
of E_min. The result shows that complete compensation can repair a failed
flag-only operation without enlarging the forcing.

**Dependency roles.** [[theory/g0_cycles/L2368_contextual_numerator_rigidity/_index|L2368 supplies the complete-word inverse-grid criterion and fixes the full residual moduli]].


**Standing.** Author-recorded, tier 0. No independent verification or solution
of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/_index|The evidence contract separates reconstructed finite inputs from the written uniform arguments]].

## Roadmap

The stated result has no remaining mathematical obligation. Its extension to
arbitrary actual-height sources is not proved.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/_index|The complete-source sketch identifies the missing uniform supplier and primitive-sum obligation]].
