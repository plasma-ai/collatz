---
name: research/models_computation/source_arithmetic_tools/logarithms/real_tails
title: "Shifted real tails and the missing arithmetic margin"
desc: "Exact suffix identities and rational enclosures accompany the published lower-tail application; a uniform sourcewise upper margin remains open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Shifted real tails and the missing arithmetic margin

***

Let beta=128/243,
T(beta)=product_(m>=0)(1-beta^(2^m)) and
E(beta)=(1-(1-beta)T(beta))/(2beta). The published Theorem 4 of
A. Dubickas, *On the distance from a rational power to the nearest
integer*, Journal of Number Theory 117 (2006), 222-239,
[DOI 10.1016/j.jnt.2005.07.004](https://doi.org/10.1016/j.jnt.2005.07.004),
gives limsup absolute tail at least E(beta) for a non-ultimately-periodic
integer sequence with the required convergent tails. Its Lemma 7 concerns
gap words over {1,2}; larger gaps need the separate argument below.
This published lower theorem is an explicit external premise, not an
independently verified general theorem here.

## Applicability at one hypothetical positive original

Suppose qy_(i+1)=py_i+115e_i is an infinite GE history at one
ordinary positive y0, with binary e_i and y_i>=106. The difference
sequence s_i=e_i-e_(i-1) is bounded, so
U_i=sum_(k>=0)s_(i+k)beta^k converges absolutely.

The binary word cannot be ultimately periodic. Repetition of a
length-m word would give q^m y_next=p^m y+C with C>=0. With
D=p^m-q^m>0, integrality of every repeated endpoint forces
q^(mn) to divide the fixed positive integer D*y+C for every n.
This is impossible. This is the specific use of one ordinary positive
integer; the argument does not apply to changing finite lifts.
If s_i were ultimately periodic, boundedness of e_i would force
zero sum over its period, and e_i would also be ultimately periodic.

The nonzero differences alternate signs. Infinitely many gaps at
least three give |U_i|+beta^3|U_(i+3)|>=1 at their starts, hence
limsup |U_i|>=1/(1+beta^3)>E(beta). Otherwise the eventual gap
word has alphabet {1,2}. It is not ultimately periodic, and at each
nonzero position |U_i| is the alternating gap series E(v_j,beta).
The gap index j counts nonzero positions rather than ordinary time.
Lemma 7 applies to these shifted sums. A zero-starting tail has the
extra power of beta before the next nonzero position.

## Suffix convention and exact identity check

For a positive-gap word v, define
E(v,beta)=1-beta^(v_1)+beta^(v_1+v_2)-... and let v_k delete
exactly k gap letters. Then E(v,beta)=1-beta^(v_1)E(v_1,beta).
If w and v agree through letter k-1 and a_k,b_k are their first
k cumulative gaps, the exact identity is

```text
E(w,beta)-E(v,beta)
 =(-1)^k [beta^a_k E(w_k,beta)-beta^b_k E(v_k,beta)].
```

Using suffix k-1 in those positions is false. Let w be the limiting
word A_m, where A_0=2, A_1=211 and A_m=A_(m-1)A_(m-2)A_(m-2).
At v=w_1 and k=1, the residual of that alternative identity is

```text
J=(1+beta^2)E(w,beta)-(1+beta)E(w_1,beta),
-223672764593/10^13 < J < -223672764592/10^13.
```

The exact rational enclosure, and the enclosure of the corrected
identity's zero residual, are retained in
`evidence/assets/tail_suffix_certificate.json`. Eighty known gap
letters suffice: the remaining alternating tail lies between zero
and one, with its explicit signed beta power. The evidence recomputes
both intervals and checks 64 corrected first-difference identities.
This is a mathematical identity diagnostic; it asserts no independently
checked correction to a printed source.

With this suffix convention the odd-k prefix comparison uses w_k,v_k;
the even-k expansion uses w_k,v_(k+1). The usual sign argument then
uses beta E(w)<E(w_k) and 2beta E(w)<1. An index convention must be
fixed before transferring such comparisons to actual orbit time.

## What the source identity actually bounds

Define D_i=(1-beta)sum_(k>=0)e_(i+k)beta^k and xi=y0+D_0.
The unchanged-source recurrence gives exactly

```text
0<=D_i<=1,  xi>0,
xi*(p/q)^i-y_i=D_i,
U_i=D_i-e_(i-1).
```

Thus |U_i|<=1, which does not contradict E(beta)<1. Treating xi
as an arbitrary real number forgets its arithmetic coupling to the
original and every endpoint; no bounded algebraic degree or height
for xi follows from this representation. For the complementary tape
sigma_i=e_i+e_(i-1)-1 and V_i=sum sigma_(i+k)beta^k,

```text
(1-beta)V_i=(1+beta)U_i+2e_(i-1)-1.
```

This is another transformation of the same source, not an independent
source equation. The finite evidence checks 98502 source/endpoint
identities and 90312 shifted switch/complement identities over the
8190 histories. A zero extension is used only for finite algebra and
is never claimed to remain an ordinary integer history.

The published sharpness construction has a nonperiodic Thue--Morse
difference sequence with |U_i|<E(beta) at every positive shift while
its limsup equals E(beta). A pointwise strict upper bound would
therefore be insufficient. The missing arithmetic bridge is
limsup |U_i|<E(beta), for example an eventual ceiling
E(beta)-eta(y0) with a fixed eta(y0)>0 at the unchanged source.

Even a non-eventual ceiling fails on finite native prefixes. Among the
8190 histories, 6841 have a switch tail forced above E(beta) under
every binary continuation. The root clock 38288915 has word 0111,
whose switch tail is at least 1-beta^3=12251755/14348907>E(beta).
This does not refute a source-dependent eventual ceiling.

The product enclosure uses the first seven factors of T and bounds
the omitted factors by the sum beta^128/(1-beta^128). In particular
the comparison with 1/(1+beta^3)=14348907/16446059 is exact.
No bounded-rank logarithmic argument here supplies the missing
uniform asymptotic margin.
