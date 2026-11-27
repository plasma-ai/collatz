---
name: theory/g0_cycles/L2464_minimum_division_insertion_obstruction
desc: "Appending any positive number of divisions to a cycle word at its minimum cannot preserve ordinary integrality."
tags: []
sources: []
id: L2464
statement: |
  Let w be one period of a positive ordinary shortcut-Collatz
  cycle, rooted at its minimum m, with K odd steps, A total steps,
  numerator N and conductor Delta=2^A-3^K. Then m<2^A. For every
  d>=1 the rational fixed point of w followed by d zero bits is
  m*Delta/(2^(A+d)-3^K) and is not an integer. This includes the
  trivial cycle but does not exclude inserting at a different phase,
  changing several exponents, or changing the odd count.
status: proved
tier: 0
depends_on: ["L2921"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2464_minimum_division_insertion_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2464_minimum_division_insertion_obstruction/_proof|_proof]]: Complete author argument with its exact hypotheses, dependencies and controls.

[[theory/g0_cycles/L2464_minimum_division_insertion_obstruction/evidence/_index|evidence/]]: Deterministic exact evidence for the stated domain, with no cached-success premise.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
the complete argument and its limits. The [evidence](evidence/_index.md)
recomputes the declared exact checks. No independent review, Lean
verification or solution of L526 is claimed.

**Dependency roles.** [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies the explicit minimum bound for the infinite K range. The
finite adjacent-count check and denominator comparison are proved here.

The [[research/g0_cycles/integral_return_folding/closure_and_landing|closed-source
sketch]] uses the result only at its stated scope and retains the
missing ordinary-source coverage.

## Roadmap

The stated result has no remaining obligation at author standing.
The whole-source supplier remains open in the linked research account.
