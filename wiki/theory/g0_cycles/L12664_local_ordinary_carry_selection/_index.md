---
name: theory/g0_cycles/L12664_local_ordinary_carry_selection
desc: "One ordinary orbit can pay a balanced same-depth relation whose only nonzero stripped carry is five."
tags: []
sources: []
id: L12664
statement: |
  For every ordinary positive Syracuse orbit and every selection of four
  one cuts with source-paid current and following quotients as in the
  Conventions, common current depth a, signs (+1,-1,+1,-1), zero signed
  current quotient sum, and zero signed count at each following depth,
  if the base-four carry vector of L12663 is nonzero, one of its nonzero
  entries h has strip_6(h)<1.
status: refuted
tier: 0
depends_on: [L12663]
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12664_local_ordinary_carry_selection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12664_local_ordinary_carry_selection/_refutation|_refutation]]: One ordinary orbit can pay a balanced same-depth relation whose only nonzero stripped carry is five. Argument and exact scope.

***

The local statement is refuted at author tier 0. The orbit in the
refutation is not a closed binary source, so the ordinary closed-source
selector remains open. **Conventions.** A selected cut x has preceding
two-run length a-1, current u=(x-1)/(2*3^(a-1)), and following block
1,2^(b-1) ending at the next one cut, with quotient v there.
Every selected preceding and following block must occur on the same
ordinary orbit. strip_6 removes every factor of two and three from
the absolute value of a nonzero integer.

**Dependency role.**
[[theory/g0_cycles/L12663_depth_balanced_integer_carries/_index|L12663
defines the integral carry construction]] evaluated by this local refutation.

The [_refutation.md](_refutation.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The local lemma is false. A replacement must use complete binary closure
to select a different relation, as explained in the
[[research/g0_cycles/normalized_quotient_coupling/_index|remaining sketch]].
