---
name: theory/g0_cycles/L2369_unrestricted_two_copy_replacement
desc: "A complete changed-forcing counterexample to the unrestricted primitive-root two-copy replacement selector."
tags: []
sources: []
id: L2369
statement: |
  Every positive ordinary paired 3x+f source of L2368 with H>=3,
  positive odd f, beta=gamma^2, gamma a primitive positive word of length
  four, primitive literal period sixteen, and an odd admissible flag set
  containing a common reversal in both copies, has a lower original rank
  at the same f,H among positive words gamma_prime of length four with
  sum(gamma_prime)=sum(gamma), repeated twice, with any odd admissible
  flag set. Original rank is (primitive literal period, maximum phase).
  No actual-height difference denominator or gcd guard is assumed.
status: refuted
tier: 0
depends_on: ["L2368"]
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:57:03Z
---

# theory/g0_cycles/L2369_unrestricted_two_copy_replacement

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2369_unrestricted_two_copy_replacement/_refutation|_refutation]]: Exact argument and scope for L2369.

***

The universal statement is false on its stated changed-forcing domain.
The counterexample has an ordinary sum fold of period four. It does not
refute the disjunction between ordinary sum folding and compensation,
nor a replacement assertion conditioned on all E_min source hypotheses.

**Dependency roles.** [[theory/g0_cycles/L2368_contextual_numerator_rigidity/_index|L2368 supplies the exact paired inverse-grid criterion used to exhaust the declared replacement class]].


**Standing.** Author-recorded, tier 0. No independent verification or solution
of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/_index|The evidence contract separates reconstructed finite inputs from the written uniform arguments]].

## Roadmap

The stated result has no remaining mathematical obligation. Its extension to
arbitrary actual-height sources is not proved.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/_index|The complete-source sketch identifies the missing uniform supplier and primitive-sum obligation]].
