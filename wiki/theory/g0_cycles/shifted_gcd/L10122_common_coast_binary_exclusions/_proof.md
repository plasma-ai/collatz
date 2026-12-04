---
name: theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_proof
title: "Whole-rotation and two-run exclusions"
desc: "A unit rotation defect or two whole-run divisibilities contradict the qualified denominator bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Whole-rotation and two-run exclusions

***

## Closing denominator and the qualified input

Put a=3^266,b=2^422, alpha=a/b, beta=3a/(2b). For a word of length
m containing n B letters, let T=266m+n, E=422m+n,
P=3^T, Q=2^E and D=Q-P. Composition has the form

    Z -> (P/Q)Z+K*S/Q,

with S a positive integer. Positive closure requires D>0 and has
Z_0=K*S/D. Ordinary integrality requires D|K*S. D is prime to six.
Every rotation has the same gcd(D,S): moving one letter changes the
cyclic intercept modulo D by a 2,3-unit. This follows either by
composing the two orders or from their affine conjugacy modulo D.

The consumed input is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's normalization of Rhin's published estimate]]:

    |E-T log2(3)| > 1/(360*T^(133/10)).

Its source is the Proposition (7), p. 160, retained in
`library/rhin_1987_pade_effective_measures/proposition.md`.
This proof does not re-derive that theorem or strengthen its standing.
Using ln2>9/13, delta=E ln2-T ln3 satisfies
delta>1/(520*T^(133/10)). Since 1-exp(-delta)>delta/(1+delta),

    D > Q/(1+520*T^(133/10)) > Q/(521*T^14).          (1)

Also D>3^T/(521*T^14)>2^230>K for T>=266. The last inequality has
the exact base 3^266>2^230*521*266^14 and grows thereafter, because
3*266^14>267^14 and the polynomial step ratio decreases.

## Mechanical words

For 0<n<m, gcd(m,n)=1, define

    w_j(h)=floor(((j+1)n+h)/m)-floor((jn+h)/m).

Changing h from zero to one changes exactly the two adjacent positions
before and at j with jn=m-1 modulo m. One bit increases and the other
decreases, giving an adjacent exchange of 0 and 1 on the circle.
The two words are complete rotations: rotation by s with sn=1 mod m
changes the intercept h from zero to one. A simultaneous rotation can
place the exchanged pair away from the cut.

The two affine maps have raw commutator intercept beta-alpha=alpha/2.
Its numerator is a 2,3-unit. Prefix and suffix maps and the common
denominator only multiply this numerator by powers of two or three.
Thus the intercept difference of these two complete rotations is a
2,3-unit. Their common g=gcd(D,S) divides that difference, forcing g=1.
Ordinary closure would give D|K, contrary to (1) and D>K.

This uses two complete rotations of the same word. It does not split
an arbitrary chain of swaps into independently divisible summands.

## Two-run words

Take A^r B^n, r,n>=1, and set

    X=b^r-a^r>0, Y=(3a)^n-(2b)^n>0,
    Q=b^r*(2b)^n, P=a^r*(3a)^n, D=Q-P>0,
    T=266r+267n, m=r+n.

Put U=alpha^r, V=beta^n. The raw affine intercept is

    S/Q=V*(1-U)/(1-alpha)+(1-V)/(1-beta).

Multiply this identity by (1-alpha)(1-beta), without inverting these
factors modulo D. Since UV=1 modulo D, the right side becomes
(V-1)(alpha-beta). The difference alpha-beta=-alpha/2 is a 2,3-unit.
Therefore g=gcd(D,S) divides V-1 after clearing its 2,3-unit denominator,
and then also U-1. In integer terms

    g|X and g|Y.

Ordinary closure consequently forces BOTH D|K*X and D|K*Y. Since
X<b^r, Y<(3a)^n and Q>P=a^r*(3a)^n, inequality (1) gives

    (2b)^n < K*521*T^14,
    a^r < K*521*T^14.                               (2)

But the maximum of their left sides exceeds
sqrt((2b)^n*a^r)>3^(133m), since 2b>a. Also T<267m. For every m>=2,

    3^(133m)>2^230*521*(267m)^14.

The exact base is 3^266>2^230*521*534^14; the ratio grows thereafter
by 3^133*2^14>3^14 and the decreasing ratio (m+1)/m. This contradicts
(2), because K<2^230. No count bound or coprimality of r,n was used.

## Scope, controls and verification

Ordinary integrality is used at D|K*S for one complete cyclic sequence.
Rational or 2-adic closure does not supply that ordinary divisibility.
The sign K>0 forces D>0, and the actual adjacent multiplier ratio
3/2 supplies the unit commutator and the displayed exponential sizes.
The argument does not exclude all sign- or multiplier-changed maps.

The [evidence](evidence/_index.md) checks 1965 mechanical words through
length 80, exact commutators, five two-run divisor instances, and the
integer comparisons used in both infinite tails. These checks support
the symbolic proofs and do not supply a census-based conclusion.
Words with more switches outside the mechanical class remain open.
