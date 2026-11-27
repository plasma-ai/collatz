---
name: theory/g0_cycles/L13061_paired_rational_period_superposition/evidence
desc: "Exact reconstruction, primitive-word tests, native exponent replay and denominator inequalities for periodic superpositions."
tags: []
sources: []
created: 2026-10-30T10:33:27Z
updated: 2026-10-30T11:32:46Z
---

# theory/g0_cycles/L13061_paired_rational_period_superposition/evidence

[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|..]]

[[theory/g0_cycles/L13061_paired_rational_period_superposition/evidence/main.py|main.py]]: ...

***

The entry point reconstructs the fixed points directly from their short
component conductors. It does not build the much larger full-period affine
numerator. The two explicit witnesses are replayed through 263466 blocks
and 896716 native odd rows, using their single common reduced denominator.
Every intermediate division and odd exponent is exact. Word primitivity is
tested over all possible proper period divisors.

Three- and four-component examples use component periods $(7,10,13)$ and
$(5,7,9,11)$ with the guarded macros. Their complete macro cycles are
replayed, together with exact prefix interval checks. The proof supplies
native realization between those boundaries. These are first tests of the
general superposition formula; the parametric argument, rather than their
finite coverage, proves failure of every fixed polylogarithmic bound.

Both modes run the same checks. The entry point and helpers signal failures
explicitly, including under optimized Python. No large witness file is
required: the macro recipes and component periods specify every exact input.
The output folder holds disposable summaries and is not evidence input.

The helper `util/repairs.py` checks all ten primitive binary macro words
of lengths one through three, and three primitive mixed cycles of 50,
127 and 257 macros. Exact endpoint bounds cover all $2^{17}$ independently
swapped guarded macros and expose the prefix-count exponent $222/17$.
It also checks the fixed commutator divisor for every coprime binary
mechanical word through sixty blocks on each of the three label pairs.
Two 2050-block guarded rational controls have shortest cyclic disagreement
arcs of 1683 and 43 blocks respectively. They test the boundary of the
localized-rotation repair; neither is an ordinary cycle. An exact integer
inequality at $B=2048$, with a monotone ratio beyond it, checks the
numerical constant in that repair's qualified polynomial consumer.
