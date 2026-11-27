---
name: theory/g2_divergence/L4507_paired_local_selfmap_rigidity/_proof
title: "Local affine self-maps of the full paired language cannot contract \u2014 argument"
desc: "Exact argument and scope of L4507."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Local affine self-maps of the full paired language cannot contract — argument

***

Flip two input coordinates beyond the prefix seen by $\beta$.
The mixed difference of $v(e)$ is zero because its digits enter linearly.
The mixed difference on the left is a finite polynomial in $128/243$,
up to a nonzero rational factor, with integer coefficients of absolute
value at most two. Each coefficient is the mixed difference of one
binary output digit. The polynomial is finite because a local output
rule is affected at only finitely many positions by either flip.

A nonzero integer polynomial vanishing at $128/243$ has leading
coefficient divisible by 243: clear denominators, reduce modulo 243,
and use that 128 is a unit modulo 243. No nonzero coefficient of
absolute value at most two can meet that requirement. Every coefficient
therefore vanishes. By putting the flipped coordinates sufficiently far
along an arbitrary full tape, this tests every pair of coordinates and
every context of the local rule. Thus all its mixed Boolean differences
vanish and $f$ is affine in its input bits.

A binary-valued affine function on a Boolean cube is a constant,
a coordinate, or a complemented coordinate: any two nonzero integer
coefficients would give a range wider than one. A far single flip
excludes a constant when $\lambda>0$. Projection to coordinate $j$
has multiplier $(243/128)^j$, by shifting the convergent 2-adic series;
a complemented projection has its negative. Positivity of $\lambda$
excludes the latter and proves the assertion.

This can obstruct a finite composition of local affine maps that returns
to the entire paired language. It does not classify maps to another
alphabet, restricted integer-only identities, odd-congruence state,
nonlocal maps, or a tower of changing domains. It uses no positive
integer realization and therefore cannot itself exclude an integer
Collatz orbit. The rational-root argument is an algebraic limitation
of this representation, not a sign-sensitive divergence argument.
