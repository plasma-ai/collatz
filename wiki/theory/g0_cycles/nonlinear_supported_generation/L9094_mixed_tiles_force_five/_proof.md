---
name: theory/g0_cycles/nonlinear_supported_generation/L9094_mixed_tiles_force_five/_proof
desc: "Proof and exact scope of L9094."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9094_mixed_tiles_force_five/_proof

***

Suppose every source state avoids 5. Work modulo 5. A boundary
cannot have residue 3, since its next numerator $3n+1$ would be
zero. Thus its residue is 1, 2 or 4. For a tile of length $k$ and
exponent sum $a$, assign cost $9a-16k$.

The complete surviving transitions, with the least allowed $b$ in
each class modulo 4, are:

| Tile | Start | End | $b$ | Cost |
| --- | ---: | ---: | ---: | ---: |
| A | 1 | 2 | 1 | -5 |
| A | 1 | 1 | 2 | 4 |
| A | 1 | 4 | 4 | 22 |
| A | 4 | 1 | 1 | -5 |
| A | 4 | 4 | 3 | 13 |
| A | 4 | 2 | 4 | 22 |
| B | 2 | 4 | 3 | 10 |
| B | 2 | 2 | 4 | 19 |
| B | 2 | 1 | 5 | 28 |
| B | 4 | 1 | 2 | 1 |
| B | 4 | 4 | 4 | 19 |
| B | 4 | 2 | 5 | 28 |

The table is obtained by iterating $(3r+1)2^{-e}\pmod5$ through
each tile, rejecting a zero interior or endpoint, and rejecting
endpoint residue 3. For $A$, length is 2 and exponent sum is $b+2$;
for $B$, they are 5 and $b+7$. These formulas also give every listed
cost. Increasing $b$ by 4 leaves the residues unchanged and increases
the cost by 36.

Set $P(1)=0$, $P(2)=-5$, $P(4)=5$. Every row satisfies
$9a-16k\ge P(\mathrm{end})-P(\mathrm{start})$. Summing around
the actual source gives $9A\ge16K$.

A nontrivial positive ordinary unit cycle contains no 1, so all its
odd states are at least 3. Its exact product identity yields

$$
2^A=\prod_i(3+1/n_i)\le(10/3)^K.
$$

But $10^9<3^9 2^{16}$, so this contradicts $9A\ge16K$.
Therefore some actual source state is divisible by 5. Dividing a
boundary by 7 removes prime factors, and multiplying it by the already
paid prime 5 adds none outside the source support.

The bound $A/K<2$ alone is insufficient. The residue circuit
$1\xrightarrow{A_1}2\xrightarrow{B_3}4\xrightarrow{A_1}1$
has mean $16/9$. Its word $(2,1,3,1,1,2,3,2,1)$ is the rational
unit cycle whose numerator states, with common denominator 45853, are

$$
120533,101863,175721,71627,130367,218477,175321,71477,65071.
$$

Clearing gives an ordinary offset-45853 cycle avoiding 5. It is not
an ordinary unit source; its normalized minimum is less than 3.
The positive integer minimum and offset 1 are essential in the proof.
