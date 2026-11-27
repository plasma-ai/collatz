---
name: theory/models_computation/burst_compression/L4660_convex_spread_regularity/_refutation
title: "Convex spread regularity: counterexample"
desc: "A full exact module has eight degree-one generators and a degree-twenty-four generator at exponent spread nineteen."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Convex spread regularity: counterexample

***

Set $n=8$. In order $h=-15,\ldots,8$ take

$$(u_h)=(19,17,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0,0,1,2,4,6,8).$$

The increments are nondecreasing and all exponents are nonnegative;
the spread is 19. The complete rational polynomial kernel has minimal
indices

$$(1,1,1,1,1,1,1,1,24).$$

The retained input contains all nine integer polynomial vectors. The
checker verifies every original polynomial equation, distinct leading
positions and independent specializations at $8/9$. It constructs a
complete kernel basis over the prime field of order 1073741827 using
unimodular extended-gcd elimination and checks the same degree list.
For each $L$, the zero-one coefficient matrix has rational rank at least
its rank modulo that prime, so $\dim K_L(\mathbb Q)\le\dim K_L(\mathbb F_p)$.
The lifted row-reduced family supplies the opposite inequality with the
same predictable-degree Hilbert function. Hence this certifies the exact
characteristic-zero minimal indices, not agreement of modular guesses.
The nonzero eight-minors over the prime field also certify full row rank.

Thus $24>19$ refutes the statement. For comparison, the retained
nonconvex $n=3$ sequence $(1,5,5,2,6,6,0,4,1)$ has spread 6 and indices
$(1,3,5,7)$. The convex example is the relevant stronger obstruction.
Neither example is a binary ramp: binary slopes have form
$h+\epsilon_{M+h}$ and cannot repeat more than twice. No conclusion about
all binary windows or an ordinary Collatz source follows. This is an
author-recorded exact counterexample, not independent verification.
