---
name: research/models_computation/source_arithmetic_tools/logarithms/two_log_9s_plus7
title: "An explicit bound for the valuation of 9^s+7"
desc: "Bugeaud--Laurent Theorem 3 applies to the fixed independent rational units 9 and -7, with all two-adic parameters and its logarithmic-square cutoff retained."
tags: []
sources: []
created: 2026-10-29T04:29:51Z
updated: 2026-12-04T03:27:45Z
---

# An explicit bound for the valuation of 9^s+7

***

Standing: author-derived specialization of a published theorem. The general
theorem is an external premise, not independently verified here. All logarithms
in this page are natural. The source is Bugeaud--Laurent, *Minoration effective
de la distance p-adique entre puissances de nombres algebriques*, J. Number
Theory 61 (1996), 311--342, Theorem3; in the author copy that the library
card records reading, the setting is on pages2--3 and the theorem on page4.
Its library home is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|the statement of Theorem3 as the library records it, used here as an external premise]].

For any integer s>=1 set alpha1=9, alpha2=-7, b1=s, b2=1 and p=2. Both
rational algebraic numbers are units congruent to1 modulo8, so they are
principal units. The field parameters are e=f=D=1, and g=1 is the least
exponent making both principal. The auxiliary t in the underlying general
theorem is1, since 2^(t-1)<=1<2^t. Its p=2 contribution is included in the
explicit factor48 below. Admissible height parameters are log A1=log9 and
log A2=log7, both greater than log2.

Multiplicative independence follows from prime valuations at3 and7:
9^u(-7)^v=1 forces u=v=0. The form 9^s+7 is positive and nonzero. The theorem
requires neither positive real alpha_i nor an asymptotically large exponent.
There is no dependent exception for this fixed pair.

Put

    b'=s/log7+1/log9,
    C=48 log9 log7/(log2)^4.

The published conclusion specializes to

    v2(9^s+7)<=C max{log b'+log(log2)+0.4,10}^2.         (1)

The omitted third entry10log2 of the maximum is less than10. The rational
constant bounds are

    889.071368651350 < C < 889.071368651351.

The constant branch ends at

    s*=log7*(exp(9.6)/log2-1/log9),
    41449.096579354153 < s* < 41449.096579354154.

Thus for positive odd s<=41449 the integer bound from (1) is88907, and for
odd s>=41451 the logarithmic branch applies. The max formula itself is valid
for every s>=1. This gives O((log s)^2), not an asserted O(log s) bound.

These enclosures can be certified using only rational arithmetic. For x>1,
z=(x-1)/(x+1), truncate

    log x=2 sum_(j>=0) z^(2j+1)/(2j+1)

at j=199 and bound the positive tail by
2z^401/[401(1-z^2)]. Use x=2,3,7 and log9=2log3. For exp(48/5), sum terms
j=0,...,200; its remaining positive tail is at most
[(48/5)^201/201!]/[1-(48/5)/202]. Interval substitution in the displayed
formulas gives the bounds above and 88907<100C<88908.

An alternative with positive units is alpha1=81, alpha2=49, with the same
exponents s,1. Its height product is four times larger and its b' is half as
large. Since

    (9^s+7)(9^s-7)=81^s-49,
    v2(9^s-7)=1,

it gives

    v2(9^s+7)<=4C max{log(b'/2)+log(log2)+0.4,10}^2-1.

Both applications retain the same source and exponent. Neither supplies the
separate original-source/donor or all-input payment of a native re-entry
consumer. The general source-sensitive work remains described in [[research/models_computation/source_arithmetic_tools/logarithms/_index|the complete arithmetic sketch]].

The rational constants and the same-exponent factorization are rechecked by
`uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/logarithms/evidence/main.py --part source_constants`
from the repository root. This checks the displayed specialization algebra
and its enclosures, not the proof of the published general theorem.
