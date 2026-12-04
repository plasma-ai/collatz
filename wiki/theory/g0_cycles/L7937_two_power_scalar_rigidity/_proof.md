---
name: theory/g0_cycles/L7937_two_power_scalar_rigidity/_proof
desc: "A nonconstant height set permits a nondyadic two-power dilation only at heights zero and one."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:58:29Z
---

# theory/g0_cycles/L7937_two_power_scalar_rigidity/_proof

***

Write b=2^s k with k odd. If k=1, the right side has valuation s
at every positive h, so its smaller exponent is s. At h=0 it is
2^(s+1), whose only representation by two powers is 2^s+2^s.
Thus q,r>=s; division by 2^s preserves all literal edge equations.

Suppose k>1. For h>0, valuation forces the two exponents to be
different. After removing 2^s the equation is

    k(1+2^h)=1+2^j, j>h.

Hence k-1=2^h(2^(j-h)-k) and nu_2(k-1)=h. All positive heights
must therefore be the same h. Since H is nonconstant it also
contains zero. At height zero the two exponents again differ
(k is odd and greater than one), giving k=1+2^l for l>=1.
The valuation just obtained forces l=h. Consequently

    (1+2^h)^2=1+2^j,
    2^(h+1)(1+2^(h-1))=2^j.

For h>=2 the last parenthesis is odd and greater than one, so it
cannot be a power of two. Thus h=1 and k=3. The exceptional case
is realized by 3(1+1)=2+4 and 3(1+2)=1+8; dyadic multiples
give every s>=0. Dyadic b works at every height.

Applied to a returned sum with forcing d(1+2^H_i), the lemma
shows that a nonconstant height set with maximum at least two
admits no new conservative split by scalar dilation. It says
nothing about phase-dependent or nonlinear changes of the sum.
