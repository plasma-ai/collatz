---
name: theory/models_computation/L5119_unit_logarithmic_rebate_counterexample/_proof
title: "An exact compressed prefix certificate"
desc: "Source integrality, literal odd runs, no descent, and an integer comparison proving the failed rebate."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:13:18Z
---

# An exact compressed prefix certificate

***

Set ell=8070834229377395536533778982871517971173097239562791250182988252
and h=3+36ell, with h as in the claim. Since h=3 mod18,
680*2^h-13=0 mod27. Hence N=(680*2^h-13)/9 is a positive
integer divisible by three. It is 3 modulo 8.

The first OOE gives (9N+5)/8=85*2^h-1, whose following odd run
has exactly h steps. Its resulting even value is 85*3^h-1,
and the next E gives m=(85*3^h-1)/2. Since h=3 mod4, m=3 mod8,
so another OOE is legal and gives

    y=(9m+5)/8, y+1=17*(5*3^(h+2)+1)/16.

The exact retained modular certificate is

    (5*3^(h+2)+1) mod 2^225 = 2^224.

Thus v2(y+1)=220 and the next 220 odd steps are legal. The full
odd count is H=h+224. The first OOE increases the source after
its terminal halving, as (9n+5)/8>n. All intervening odd steps
increase positive inputs. The O^h E segment has slope
3^h/2^(h+1)>1 and positive offset. Therefore every state of the
claimed prefix is at least N, which is greater than one.

Finally the finite integer comparison

    9*2^224 > 680*(h+225)

implies, after multiplying by 2^h and using 9N=680*2^h-13,

    2^(h+224) > N*(h+225)=N*(H+1).

Taking base-two logarithms proves the claimed strict inequality.
The evidence recomputes both finite comparisons by exact modular
exponentiation and integer arithmetic. It also verifies every
literal step for h=3,39,75,111 to calibrate the compressed formulas.
The enormous positive integer is specified exactly by its formula;
the universal identities justify omitting its full expansion.
