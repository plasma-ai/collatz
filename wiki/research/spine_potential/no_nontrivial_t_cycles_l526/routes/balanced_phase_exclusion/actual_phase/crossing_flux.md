---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/crossing_flux
desc: |
  An exact rotation transport between two crossing laws with the
  same total closing count. A fixed signed scalar correction fails;
  located return times retain additional information, but short
  returns do not supply independent phase cancellation.
tags: []
sources: []
created: 2026-10-21T00:22:30Z
updated: 2026-10-21T00:22:30Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/crossing_flux

***

**Standing.** Author argument and exact finite evidence by Plasma AI,
tier 0. The crossing identities, total-count reduction and
counterexample are proved below. No signed asymptotic estimate
is claimed.

## The literal crossing laws

Let `A=2m`, `a=m-1`, `j=floor(K/2)-1`, and `k_2=K-j`. Assume
`0<=j<=m-2` and `1<=k_2<=m+1`. Independently choose words `u,v`
of lengths `m-2,m` and weights `j,k_2-1`. The two words

\[
 w_+=0u1v,\qquad w_-=1u0v
\]

have length `A`, weight `K`, and a common sample-space size

\[
 N_a=\binom{m-2}{j}\binom m{k_2-1}.
\]

Write `Delta=2^A-3^K`, `D=|Delta|`, and assume `D>1`.
With the carry convention of the common route, direct composition gives

\[
\begin{aligned}
 S(w_+)&=2\left(3^{k_2}S(u)
             +2^{a-1}3^{k_2-1}+2^aS(v)\right),\\
 S(w_-)&=3^{K-1}+2\,3^{k_2-1}S(u)+2^{a+1}S(v).          \tag{1}
\end{aligned}
\]

Thus define the three located probability laws modulo the full `D` by

\[
\begin{aligned}
 f_+&=\mathop{\rm law}\left(3^{k_2}S(u)+c\right),
       &c&=2^{a-1}3^{k_2-1},\\
 f_-&=\mathop{\rm law}\left(3^{k_2-1}S(u)+e\right),
       &e&=2^{-1}3^{K-1}\pmod D,\\
 g&=\mathop{\rm law}\left(-2^aS(v)\right).
\end{aligned}                                                        \tag{2}
\]

Both dilations and both literal offsets are retained. The inverse of
two exists because `D` is odd. On the positive deep strip one may use
the representative `e=(D+3^(K-1))/2`. Equations (1)-(2) are obtained
from the actual `+1` carry, without changing the closing residue.
If `H_+,H_-` count all closing words in the two slices, then

\[
 Q_\pm=D\sum_x f_\pm(x)g(x)=\frac{D H_\pm}{N_a}.          \tag{3}
\]

## A first-return bijection preserves the closing count

For a cyclic word `w`, put
`W_i=sum_(0<=t<a) w_(i+t)`, with indices modulo `A`.
An up-crossing of the level `j` has
`W_i=j`, `w_i=0`, `w_(i+a)=1`; a down-crossing has
`W_i=j+1`, `w_i=1`, `w_(i+a)=0`.
The two crossing slices above are exactly these events at `i=0`.

Up-crossings and down-crossings of this fixed level alternate on a
cyclic walk. Rotate an up-crossing word to its next down-crossing,
and call this map `tau`. Rotating back to the preceding up-crossing
is its inverse. This proves a bijection between the two whole
slice sample spaces, including words with a smaller least period.

Its arithmetic is explicit. If the rotation length is `r`, the removed
prefix is `p`, and `h=|p|_1`, the two merge formulas give

\[
 2^r S(\operatorname{rot}^r w)
       =3^h S(w)+\Delta S(p).                            \tag{4}
\]

The conductor term has a **plus sign** and remains until this
identity is reduced modulo `D`. Since two and three are units
modulo `D`, a word closes if and only if its image closes. Hence

\[
 H_+=H_-,\qquad Q_+=Q_-.                                \tag{5}
\]

This does not assert equality of the two coarse overlap profiles.
Nor does the bijection preserve an arbitrary fixed nonzero target:
its multiplier `3^h 2^(-r)` depends on the word.

## No fixed signed scalar combination contracts at every scale

Let `P_s` have the nonempty intervals with boundaries
`floor(iD/2^s)`, and put

\[
 Q^\pm_s=D\sum_{I\in P_s}\frac{f_\pm(I)g(I)}{|I|}.
\]

Both root values are one, and both terminal values equal (3).
A candidate signed functional is
`V_s=theta Q^+_s+(1-theta)Q^-_s`, with any fixed real `theta`.
Even allowing negative coefficients and a separate choice of
`theta` for each `(A,K)` does not make this nonincreasing universally.
The exact counterexample is recorded as
[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_index|L899]].

