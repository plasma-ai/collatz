---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/supplier_controls
desc: "Exact minimum certificates, smooth-core separation and original-source first-exit guards delimit the missing universal return supplier."
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/supplier_controls

These are author-recorded proofs with finite executable components. They
delimit particular proposed suppliers; they do not exclude all arithmetic
selection rules. The complete exact input domains and witnesses are in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|the local evidence]].
All rational rows are evaluated at their original denominator. Their integer
numerators are offsets, not unit-integer counterexamples.

## Complete minimum certificate at denominator 551

For odd q, write the rational shortcut map on numerators as
T_q(n)=n/2 when n is even and (3n+q)/2 otherwise. For every integer
start s in 1 through 165300 with q=551, iterate until a value below s, a return to s, or a repeated value is reached. Every start resolves;
the largest step count is 142 and the greatest visited numerator is
1154117014. The exact list of cycles whose minimum is in that range is

| Minimum numerator | Primitive length | Odd count | gcd(minimum,551) |
| --- | --- | --- | --- |
| 19 | 5 | 1 | 19 |
| 37 | 44 | 20 | 1 |
| 59 | 44 | 20 | 1 |
| 101 | 22 | 10 | 1 |
| 145 | 11 | 5 | 29 |
| 209 | 17 | 9 | 19 |
| 551 | 2 | 1 | 551 |
| 72409 | 65 | 41 | 19 |
| 120665 | 65 | 41 | 1 |
| 132977 | 65 | 41 | 1 |
| 134045 | 65 | 41 | 19 |
| 141305 | 65 | 41 | 1 |
| 146489 | 65 | 41 | 1 |
| 151345 | 65 | 41 | 1 |

This is a certificate without a period bound. A positive cycle of reduced
denominator 551 and smaller minimum would have a minimum numerator s in
the checked interval. From that s it could neither fall below s nor enter
a different cycle. It must therefore be among the listed returns. The
gcd column excludes cycles with a smaller reduced denominator. Consequently
the least positive-excess minimum at reduced denominator exactly 551 is
120665/551.

The same list proves that every positive cycle of ratio k/p=41/65 whose
reduced denominator divides 551 has minimum at least 72409/551. A smaller
such minimum lifts to an integer numerator below 72409 at offset 551 and
would be listed. This includes all possible periods, not only length 65.

There is a least whole maximum among that ratio and denominator-divisor
class: its nonempty set of maxima is a subset of the positive multiples of
1/551. A denominator-blind, ratio-preserving maximum-descent supplier that
purports to apply above a minimum threshold at most 72409/551 fails on an
extremal cycle in this class. This obstruction still applies when a smooth
chart denominator permits numerator content to cancel a factor of 551.
It does not cover every threshold or a rule specific to original ordinary
unit integers. The cycle minimizing the minimum need not minimize the maximum.

## All signed smooth exponents at once

At a fixed negative integer center v, a smooth positive slope taking n/q
to m/q exists if and only if

    core_6(n-v*q)=core_6(m-v*q),

where core_6 removes all powers of two and three. This follows by writing
the slope as (m-v*q)/(n-v*q). Equality is necessary and sufficient for
that ratio to have no prime support outside two and three; the exponents
may have either sign.

The fifteen phases tested are

    -1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34.

For the seven offset-551 cycles with minima

    120665,132977,141305,146489,151345,199345,212665,

there is no pair of rows in different cycles with equal core at any listed
phase. Each cycle has primitive type (65,41). This rules out links between
those particular cycles at those centers for every signed smooth exponent,
clock difference and winding. It is not a theorem about unlisted cycles or
centers. The prime-content returns of
[[theory/models_computation/L8422_prime_content_maximum_returns/_index|L8422]]
lie outside this smooth-slope condition and connect two of the listed cycles.

The putative positive type (84,53) fails even before a pair test:
2^84-3^53<0, so a word with positive carry has a negative fixed point.
The positive type (149,94) has determinant divisible by 30809. A complete
offset-30809 census through 12323600=400*30809 finds seven cycles of that
type, with minimum numerators

    5034919,5751719,7553447,7611943,8339879,8667559,11748839.

The other cycles in the checked range have minima 217 and 30809, and
types (1450,708) and (2,1). Every start resolves within 3143 transitions.
The same fifteen-center core test separates the seven type-(149,94)
cycles. The least positive-excess minimum in this class is
5034919/30809, below 120665/551. These two finite denominator families
do not establish an obstruction above every proposed threshold.

## Where an ordinary first-exit guard separates a rational control

The word R=111100111111011011010000 has twenty-four first-disagreement
prefixes. An ordinary nonterminal minimum is at least eleven: each odd
candidate 3,5,7,9 has an explicit smaller positive iterate, while an even
minimum is impossible. Intersect that lower bound with each prefix's affine
minimum inequalities and original physical residue. Four prefixes are excluded:

| Prefix | Unit residue and modulus | Upper bound on minimum | Offset-551 residue |
| --- | --- | --- | --- |
| 0 | 0 mod 2 | 0 | 0 |
| 10 | 1 mod 4 | 1 | 3 |
| 1111000 | 15 mod 128 | 65/47 | 73 |
| 11110010 | 79 mod 256 | 259/13 | 9 |

The last is specifically an ordinary-unit exclusion: [11,259/13]
contains no value congruent to 79 modulo 256, whereas 6153/551 lies
in that interval and follows the same prefix at offset 551. It is a
finite-prefix example, not a periodic source. The twenty other classes
have no contracting homogeneous prefix and no finite upper minimum bound;
they have arbitrarily large ordinary realizations. Offset 551 has
twenty-one locally surviving classes.

Longer prefixes may acquire new caps. The interval test alone cannot show
that a universal selection rule needs any specified lookahead. It leaves
twenty compatible-return or arithmetic-exclusion obligations. The complete
R word can be handled by the expanding-chart return in
[[theory/models_computation/L8424_expanding_negative_one_returns/_index|L8424]],
without settling all its first-exit classes.

## Run count does not yet give induction

The complete rational one-block controls

    01011 -> 11100,
    1110110110100 -> 0111111100010,
    1010000001101 -> 0001110110000

reduce the numbers of cyclic runs of ones from 2 to 1, 4 to 2, and 3 to 2.
For the short -4 A/B language the decrease is the number of B blocks;
for the native -17 N/P language it is twice the number of P blocks.
Counting the displayed words, including the cyclic last-to-first join,
proves these assertions. No theorem places every output back into an
accepted source language. Thus decreasing run count on those examples
does not yet furnish an iteratable reduction for arbitrary unit sources.

## Standing and remaining input

All conclusions have their stated finite or conditional scope and remain
author-recorded. The evidence driver recomputes the complete censuses and
all pair comparisons, failing on an unresolved orbit rather than treating
a resource limit as exclusion. The written minimum argument connects the
finite certificate to arbitrary periods. No independent review is asserted.
The missing input is a compatible source-dependent selection of content,
phase and returns on every hypothetical extremal ordinary unit cycle.
