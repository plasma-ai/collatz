---
name: theory/g0_cycles/L2360_one_exceptional_letter_bound
desc: "A uniform actual-denominator bound for one exceptional normal letter, with a complete targeted height-49 decision."
tags: []
sources: []
id: L2360
statement: |
  Let d>3 be odd, v a positive odd integer with 3v<d, and let the exact
  signed normal recurrence 2^alpha z_next=3z-d start at v and end at
  -s with s positive odd, with word (1^(J-1),delta+1,1^k,ell),
  J,delta>=1, k>=0 and ell>=2. Put p=3^J+(2^delta-1)2^J.
  Then ell-1 < log2(3)*log2(d*p/2^(J+delta)) and
  d^64>2^(25*(ell-1)+10). In particular ell>=2H+2 requires
  d^64>2^(50H+35). At H=49,d=4432676798593 no such word has
  ell>=100, for any exceptional position, size or appended ones tail.
status: proved
tier: 0
lean: Collatz.L2360.claim
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/g0_cycles/L2360_one_exceptional_letter_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2360_one_exceptional_letter_bound/_proof|_proof]]: Exact head and terminal clocks prove the one-letter bound and finite height-49 certificate.

***

**Significance.** The first and terminal exact binary clocks give the bound. The fixed-denominator decision is exhaustive by the proved finite parameter bounds; it is not an orbit cutoff.

**Dependency roles.** The argument is derived directly from the stated arithmetic or the reconstructed complete counterexample.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L2360.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
states every part, the targeted height-49 decision included. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. No independent
verification and no solution of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/_index|The evidence contract distinguishes exact source checks, finite certificates and the written uniform arguments]].

## Roadmap

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/_index|The complete-source argument retains the remaining arbitrary-prefix and full-conductor gaps]].
Primitive-sum actual-difference-conditioned cancellation remains separate.