Take `(A,K)=(24,14)`. This is an even-weight positive deep-strip
cell, with

\[
 D=11994247,\quad N_a=166320,\quad
 (a,j,k_2)=(11,6,8),\quad (c,e)=(2239488,6794285).
\]

There are 210 left words and 792 right words. For each scale and
interval size `n`, let `P^\pm_(s,n)` be the sum, over cells of that
size, of the two integer occupancy counts multiplied together.
The complete half-law enumeration gives:

| `s` | `n : P^+_(s,n)` | `n : P^-_(s,n)` |
| --- | --- | --- |
| 13 | `1464:18, 1465:3` | `1464:15, 1465:5` |
| 14 | `732:13, 733:1` | `732:13, 733:1` |
| 16 | `183:4` | `183:7` |
| 17 | `91:3` | `91:2, 92:2` |

Every omitted size has zero contribution. The rational values are
recovered without rounding from

\[
 Q^\pm_s=\frac D{N_a}\sum_n\frac{P^\pm_{s,n}}n.           \tag{6}
\]

The condition `V_14<=V_13` requires
`theta>=8591495/1075311`, whereas `V_17<=V_16` requires
`theta<=-4187/4323`. The intervals are disjoint. The table and the
two inequalities are checked from the retained words' complete
generating domains in this folder's evidence.

**Post-mortem.** Rotation balance supplies equality at the terminal
event, but its two spatial profiles can both grow and can exchange
their relative order. A scalar correction loses the specific
rotation connecting their atoms. The counterexample rules out this
scale-by-scale supplier, not an eventual bound, a varying functional
with its variation charged, or a functional retaining the transport.

## Keeping the discrete transport gives a real but limited gain

Let `C_s^+` be the set of word pairs whose two addresses from (2)
lie in the same `P_s` cell. Define `C_s^-` on the down-crossing
sample space in the same way, and put

\[
 J_s=\left|C_s^+\cap\tau^{-1}C_s^-\right|.
\]

These sets are nested, and every closing word belongs to all of them.
Therefore

\[
 H_+\le J_s\le\min(|C_s^+|,|C_s^-|),\qquad
 Q_+\le\frac{D J_s}{N_a}.                               \tag{7}
\]

This uses word labels, the first-return length `r`, its weight `h`,
and both pairs of actual addresses. Marginal branching counts cannot
recover it. In the same `(24,14)` cell at scale 13, the single-channel
counts are 21 and 20, whereas `J_13=7`: six joint candidates have
`(r,h)=(1,0)` and one has `(r,h)=(2,1)`. At scale 14 the single-channel
counts both equal 14 and the joint count remains seven. These are
complete counts at those scales, not selected witnesses.

Short returns explain why the improvement is far short of two
independent phase tests. One retained joint candidate at scale 13 is

`w=011101001011101100101011`,

with `r=2`, `h=1`, up addresses `(434474,434446)` and down addresses
`(3248419,3248398)`. Neither pair is equal. Its residual differences
28 and 21 obey `4*21=3*28`, the small-distance form of (4).
Thus two coarse tests can retain the same nonzero error.

There is also an exact explanation of the dominant `r=1,h=0`
class. Write `w=01u'10v'`. The down-crossing image is its one-step
rotation. If its up addresses are `x,y` and down addresses are
`x',y'`, direct substitution in (2) gives

\[
 x'=2^{-1}x,\qquad y'=2^{-1}y\pmod D.                    \tag{8}
\]

For an address `x`, this map is
`(x+(x mod 2)D)/2`. Two nearby addresses with equal parity can
remain nearby after this same halving. A fresh uniform phase is
not produced. For example, the unit quadratic hypothesis
`J_s<=N_a/2^(2s)` is already false at `s=13`, where its right
side is less than one and the exact left side is seven. No obstruction
to an eventual bound with unspecified polynomial loss follows.

**Post-mortem and next link.** One return does preserve more
information than the scalar functional, and (7) gives a checked
finite gain. Its surviving near coincidences are concentrated on
short, deterministic transport branches. The credible replacement
must charge these branches until their accumulated address
information is sufficient, or retain several intervals through a
longer return chain. It must also retain repeated-word branches.
The open quantitative obligation is an aggregate bound on these
transport-compatible one-child incidences, with every component mass
and source shift, fitting equations (13)-(15) of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/regular_tree_interface|regular-tree
interface]]. Neither (4) nor (7) supplies that estimate. A full
decomposition can provide the trees and original word labels;
the return-time address comparison remains an additional arithmetic
input, not an output of the inverse theorem.

## Successive returns require adaptive spatial refinement

