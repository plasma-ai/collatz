---
name: theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_proof
desc: "A conjugated mixed-tick fold reconstructs a literal shorter rational cycle with all local factors retained. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_proof

***

The full source formula gives the participating coordinates

```text
S_1 =(8324+3396*sqrt(6))/5,
S_13=(2654+1091*sqrt(6))/5,
S_14=(3278+1327*sqrt(6))/5.
```

The actual paired tick at index 13 is mixed M/D and gives
S_14=(sqrt(6)/2)*S_13+1. Thus the fold can also be written
S_1+(1+sqrt(6)/2)*S_13+1 with its forcing retained. Its norm is
83592/5=2^3*3^5*43/5, so it is not a strict norm certificate.

The reduction can be checked without dropping any local factor. Let
epsilon=5+2*sqrt(6). The four exact stages are

```text
Gamma/18                 =(792+323*sqrt(6))/5,
(Gamma/18)/(3+sqrt(6))    =(146+59*sqrt(6))/5,
(Gamma/18)/(3+sqrt(6))/epsilon=(22+3*sqrt(6))/5 = B,
epsilon*sigma(B)          =(74+29*sqrt(6))/5 = T.
```

Their combined multiplier after conjugation is U. Its norm is 1/972 and
its inverse is 4806-1962*sqrt(6), so it is a unit of O with all powers
of two and three accounted for. Direct multiplication gives U*sigma(Gamma)=T.

The literal target is

```text
23/5 --1--> 37/5 --2--> 29/5 --2--> 23/5.
```

All numerators and the denominator are odd, so every indicated dyadic
valuation is exact. Its minimum is 23/5>3; the three phases are distinct.
The target's fine-clock phase 1 has paired states 74/5 and 29/5 and
half coordinate T. Direct replay checks all 17 source rotations and all
three target rotations with the corresponding clock anchor. The source's
17 odd phases are distinct. Hence the decrease is in original primitive
odd period, from 17 to 3.

There is a second full identity on the same source:

```text
Gamma_1=S_0+S_10-S_16=(-696-284*sqrt(6))/5,
U_1=-(2643+1079*sqrt(6))/6, N(U_1)=1/12,
U_1*sigma(Gamma_1)=(152+62*sqrt(6))/5.
```

It reconstructs the phase-1 coordinate of (19,31,49)/5; its norm class is
1/5, so that fold already is a strict norm certificate.

The conditional integrality consumer is general: if an ordinary source
supplies coordinates in O, any O-linear fold, O-offset, conjugation and
O-unit operation stays in O. If the output is separately proved to be a
half coordinate of one literal rational unit-forcing target, L2380 makes
that target ordinary. Its positive minimum, nontriviality and primitive
period bound still require proof. The displayed rational example proves
neither a uniform selector nor any such assertion for all ordinary sources.
