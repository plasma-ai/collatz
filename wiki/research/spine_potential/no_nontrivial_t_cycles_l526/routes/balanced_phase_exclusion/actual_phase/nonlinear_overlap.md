---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap
desc: |
  Monotone nonlinear capacities for located half-word overlap, with
  an exact dyadic plateau showing why strict scale contraction fails.
  Discrete addresses remain available for an adaptive packet supplier.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap

***

**Standing.** Author argument and finite witnesses by Plasma AI,
tier 0. This tests a replacement for the failed signed monotonicity in
[[theory/g0_cycles/L897_located_overlap_not_monotone/_index|L897]].
It does not prove the quantitative actual-phase estimate.

## A real gain from orientation disagreement

Use the located half-laws, conductor, weights and common partitions in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/located_packets|the
packet argument]]. Write `l_{j,I}` and `r_{j,I}` for the numbers of
left and right half-words at node `(j,I)`, before normalization. Define

\[
 C(P)=\sum_{j,I}\sqrt{l_{j,I}r_{j,I}},\qquad
 Z(P)=\sum_{j,I}\min(l_{j,I},r_{j,I}).                    \tag{1}
\]

Both are nonincreasing under refinement. The assertion for `Z` is
the inequality `sum min(l_c,r_c)<=min(sum l_c,sum r_c)`.
For `C`, suppose a paired parent has counts `l,r>0` and conditional
child vectors `a_c=l_c/l`, `b_c=r_c/r`. Its exact decrement is

\[
 \sqrt{lr}-\sum_c\sqrt{l_cr_c}
 =\frac{\sqrt{lr}}2\sum_c(\sqrt{a_c}-\sqrt{b_c})^2.        \tag{2}
\]

Indeed both conditional vectors sum to one. This proves a strict gain
whenever they disagree, using their matched **addresses**, even if their
unordered lists of branching probabilities agree. It does not imply a
uniform gain. Equal conditional vectors, including equal singleton
branches, give zero decrement.

For the even positive deep strip with `A=2a>=6`, the half carry
values are distinct modulo `D`. Here is the needed argument rather
than an assumption about atoms. For fixed half weight `j`, two words
with the same carry modulo `2^a` have the same integer
`-3^(-j)S(w) mod 2^a` as their starting residue. Successive parity
decisions recover the word from that residue, so the words coincide.
Also

\[
 0\le S(w)\le 2^{a-j}(3^j-2^j)\le3^a-2^a
             <2^{2a-1}\le D.                            \tag{3}
\]

The first maximum puts every one at the right end: exchanging an
adjacent `10` for `01` increases the carry. The final strict inequality
holds for `a>=3`, since `(3/4)^a<1/2` there. The maps `2`, `3`,
and their powers are units modulo `D`. Thus each located half-law
also has at most one word at a singleton residue.

Consequently at singleton resolution both capacities in (1) equal
the total count `H(A,K)`. At the root,

\[
 C(P_0)=\sum_j\sqrt{\binom aj\binom a{K-j}}
       \le\sqrt{(a+1)\binom AK}.                         \tag{4}
\]

The inequality is Cauchy--Schwarz and Vandermonde. It is much too
large for the desired bound `D H/binom(A,K)<=poly(A+K)2^(eta A)`.
The exact nonnegative decrement (2) is useful local information;
telescoping it without a further arithmetic lower bound is just an
identity, not a quantitative supplier. Outside the stated strip the
terminal claim needs an atom-multiplicity bound and is not assumed.

## Exact plateau on the positive deep strip

Take `(A,K)=(28,17)`, `a=14`,

\[
 D=139295293,\quad U=2^{28},\quad N=\binom{28}{17}=21474180.
\]

For the common dyadic partition of `{0,...,U-1}`, levels `s=24,25,26`
have precisely two paired nodes across **all** valid fibers, each
containing one atom of each law. The exact atom data are:

| j | u | S(u) | x | v | S(v) | y |
| ---: | --- | ---: | ---: | --- | ---: | ---: |
| 6 | 00111001010010 | 8836 | 104054063 | 10111100111111 | 418829 | 104054060 |
| 7 | 10011100101001 | 18401 | 76051218 | 01011110011111 | 273758 | 76051216 |

Bits are in composition order. The actual centered representatives
`x,y` are exactly those of the packet argument, including both local
conductor offsets. At level 26 the two common intervals are

\[
 [104054060,104054064),\qquad[76051216,76051220).
\]

The pairs share ancestors at levels 24 and 25. At level 27, intervals
have length two, and each pair separates. There are no other paired
nodes at any of these four levels, as checked by complete half-word
enumeration. It follows that

\[
 C_{24}=Z_{24}=C_{25}=Z_{25}=C_{26}=Z_{26}=2,\qquad
 C_{27}=Z_{27}=0.                                       \tag{5}
\]

Meanwhile the signed-overlap normalization from the packet page gives

\[
 Q_{24}=\frac{D}{8N},\quad Q_{25}=\frac{D}{4N},\quad
 Q_{26}=\frac{D}{2N},\quad Q_{27}=0.                     \tag{6}
\]

The denominator in (6) reflects two products of singleton counts,
not a dropped fiber weight. Thus `Q` grows fourfold over the plateau,
while both nonlinear capacities stay fixed. In a one-bit packet at
levels 24 or 25, neither branch is flat for `L<2`, and neither is
separated. All the overlap weight is exceptional.

The same second pair also witnesses a plateau for partitions with
endpoints `floor(iD/2^s)`: at levels 23, 24, 25 it is the only paired
node, with interval lengths 16, 8, 4 respectively; it separates at
level 26. This comparison is an additional finite check, not an
identification of the two partition systems.

## Post-mortem and next test

Replacing signed normalized overlap by `C` or `Z` fixes monotonicity.
It does not supply strict contraction per scale: genuine distinct
atoms can have a long common address. The finite plateau refutes that
stronger universal supplier, not an eventual or averaged estimate.
It also identifies what to retain: actual child addresses and the
length of an unresolved common prefix.

Choosing one different common grid origin is not a universal repair.
[[theory/g0_cycles/L898_common_grid_shift_not_enough/_index|L898]]
gives a positive deep-strip cell where two explicit actual word pairs
force `Q>1` at width four for **every** common grid shift. Three
explicit central-fiber pairs give the same failure at width sixteen.
The closing event is unchanged throughout: both laws use the same
translation. This obstruction concerns competing locations of several
genuine pairs, not a new orientation admitted by a convex relaxation.

The failed implication was that every pair's eventual separation
could be realized economically by one choice of global grid origin.
Different pairs can require incompatible phases. This does not rule
out a bound with a global constant larger than one, and it supplies
no asymptotic counterfamily. It does rule out that proposed universal
unit bound as stated, including its central-fiber version.

The next candidate is an adaptive packet certificate with separation
chosen separately within different branches. It may carry
such paired atoms forward until their addresses separate, charging
their contribution by the packet page's explicit exception ledger.
Uniform local flatness or a constant loss at every refinement cannot
be assumed. A useful arithmetic theorem would bound the aggregate
cost of these unresolved packets with a fixed exponent below the
repetition consumer's margin. No such theorem is established here.

The evidence keeps the exact words and checks the whole half-law
coverage, the plateaus, and their terminal separation using integer
and rational arithmetic. Neither decimal square roots nor a numerical
zero tolerance enter (5).
