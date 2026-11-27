---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/amplifier_limits
title: "Exact domains of negative-center amplification"
desc: "Complete source-dependent bounds test known negative cycles, rational primitive centers and original-dependent negative words without asserting a universal supplier obstruction."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# Exact domains of negative-center amplification

***

**Standing.** Author-recorded construction bounds and finite failures.
No no-go theorem for arbitrary earlier words is claimed. In this page (1)
denotes a protected entry y=2^s n+d, s>=0, 0<=d<B*2^s, d=0 at s=0 and
d odd otherwise, with full relative price G/2^s. The complete original
prefix is already included in this notation.

The L4739 counterexample uses the fixed point -1 as an inverse amplifier.
Test its strongest direct extension before treating that failure as final.
Let -a be any odd phase of one of the three known negative shortcut cycles,
the negatives of the positive 3x-1 cycles through 1,5,17. Their per-circuit
data (odd count p, length q) are (1,1), (2,3), and (7,11), with R=3^p/2^q>1.
There are ten odd phases in total.

At an equal-count entry (1), r inverse circuits produce

    m+a = 2^(qr)(y+a)/3^(pr),
    y=2^s n+d,
    full relative gain = R^r/2^s.               (4)

Integrality requires 3^(pr) dividing y+a. It also makes the r circuits
literal: m+a is divisible by 2^(qr), so their source is in the cycle word's
binary cylinder. Test m>0 explicitly. Equation (4) pays the ENTIRE original
prefix if and only if R^r>2^s.

This construction has an exact source-dependent finite domain. If it pays,
write y+a=3^(pr)t with t>=1. Then

    2^(qr) <= m+a=(y+a)/R^r
             < (y+a)/2^s < n+B+a <= n+3+a.    (5)

Thus r is bounded by 2^(qr)<n+3+a. For each r, payment bounds s by
3^(pr)>2^(qr+s). Finally d is fixed modulo 3^(pr). At s>=1 it is odd and
lies in an interval of length B*2^s<3*2^s, while its odd representatives
are spaced by 2*3^(pr)>4*2^s. There is AT MOST ONE candidate d. At s=0,
only d=0 is allowed. These are exhaustive bounds for this construction;
there is no fixed scale, odd-count, or exponent cutoff.

The exact evidence tests the complete domains for the three unchanged
originals and the full prefix bounds in L4740:

| Original fixture | Parameter pairs | Maximum r | Maximum s | Congruence hits |
| --- | ---: | ---: | ---: | ---: |
| 12 blocks | 1831 | 74 | 43 | 0 |
| 24 blocks | 6911 | 146 | 85 | 0 |
| 36 blocks | 15665 | 221 | 129 | 0 |

There are 24,407 parameter pairs in total. The necessary congruence already
fails throughout; no approximation or forward-horizon non-hit is used for
this conclusion. The result covers this known-cycle amplifier at every
entry satisfying (1), hence at every retained GE anchor. The positive
calibration recovers the inherited 679 <- 603 gain 9/8, and the negative-d
calibration recovers the L4739 1820799/1438655 gain 81/64. In particular the
method has not accidentally discarded the known head predecessor.

**Standing: the construction and complete finite-domain result are proved
at author scope; universal acquisition is open.** This does not classify
unknown negative cycles or nonperiodic earlier words, nor exclude this
construction on other originals. It is stronger than merely searching more
odd steps, but it still supplies no paid source for a hypothetical minimum.

### Repair beyond the known integer cycles

A nonintegral negative fixed point lies outside that bank, so this possibility
was also derived and tested. For any literal expanding word

    F_w(z)=(3^p z+C)/2^q,   Delta=3^p-2^q>0,

the fixed point is -C/Delta. An r-fold inverse at y exists integrally exactly
when 3^(pr) divides Delta*y+C. With t=(Delta*y+C)/3^(pr), its source is

    m=(2^(qr)t-C)/Delta.

Divisibility by Delta is automatic: 3^p=2^q modulo Delta, and both are units
there. The complete affine identity with an integer endpoint gives the exact
word w^r, so no rational ancestor is used as the eventual supplier. Require
m>0. Its full relative gain is again 3^(pr)/2^(qr+s).

The same positive-source estimate gives the exhaustive bound

    2^(qr) <= Delta*m+C < Delta*(n+3)+C.

For each r and profitable s, d is now fixed modulo 3^(pr) by

    d=-2^s n-C*Delta^(-1) modulo 3^(pr).

The previous parity and interval argument still leaves at most one d. This
retains the complete original price and uses no arbitrary scale cutoff.

The first test uses all nineteen distinct odd-starting rotations of the GE
period 1101110 and the two E2 words 11110111000,11110110100. (The other GE
word is already a rotation.) Nineteen literal positive calibrations validate
the inverse formula. For the unchanged originals, the complete parameter
counts are 428,1339,2935, respectively, with zero necessary-congruence hits.
The corresponding maximum repetition/scale pairs are (11,10),(21,19),
(32,29). This is another 4,702 exact parameter pairs, not a search stopped
at these values by choice. The conclusion is only for this declared finite
primitive-word bank and these originals. Source-dependent primitive words
of unbounded length remain outside it. Using E2 as inverse words here is
not a proof of the separately required E2 exclusion.


## Source-dependent reflection repair

Choose u=n or u=n+2 and take every literal prefix w of the actual negative
orbit of -u. The second choice uses the odd-step identity
T(-x-2)=-T(x)-2. No such identity is assumed at even steps.
The [[theory/g2_divergence/L4741_negative_reflection_height_threshold/_proof|reflection proof]]
derives the source-height bound 2^L<n+u+3 for a base word of length L.
Repeating w, and then allowing a partial final copy and contracting base
words, yields complete finite domains from positivity and price.

The table lists the full partial-copy test. A hit would still need to realize
the same-odd-count suffix; none even passes the necessary ternary congruence.

| GE blocks | u | Max base length | (word,scale) tests | Congruence hits |
| --- | --- | --- | --- | --- |
| 12 | n | 75 | 2558 | 0 |
| 12 | n+2 | 75 | 17861 | 0 |
| 24 | n | 147 | 7032 | 0 |
| 24 | n+2 | 147 | 31447 | 0 |
| 36 | n | 222 | 20916 | 0 |
| 36 | n+2 | 222 | 51577 | 0 |

At the separate known unit instance, varying every center 1<=u<=1569 gives
no whole-copy candidate. The independent complete positive-source catalog
in [[theory/g2_divergence/L4741_negative_reflection_height_threshold/_index|L4741]]
sharpens this to exact minimum centers 2^61-1055 for whole copies and
2^58-1055 with a partial final copy. Both are attained and literally replayed.

An unrestricted center can encode any known earlier word by taking
u=-m modulo 2^L. This is representation after knowing the source; it gives
no independent selection rule. An original-conditioned selector that can
handle long nonperiodic words is still missing. These failures do not
exclude other negative centers, arbitrary inverse words or minimum-conditioned
arguments.
