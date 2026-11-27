---
name: theory/g2_divergence/L4883_paid_five_thirty_join/_proof
title: "The paid five/thirty join: proof"
desc: "Whole-prefix congruences and strict original-source payment for the guarded progression."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-10-28T01:00:00Z
---

# The paid five/thirty join: proof

***

For a T-parity word w of length L and weight s, with ones at
positions k_1<...<k_s, put C(w)=sum_i 3^(s-i)2^k_i. Its branch
is (3^s x+C(w))/2^L. Direct calculation gives

    u=11101, |u|=5, s(u)=4, C(u)=73,
    v=111110111001010110110110111100,
    |v|=30, s(v)=20, C(v)=8490712817.

Equating the two endpoints gives exactly

    3^16 m=2^25 n-74583201.                           (1)

The base n_0=26379591 has actual word u; the base m_0=20562591
has actual word v, and both endpoints are 66773342. All these
small computations are rechecked by the evidence entry point.

The original n word is fixed modulo 32. Integrality in (1) fixes
n modulo 3^16, because 2^25 is a ternary unit. Since 32 and 3^16
are coprime, their combined residue is n_0 modulo
32*3^16=1377495072. The base n_0 is the least positive representative,
so all positive solutions have n=n_0+1377495072k with k>=0.
Equation (1) then gives m=m_0+2^30 k. This preserves v's full
thirty-bit original parity residue. Consequently both endpoints
increase by 3^20 k=3486784401k and are actually equal.

The original price is exact:

    n-m=5817000+303753248k>0,   m>0.

Every n is divisible by three. Its odd inverse branch would require
(2n-1)/3 to be integral, which fails; the same holds for each doubling
ancestor. Hence the only ordinary ancestors of n itself are its
doublings and none is smaller. The new m joins the later state T^5(n).

If n were a least positive ordinary divergent H2 source, the positive
m<n would have the same future and would inherit divergence and H2
under finite shifts. This contradicts ordinary-source minimality.
No claim places an arbitrary hypothetical bad n in the guard.

## A larger full-prefix witness

The exact pair retained in evidence is

    n=21421738709505362514990782097729642291711249972730515777991758919031110311,
    m=16698002964032160315871844885121137023689895006056046545276969439995740831.

Their common endpoint is
54223776108435448866070417184878157050894101493474118063041639763797497977.
Both prescribed words are replayed directly, and every n-orbit value
through clock 241 is at least the original n. Thus the paid alternate
source is available while that displayed forward prefix has no descent.
The entire unused common suffix of a longer join is unnecessary for
the five/thirty certificate. No inverse-search success summary is used
as evidence, and misses by pruned searches are not exclusions.

## Sign and multiplier controls

The positive-sign odd inverse chain and the signed control differ:
five odd inverse steps from five give -17/81 for 3x+1 and 371/243
for 3x-1. The latter also has the exact positive cycle 5,7,10.
This theorem uses the displayed plus-sign carries and ordinary parity
congruences; it does not exclude that signed cycle. Projection maps
for 5x+1 preserve positive integers too and imply no convergence.
Original payment and eventual occurrence remain separate obligations.
