---
name: theory/g0_cycles/shifted_gcd/L2770_first_crossing_maximum_descent/_refutation
title: "First-crossing maximum descent fails on ordinary paths"
desc: "Author-recorded refutation of L2770."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# First-crossing maximum descent fails on ordinary paths

***

The asset `first_crossing_expansion.json` contains one positive ordinary
input at S(5,8048) and both complete 2281-row exponent words. The input
has 3589 binary digits. Both paths are coprime to five, and their physical
numerators 14u-5 are odd and greater than five at every row. The separate
replay reconstructs every value and exact valuation directly from those words.

The only strict raw crossings are at rows zero and 2281, respectively
S(5,8048) and S(5,11356). The ratio of final to initial maximum in the
U coordinates is greater than 10^7. The physical maximum ratio is even
larger, since x>y>5/14 implies (14x-5)/(14y-5)>x/y.

The construction takes a 76-row entry into S(1,-56), two hundred copies
of its eleven-row expanding return, and a five-row exit. Its complete
dyadic domain has 3592 bits. The asset, not a cached count, is the witness;
its full pair words and ordinary input suffice to reproduce every assertion.

No closing equality is asserted. The witness passes through the bounded
component excluded by L2767. Thus it refutes the stated finite-path rank
but not a rank used only after that component is absorbed for bounded pairs.
The guarded whole-return question remains open.
