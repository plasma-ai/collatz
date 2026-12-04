---
name: theory/models_computation/L9725_terminal_congruence_density/_proof
title: "Proof of terminal congruence density"
desc: "A finite native prefix fixes the dyadic cylinder, and seven terminal representatives solve all remaining logarithmic compatibility classes."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-12-04T04:12:38Z
---

# Proof of terminal congruence density

***

The full proof is the section below.
It follows a finite actual native prefix until the required dyadic
precision is consumed, then uses z=(c*2^J-C')/3^t. The seven explicit
terminal values c=1,5,7,13,17,25,29 cover the six nonzero logarithmic
compatibility classes at 13 and the remaining zero class. Primitive-root
lifting at powers of three gives an infinite exponent progression.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/construction|The finite-congruence construction]] keeps the tests and the remaining scope.

No convergence premise is used in choosing the prefix: every positive
odd input has another native step, including 1, and its even count
increases by at least one. Taking the parameter large makes the finite
prefix positive and preserves its exact valuations. The finite tail
from the selected c to 1 is displayed explicitly in the table below.
The linked evidence checks the entire representative table and eighteen
finite congruence examples; the general conclusion rests on the stated
lifting argument, not those examples.

## Proof

More generally, fix any s>=1, odd b>0 and the entry y=2^s z+b.
For arbitrary finite congruences on z modulo 2^a, 3^h and 13, there
are arbitrarily large positive integer z in those classes for which y
reaches one. This statement does not assert a height bound for arbitrary
classes. The explicit family in sections 1-2 of the proof of L9724 supplies height bounds on
its own cylinders.

Choose a positive z in the required classes and follow its target for a
finite prefix V, until its even sum B is at least a+s and its length is
at least two. Let t=|V|+1. The unhalved production after V is

    (3^t 2^s z+C_raw)/2^B.

Its rational zero z_*=-C_raw/(3^t 2^s) has the same residue as z
modulo 2^a. Indeed its difference from the chosen z has valuation at
least B+1-s. In particular C_raw is divisible by 2^s; put
C'=C_raw/2^s. For any fixed odd c coprime to three, the family

    z=(c*2^J-C')/3^t

has the same finite native target prefix and the same source two-adic
guard for all sufficiently large J. Taking J large also makes every
nonterminal label in this finite prefix greater than one. The next native exponent is
J+s-B, giving target endpoint c.

The remaining congruences are c*2^J=R at 3^(t+h) and at 13,
where R=C'+3^t r and r specifies the desired odd guards. R is a unit
at three. If R is nonzero at 13, the only obstruction is the difference
between its base-two logarithms modulo 13 and modulo nine, reduced
modulo six. It is removed by one of the following terminal values:

| Difference class | c | Native path from c to one |
|---|---|---|
| 0 | 1 | already terminal |
| 1 | 7 | 1,1,2,3,4 |
| 2 | 25 | 2,1,3,1,2,3,4 |
| 3 | 29 | 3,1,2,3,4 |
| 4 | 5 | 4 |
| 5 | 17 | 2,3,4 |

If R=0 modulo 13 use c=13, whose native tail is 3,4; no logarithm
condition at 13 remains. The logarithm at three then supplies the
progression. These statements use only the elementary order of two
modulo 3^m and the finite power table modulo 13. The former follows
from v3(4^u-1)=1+v3(u), proved by the binomial expansion and induction.
No unproved dynamical theorem enters the construction.
