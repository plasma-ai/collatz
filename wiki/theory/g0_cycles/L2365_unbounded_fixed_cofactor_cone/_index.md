---
name: theory/g0_cycles/L2365_unbounded_fixed_cofactor_cone
desc: "The two scalar single-two necessary inequalities leave an unbounded cone for every fixed cofactor through 255."
tags: []
sources: []
id: L2365
statement: |
  For every even integer J>=256 and integer 1<=g<=255, set
  H=2J, m=7J/2, p=3^J+2^J and q=3^J. Then m>=J+1 and
  2^(m+1)*g<2^H*p, while 3^m*p>q*2^(m+H+2)*g.
  These are scalar inequalities only: no seed, event, denominator,
  exponent word closure or ordinary source is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:05:28Z
---

# theory/g0_cycles/L2365_unbounded_fixed_cofactor_cone

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2365_unbounded_fixed_cofactor_cone/_proof|_proof]]: Two exact bases and strict induction ratios preserve an unbounded scalar cone.

***

**Significance.** Exact base inequalities using only the dominant 3^J term persist under J->J+2. This refutes using those two inequalities and a fixed cofactor alone to bound the exceptional position.

**Dependency roles.** The argument is derived directly from the stated arithmetic or the reconstructed complete counterexample.

**Standing.** Author-recorded, tier 0. No independent verification and no solution of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/_index|The evidence contract distinguishes exact source checks, finite certificates and the written uniform arguments]].

## Roadmap

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/_index|The complete-source argument retains the remaining arbitrary-prefix and full-conductor gaps]].
Primitive-sum actual-difference-conditioned cancellation remains separate.