Continue rotating to the next opposite crossing, so up and down
orientations alternate. On the union of the two crossing spaces this
is a permutation, denoted `T`. In particular `T^2` is a permutation
of the original up-crossing product space. Define `J_(s,t)` by
requiring coarse coincidence at the original word and at its first
`t` successive crossings, using the correct law at each orientation.
Then

\[
 H_+\le J_{s,t+1}\le J_{s,t},\qquad J_{s,1}=J_s.          \tag{9}
\]

Original word labels let this test pass between different source
rectangles without changing the mass of a word. A full decomposition
of the original up law suffices to label `T^2`; a second independently
normalized down law must not be counted as extra probability.

Complete counts at `(24,14)` are:

| `s` | `J_(s,0), J_(s,1), ...` |
| --- | --- |
| 7 | `1356, 240, 39, 6, 5`, then 5 through `t=24` |
| 9 | `319, 57, 8, 0` |
| 11 | `80, 11, 1, 0` |
| 13 | `21, 7, 0` |

The last row is an exact coarse certificate that this particular
crossing slice has no closing word: only two further crossings were
needed. It is a finite control, not an estimate on arbitrary cells.

At a fixed scale, even arbitrarily many returns need not eliminate
nonclosing words. The following two-state orbit at `s=7` is an exact
certificate, with each row followed by a rotation of length 12 and
weight seven:

| word | left address | right address | common cell | `S(w) mod D` |
| --- | --- | --- | --- | --- |
| `010010110111111010011010` | 1942765 | 1928327 | 20 | 28876 |
| `111010011010010010110111` | 11371676 | 11404963 | 121 | 11927673 |

The second rotation returns to the first word. Both nonzero
remainders and both address inequalities are retained in the
evidence. Thus this orbit survives every return test at this scale.
It is an orbit of the word-rotation test, **not** a Collatz cycle.

**Post-mortem.** Additional discrete orientations can give substantial
finite pruning; treating each return as a strict contraction is false.
A periodic coarse return orbit is an exact obstruction to that latter
rule. The repair is to refine the spatial intervals on such persistent
orbits and charge their mass at the finer scale. The next supplier must
control the joint budget for spatial refinement and return transport,
including fixed points of `T^2`, within the weighted one-child forest.
The source decomposition supplies potential addresses for that test;
it does not bound the persistent-orbit charge. The finite certificate
above supports spatial adaptation without bounding its total charge.
The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/return_precision|precision
test]] rules out paying the refinement from return-time probabilities
alone: L900 exhibits long excursions of polynomial mass. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/mixed_unit_precision|unit
replacement]] observes the intervening locations, giving binary and
ternary divisibility credits with no long unobserved edge. Its paired
folded-label block estimate remains open. Neither replacement treats
the return phases or digit tests as independent.

## Total counts and the current consumer interface

For the total-count consumer, restrict to even `A>=20` in
`4/7<K/A<log_3(2)` with `D=2^A-3^K>=2^(A-1)`.
Let `N=binom(A,K)` and `p_a=N_a/N`. The crossing consumer is

\[
 H_{\rm all}\le A H_+,\qquad
 Q_{\rm all}\le A p_a Q_+ .                             \tag{10}
\]

Here is the whole-orbit coverage argument at this cut. The mean of
the integer cyclic window counts is
`aK/A=K/2-K/A`. Since `1/2<K/A<1`, this mean lies strictly between
`j=floor(K/2)-1` and `j+1`, for either parity of `K`. The minimum
window count is therefore at most `j` and the maximum at least
`j+1`. Successive counts differ by at most one, so there is an
upward crossing. Every word in this strip consequently has a
rotation in the specified up slice.

Equation (4) preserves closure under this rotation. Each rotation
orbit has at most `A` distinct words and at least one up-slice word,
so summing orbit sizes proves the first inequality in (10). Multiplying
by `D/N` gives the second. Shorter periods cause no loss of coverage;
the proof never assumes `A` distinct rotations.

In a decomposition of the single product law `f_+ times g`, the
component masses sum to one. The factor `A p_a` belongs outside
the resulting estimate once. It is not also a component weight.

Repetitions are explicit. For `K=2k`, put `q=2^m`, `b=3^k` and
`P=0u1`, a length-`m`, weight-`k` word. The diagonal `v=P` has
probability `1/binom(m,k)` in this product law, and

\[
 S(PP)/2=(q+b)S(P)/2.
\]

The displayed equality is over the rationals; its left side is an
integer here because `P` begins with zero. Modulo the odd conductor
the division by two is harmless. This graph is included in every
count and in every remainder obligation. Removing it would leave
the total-count consumer unmet.
