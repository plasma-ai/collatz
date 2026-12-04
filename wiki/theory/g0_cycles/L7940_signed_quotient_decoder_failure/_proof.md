---
name: theory/g0_cycles/L7940_signed_quotient_decoder_failure/_proof
desc: "All signed source quotient residues can miss an inhabited half cell, while dyadic corrections repair the two controls."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:58:29Z
---

# theory/g0_cycles/L7940_signed_quotient_decoder_failure/_proof

***

For the first word, t=7,a=12,D=1909,M=6283 and
rho(e)=26809561=M*4267. Its complete cyclic quotient list is

    (4267,7355,11987,18935,29357,22495,34697,
     6625,2723,5039,8513,3431,6101,5053).

All 462 positive half words are ordinary at native forcing 1909;
their numerators occupy 418 residues modulo D. None of the 28 signed
quotient residues occurs. At k=1, phase 2 and sign -1, the word
(1,4,1,1,1,2,2) has rho=8479=-2*11987+17D. Its native values are
(8479,13673,2683,4979,8423,13589,10669), while its unit denominator
is 1909 and its unit residue is 843.

For the second word, t=9,a=15,D=13085,M=52451 and
rho(e)=2431366105=M*46355. Its quotient list is

    (46355,76075,120655,187525,143915,222415,340165,258395,
     394135,597745,112895,175885,135185,26165,22895,40885,
     33935,57445).

There are 3003 positive half words, occupying 2749 residues; 504
are ordinary at native forcing 2617. None of the 36 signed quotient
residues occurs. Every phase and sign still fails for k=1,2,3.
At k=4, phase 9 and sign +1, the word (2,1,2,1,1,1,2,3,2)
has rho=51125=16*597745-727D. Its native values are
(10225,8323,13793,10999,17807,28019,43337,33157,12761),
with unit denominator 2617 and unit residue 11870.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]] lists all positive compositions, computes their
exact numerator residues and tests every signed cyclic phase in
each indicated scale. It reconstructs both ordinary native sources
and their integer unit-scale U modes. Their minimum unit-scale values
are 2723/1909 and 4579/2617, both greater than one. All native
target equations, valuations, canonical bounds, upper carries and
primitive rank decreases (14,24)->(7,12) and (18,30)->(9,15)
are checked. These finite exhaustive calculations establish the
two counterexamples and repairs without an unbounded search.

For an ordinary unit source rho(rot_i e)=DM*x_i, so Q_i=D*x_i.
Thus s*2^k Q_i+D*Z=D*Z for every phase, sign and k. Unrestricted
translations add no residue condition. This does not rule out an
operation using the integer magnitudes and both exact source returns.
The identity rho(vv)=M*rho(v) on targets likewise gives no obstruction
to such a source-conditioned operation.
