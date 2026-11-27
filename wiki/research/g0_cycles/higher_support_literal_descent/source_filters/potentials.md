---
name: research/g0_cycles/higher_support_literal_descent/source_filters/potentials
desc: "Complete potential-cell tests and a full-conductor height repair beyond every one-three rotation, with the missing ordinary determinant factor exposed."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/potentials

The notation and complete proof are in
[[theory/g0_cycles/L2538_bounded_exponent_potential_closure/_index|L2538]].
Here $D=2^A-3^K$, $G=\gcd(D,\rho_a)$, $q=D/G$ and
$b_i=a_i+r_{i+1}-r_i$. Every stated target is a full literal
return. All finite claims below are author-recorded and have
[[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|rerunnable exact evidence]].

## Binary potentials and the first larger-span repair

For binary potentials, write $J=\{i:r_i=1\}$. The carry is
$d_i=D^{-1}\sum_{j\in J}W_{ij}$, and whole-conductor retention is
$\sum_{j\in J}W_{0j}=0\pmod G$. For a nonempty proper J,
$0<d_i<x_i$. Selected phases have $y_i=(x_i+d_i)/2<x_i$;
unselected phases satisfy $y_i=x_i+d_i<2x_i$.
Thus selecting every phase at least $M/2$ suffices for height,
provided literal adjacency and the proper zero-sum condition also
hold. Neither additional condition follows from positivity.

For $a=(1^{12},2,3,7)$ the binary family has 56 literal vectors,
45 of strict height. None removes 186793. The complete (15,24)
cell has 817190 words, exactly 50 with numerator divisible by
186793; all 50 have smaller maximum. Their normalized potential
span counts are

| Span | 4 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- |
| Words | 1 | 8 | 16 | 17 | 8 |

There are 35 period-five words, forming seven cycles, and 15
primitive period-fifteen words, forming one cycle. In particular
span at most three cannot perform the required cancellation in
the complete potential family, while span four does. A span-four
witness is

$$
\begin{split}
r&=(0,0,0,0,2,2,2,2,2,2,3,3,4,3,2),\\
b&=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5).
\end{split}
$$

Its root is $131/13$, conductor 13, primitive period 15 and
maximum $1853/13<2188171493/2428309$. The general source relation
at phase zero reduces to

$$
y_0=\frac{52759957x_0-8503056x_4-995328x_{10}
 -884736x_{12}+1179648x_{13}+1572864x_{14}}{2428309}.
$$

The possible source determinant denominator is real. In contrast,
[[theory/g0_cycles/L2539_four_phase_cyclotomic_return/_index|L2539]]
reaches this same target by four dyadic coefficients and also
constructs an integer-coefficient period-five return.

For $V_1V_2=(1,1,3,1,1,2,1,3)$, the binary family has 48 literal
vectors, six full-G vectors, thirteen strict-height vectors and
two joint vectors. One gives target $(1,2,2,2,1,2,1,2)$, maximum
$4201/233<4741/233$, retaining conductor 233. The full (8,13)
cell has eight full-G strict-height targets, all rotations of that
smaller cycle. The class-minimal source 12121222 has none in
the same complete cell; 121213 has none in its complete (6,10)
cell. These are rational-scope failures of nonvanishing.

## A complete rotation obstruction and its repair

Let $B_s=(1^s,2,2)$ and take seventeen units with

$$
s=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1).
$$

This source is primitive with $(K,A)=(58,92)$,
$G=2435041$, and $q=99230961571191723127$. At each unit allow
every one-three rotation
$t_{s,c}=1^{s+1-c}3\,1^c$, $0\le c\le s+1$.
There are 764411904 choice vectors. An exact split into two
halves of 27648 vectors each finds precisely 305 full-G returns.
Every return is primitive of period 58; none has lower maximum.

The least-maximum choice vector is

$$
c=(0,0,1,2,1,2,0,0,2,2,2,2,1,3,2,2,1),
$$

with target maximum $147246834948394908865883/q$, above the
source maximum $141125919668033649868247/q$.
This exhausts only the specified local rotation dictionary.

L2538's forced-height closure raises potential coordinate 56
from one to two. The target unit 16 changes from 131 to 221;
height becomes admissible but the full-G congruence fails.
Matching two exact increment residues raises coordinates 26 and
56 by one. Relative to the full-G rotation seed the resulting
changes are

$$
\text{unit 8}:1311\longmapsto2211,\qquad
\text{unit 16}:131\longmapsto311.
$$

Indices are zero based. The resulting literal target has primitive
period 58, conductor q, eighteen non-one exponents rather than
the source's thirty-four, and maximum

$$
\frac{141116853426736713864539}{q}
 <\frac{141125919668033649868247}{q}.
$$

The first height-closed seed and its first admissible two-coordinate
residue match already give this witness. The complete source and
target words and the potential are retained in
`evidence/assets/guard_witness.json`. Thus adding the two-two
placement repairs the exhausted one-three family at the original
primitive rank.

## Why the particular repair is not an ordinary identity

Both changed local numerators increase by 18. Their global
weights are $2^{41}3^{29}$ and $2^{87}$. Hence

$$
\Delta\rho=18\cdot2^{41}(2^{46}+3^{29}).
$$

All of G divides the plus factor. But

$$
\gcd(G,2^{46}-3^{29})=1,\qquad
2^{46}-3^{29}=1738366812781,
$$

and $\Delta\rho$ has residue $289707214561$ modulo that minus
factor. This two-unit law does not preserve the full determinant
$D=(2^{46}-3^{29})(2^{46}+3^{29})$.
The exact failed inference is that retaining a rational G supported
on the plus factor supplies the ordinary case $G=D$.

The general increment operation always tests the entire G. It also
recovers the original-rank witnesses with G=91 and G=497 from
[[theory/g0_cycles/L2537_monotone_height_edit_closure/_index|the ordered-dictionary construction]],
with potential spans two and three. For G=497 the factors 71 and
7 lie in different half-determinant factors, so that example does
test retention across both factors. It still has $G<D$.

## Native controls and remaining input

The positive $3x-1$ cycles through 5 and 17 have no accepted
strict-height output in their complete cells (2,3) and (7,11).
The offset-59 source 121213 has none among all 126 same-total
words. The least $5x+1$ cycle 14 has none among all four words
of its (2,5) cell; 133 has none among all fifteen words of
(3,7). The nonleast $5x+1$ source 115 does reach 133 with
$r=(0,0,2)$ and actual integer carries $(4,10,25)$.
Negative $3x+1$ controls are excluded by the required positivity.

The forced-height algorithm is checked against complete enumeration
on 54 source words and 266 initial lower vectors. The general
proof supplies completeness for arbitrary sources. The open input
is an ordinary-source nonvanishing theorem after the whole-D
congruence, or a different source-filter return construction. No
finite dictionary failure closes that question.
