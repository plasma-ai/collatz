---
name: theory/g2_divergence/L4865_phase_limited_original_anchor_prices/_proof
title: "Original anchor prices on fixed expanding-phase histories — proof"
desc: "Complete argument, hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Original anchor prices on fixed expanding-phase histories — proof

***

## Convention and consumed input

T is the positive shortcut 3x+1 map. Fix a positive odd original n>=3,
h=(n-1)/2, X_t=T^(t+1)(n), Y_t=T^t(h), and
a_t=s_n(t+1)-s_h(t), where s counts odd steps. A rational with odd
denominator uses the parity of its reduced numerator. Each odd rational
step removes one factor of three from a pure ternary denominator; intervening
even steps terminate because a positive numerator has finite binary valuation.

[[theory/g2_divergence/L4859_half_source_paid_anchors/_index|L4859 supplies rational clearing and the initial anchor families]],
[[theory/g2_divergence/L4860_half_source_return_mergers/_index|L4860 supplies the actual paired return words]], and
[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|L4864 supplies the conditional original phase budget]].
All price conclusions here inherit its imported theorem and ineffective constants.
The plus-two departure below is an unconditional local identity.

## Complete plus-two departure

Let an actual pair satisfy

    X=3^b Y+2,  b>=3,  Y>0.

Put v2(Y)=2q+s with s in {0,1}. A pair of actual words 01/00, when
4 divides Y, maps this state to

    X'=3^(b+1)(Y/4)+2, Y'=Y/4.

Consequently exactly q such pairs occur. At their endpoint the exponent is
b+q and the new Y has valuation s. There are precisely two first exits:

* s=0: Y is odd, both letters are 1, and

      X'=3^(b+q)Y'+(7-3^(b+q))/2.                         (sigma)

* s=1: the actual words are 00/01, and

      X'=3^(b+q-1)Y'+(1-3^(b+q-1))/2.                     (tau)

Thus the entire 27Y+2 branch returns to the existing sigma/tau center
families, with exponents q+3 or q+2. The positive centers are respectively
(3^a-7)/(2*3^a) and (3^a-1)/(2*3^a). Their rational denominators clear after
exactly a odd steps, as in L4859. No parity choice or original replacement
occurs in this calculation. At n=31 the actual state (137,5) at clocks 9,8
is a simple sigma example; n=43 gives the other exit on its actual pair.


## Structured complete original prefixes

Use E=000111110, C=110, F=0101000, U_q=EC^qF. These are
input words; the output is always the actual same h and is never selected
independently.

Fix q>=29 and let U=U_q. For actual original n,h=(n-1)/2, consider the
complete input guard

    1^r 011000 U^k E C^u 111 1^s 001 1^v 0,             (P10)

where r>=2 and k,u,s,v>=0. The first reset gives X=Y-1, U returns
there, E gives X=Y+2, and C repeats that state. The next 111 is its
s=2 valuation exit (here s in the guard is a separate common-run parameter),
giving X=9Y+8. The actual shared 1^s0 takes this to X=9Y+4.
The following common 0 then common 1 gives X=9Y-1. Exactly v actual
1/0 steps followed by 0/1 give the plus center with exponent a=v+1.
Every output word is forced from the actual input guard and the same h.

The variable phases of (P10) are powers of the five fixed expanding words

    1, U, C, 1, 1.

The intervening words are fixed. L4864 therefore gives, uniformly in
all five parameters,

    r+k|U|+3u+s+v <= (1+epsilon)log2(n+1)+C_(q,epsilon).

In particular a<= (1+epsilon)log2(n+1)+C'. Taking epsilon=1/4 and using
log2(3/2)<3/5 proves M+1<=C''(n+1)^(3/4)+1/4. For all sufficiently
large original n this pays M<n. The initial run r, the number of repeated
return blocks k, the final C excursion u, the common run s, and the last
valuation v are all unrestricted. The number of ordinary odd runs grows
with k and u, so a bound for a fixed number of odd runs did not supply this result.

For the other departure replace the end of (P10), starting after 1^s,
by

    0001 (01)^v [1 or 00].                              (P11)

The fixed prefix through 0001 reaches X=27Y+2. Its variable expanding
phases are 1,U,C,1, so their total length has the same budget. Before
the final 01 loops,

    log2 Y <= [log2 3+epsilon log2(3/2)]log2(n+1)+O(1).

This follows from x+1<=(3/2)^(number of input ones)(n+1), including
the fixed connectors, and Y<X. Since v<=v2(Y)/2 and the exit exponent
is a=v+3 or v+2, the anchor bound has exponent

    (1/2)log2(3/2)[log2 3+epsilon log2(3/2)]<21/40

at epsilon=1/4. Thus these two anchors too are below their original for
all sufficiently large n, uniformly in r,k,u,s,v. No forward-floor premise
is needed for either payment result. The full source word is retained.

The constants depend on the fixed word U and the connectors, and remain
ineffective in this application. No assertion covers all small exceptions.
In particular an unspecified least bad original cannot be assumed to exceed
that threshold. Moving to a sufficiently large later iterate would change the
original against which the anchor is priced and does not remove this gap.
A fixed finite list of distinct U words, each repeated an arbitrary number
of times, is covered by the same argument. A growing number of changes
between those words, or an unbounded variable q within the repeated word,
has not been bounded. Payments alone do not force literal clearing zeros,
another return, divergence of h, or full-depth H2 of h.

## General centers within a fixed phase class

At any actual cut of the
same n,h, suppose a=s_x-s_h>0 and c=Y-X/3^a lies in (0,1). Reduce c to
denominator 3^d. Then d<=a; exactly d odd rational steps lead to its first
positive integer M, and

    M+1 <= (3/2)^d(c+1) < 2(3/2)^a.                    (P15)

This follows by the same exact denominator clearing and z+1 estimate used
in L4859. If the complete original input prefix through this cut belongs
to a fixed number of expanding phases with fixed connecting words, section
11 bounds its total length by (1+epsilon)log2(n+1)+O(1). Consequently
a<=s_x has the same bound, and (P15) pays M<n for sufficiently large
originals. A cut inside a repeated word adds only one of finitely many fixed
partial-word connectors, so is covered as well. This is a general-center
price within a restricted history class, with the same ineffective finite
exceptions. It is not a general-center invariant or a proof of M<=h.
There is no assertion that (P15) by itself is below n on every actual source.

## Controls and remaining obligations

At n=27,h=13, input/output clocks 46,45 have X=2308,Y=1,a=12
and c=529133/531441. Its rational word 10011101001100111011 clears
to M=7<h. The crude bound (3/2)^a(c+1)/(n+1)=530287/57344>9;
that bound alone does not certify payment for this particular original.

For 5x+1, n=5,h=2 at clocks 10,9 have X=83,Y=4,a=2 and
c=17/25. The rational word 11 clears to M=6>n. Positive clearing
therefore does not by itself supply source payment. For 3x-1 the positive
clearing step already fails in general; its cycle 5,7,10 is a control,
not a divergent counterexample. L4864 identifies the separate failure of
the positive fixed-point numerator in that control.

The universal ternary price M<n, and the stronger M<=h, remain open.
The statements here do not assume the least bad original is above an
ineffective threshold. They do not force clearing zeros, common futures,
renewal bounds, or transport of divergence and full H2. Each of those is
a separate obligation on the same original.
