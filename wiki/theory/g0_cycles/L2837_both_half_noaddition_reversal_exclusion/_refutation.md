---
name: theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_refutation
desc: "No additions in both inverse half-word recursions do not exclude an ordinary sum-closed reversal."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_refutation

[[theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_index|..]]

***

Take $d=7,t=17,a=27,h=1$ and

$$
e=(2,2,1,2,1,1,4,1,4,1,1,2,2,1,1,1,1),
$$

$$
f=(2,1,2,1,1,1,1,2,1,3,3,2,1,2,1,1,1).
$$

The exact ordinary paths have starts $(x,y)=(3175,1615)$ and
endpoints $(X,Y)=(1613,3179)$. Direct forward valuations, recorded
in the exact evidence, check every letter and every positive odd value.
All 34 initial values are distinct and greater than one, the concatenated
word has no shorter cyclic period, and its half-height is nonconstant.
Both starts are the canonical residues, and every inverse insertion
in each selected half has addition zero. Nevertheless

$$
S_0=S_t=6405,\qquad U_0=-55,\quad U_t=47,\quad\delta=2.
$$

This proves the refutation. There is no least-cycle premise and the
endpoints do not exchange, so this is not a commissioned source.

For a precise phase comparison, $D=5077565,M=263357891$ and
$F=4645971975$, so $F/D=915$ is integral even at unit forcing.
The terminal reversal intervals and endpoint residues are

$$
I_1=\left(915/4,124725070003/536870912\right),
\quad R_1=221383367\pmod{258280326},
$$

$$
I_7=\left(6405/4,873075490021/536870912\right),
\quad R_7=1613\pmod{258280326}.
$$

There are respectively zero and one endpoint residues in these strict
intervals. Although both inverse recursions have no additions,
$7R_1=1613+6\cdot258280326$. Multiplying a terminal residue by the
forcing can wrap around its modulus independently of the inverse
prefix additions. A repair must control that phase or impose stronger
whole-word conditions. The all-cyclic-cut condition in
[[theory/g0_cycles/L2839_cyclic_noaddition_characterization/_index|L2839]]
excludes this changed-forcing witness, but its unit exclusion remains open.
