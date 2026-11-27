---
name: theory/g0_cycles/L2366_bounded_defect_excursion
desc: "Uniform eligible and terminal bounds for seed segments with a specified number of nonunit letters."
tags: []
sources: []
id: L2366
statement: |
  Let d>=5 be odd and let v be a positive odd integer with 3v<d.
  Follow the exact signed recurrence 2^alpha z_next=3z-d from z_0=v.
  For any event letter ell, let n count preceding letters at least two,
  and write its output as -s, s positive odd. With lambda=log2(3),
  2^(ell-1)<d^(lambda^(n+1)). If 3s>=d, also
  2^(ell-1)<3*d^(lambda^(n+1)-1). Consequently, if d<2^H and H>=4,
  a zero-defect segment has neither an eligible event ell>H nor an event
  ell>=2H+2. No finiteness assumption on the forward seed orbit is needed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:57:03Z
---

# theory/g0_cycles/L2366_bounded_defect_excursion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2366_bounded_defect_excursion/_proof|_proof]]: Exact argument and scope for L2366.

***

The number of nonunit letters, rather than total word length, controls this
bound. Arbitrarily many ones are included. The exponent grows with n; this
does not bound arbitrary mixed prefixes or prove an eligible-order supplier.

**Integrality.** The proof uses the ordinary positive integer odd part in
each macro step. Actual-height use additionally requires d dividing 2^H-1.
Rational or changed-forcing sources need not have that divisor property.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/valuation_limits|The valuation analysis retains the exact two-step growth failure and the finite cylinder algorithm]].


**Standing.** Author-recorded, tier 0. No independent verification or solution
of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/_index|The evidence contract separates reconstructed finite inputs from the written uniform arguments]].

## Roadmap

The stated result has no remaining mathematical obligation. Its extension to
arbitrary actual-height sources is not proved.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/_index|The complete-source sketch identifies the missing uniform supplier and primitive-sum obligation]].
