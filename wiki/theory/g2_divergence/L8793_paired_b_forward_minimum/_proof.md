---
name: theory/g2_divergence/L8793_paired_b_forward_minimum/_proof
title: "The complete forward minimum of the paired B construction \u2014 argument"
desc: "Argument, hypotheses and limits at author standing."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# The complete forward minimum of the paired B construction — argument

***

Use the B block matrix and initial affine formula of
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500]].
Every block has multiplier $r=243/128$, and every internal prefix has
multiplier at least $1/2$ and nonnegative carry. From block two onward
the full multiplier is at least $r^2/2>1$. Every such state exceeds $B_0$.

It remains to compare the first two blocks. When $e_0=0$, the first
output bit is zero, so $B_1=B_0/2$; all other prefix multipliers are at
least $1/2$ and their carry is nonnegative. When $e_0=e_1=1$, the
only prefix multiplier below one is at clock five, with value
$(27B_0+19)/32$. The first B word is 1110011, forcing $B_0\ge7$;
this value is below $B_0$. When $e_0=1,e_1=0$, the only prefix
multiplier below one is at clock eight, with value
$(243B_0+251)/256$. The first B word is 1110110, forcing
$B_0\equiv39\pmod {128}$ and hence $B_0\ge39$; this too is below
$B_0$. Substitution of the B initial formula gives the three stated
expressions. The finite prefix comparison covers both possibilities
for $e_2$ and is calibrated on all eight input triples.

The two $e_0=1$ expressions have numerators divisible by their dyadic
denominators. Reducing them modulo three gives value two. Therefore
$(2B_{\min}-1)/3$ is a positive odd integer, less than $B_{\min}$,
whose next shortcut state is $B_{\min}$. Simplifying gives the two
claimed original-source formulas.

The sources are positive and smaller than the original $n$, and share
the divergent bounded-depth future of B, conditional on the paired
ordinary input. Their codes need not be paired. Thus this success
cannot be iterated as a proof of GE_bin. It does show that further
forward anchoring on this particular B orbit cannot keep improving
the source size; its global minimum has already been reached.
