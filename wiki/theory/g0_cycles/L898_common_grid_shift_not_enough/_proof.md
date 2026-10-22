---
name: theory/g0_cycles/L898_common_grid_shift_not_enough/_proof
desc: |
  Four explicit half-word pairs cover every relevant common grid
  phase. Their positive contributions alone exceed the proposed
  unit bound, with all hypergeometric weights retained.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# theory/g0_cycles/L898_common_grid_shift_not_enough/_proof

***

Use the notation of the [[theory/g0_cycles/L898_common_grid_shift_not_enough/_index|claim]].
For an actual pair `(u,v)` in fiber `j`, write its located residues
as `x,y`. It belongs to the same width-`n` shifted cell exactly when

\[
 \left\lfloor\frac{(x-t)\bmod U}{n}\right\rfloor
 =\left\lfloor\frac{(y-t)\bmod U}{n}\right\rfloor.         \tag{1}
\]

This event depends only on `t mod n`, since adding `n` to `t`
cyclically relabels the cells. All integer shifts are therefore
covered by the `n` listed phases.

Each matching ordered pair contributes exactly `D/(N n)` to the
full mixture. Indeed its conditional probability is
`1/[binom(15,j)binom(15,18-j)]` and multiplication by the literal
hypergeometric weight cancels this denominator. In the central fiber
the contribution is `D/(5005^2 n)`. Every other contribution is
nonnegative.

The following words are in composition order, with the first bit at
position zero. The residues in the last columns are computed by

\[
 x=3^{18-j}\bigl(2S(u)-3(2^{15}-3^j)\bigr)\bmod D,
 \quad
 y=-2^{15}\bigl(2S(v)-3(2^{15}-3^{18-j})\bigr)\bmod D.    \tag{2}
\]

| Pair | j | u | v | S(u) | S(v) | x | y |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: |
| a | 9 | 011111110100100 | 110011100110110 | 42694 | 79079 | 221714504 | 221714506 |
| b | 10 | 111111101001001 | 100111001101100 | 80425 | 36259 | 199983103 | 199983104 |
| c | 9 | 101101110001011 | 011101001010111 | 96949 | 161686 | 298552829 | 298552834 |
| d | 9 | 001111111010010 | 011001110011011 | 85388 | 158158 | 529763838 | 529763842 |

For width four the contributions of pairs `a,b` at phases
`t=0,1,2,3` are respectively

\[
 (1,0,0,1),\qquad(0,1,1,1).
\]

Their sum is `(1,1,1,2)`. Hence for every shift,

\[
 Q_4(t)\ge\frac{D}{4N}
   =\frac{19609181}{9884940}>1.                          \tag{3}
\]

For the central fiber use pairs `a,c,d` and width sixteen.
Their sum of indicators in (1), in order `t=0,...,15`, is

\[
 (1,1,1,3,3,3,3,3,3,2,2,3,3,3,2,1).
\]

Every phase is covered. Consequently

\[
 Q_{c,16}(t)\ge\frac{D}{16\cdot5005^2}
   =\frac{19609181}{11451440}>1.                         \tag{4}
\]

The displayed words verify their own weights and carries by the
defining sum. In particular neither local conductor term in (2)
has been removed. The integer inequalities `7K>4A` and
`2*3^K<=2^A` give the required positive deep strip. Since a common
translation on `Z/U Z` is a bijection, it leaves `x=y` unchanged;
padding was done only after the original reduction modulo `D`.

Every listed pair has `x!=y`, so these witnesses are coarse
near-coincidences, not closing words.

This proves the lower bounds without asserting that the listed
pairs exhaust the coarse overlap. It makes no assertion about an
unbounded family or an optimal polynomial bound.
