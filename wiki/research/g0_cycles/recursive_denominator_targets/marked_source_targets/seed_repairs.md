---
name: research/g0_cycles/recursive_denominator_targets/marked_source_targets/seed_repairs
desc: "Source-paid signed and divided markers repair exact native failures, while complete sparse tests leave ordinary closure and rank selection open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/marked_source_targets/seed_repairs

***

A marker is an actual odd integer formed from the phases of **one complete
source**. [[theory/g0_cycles/L9080_marked_source_divisor_transport/_index|L9080]]
proves its whole-numerator transport conditional on an actual return.
The algebra works for native $3x+c$ cycles. Only the source's own $c=1$
permits using it as an ordinary cycle construction.

## Exact source and intermediate transport

Choose rational coefficients $a_j,t$ such that
$Y_0=\sum_j a_jX_j+tc$ is positive odd integral. If it returns with
counts $K,A$ and word $f$, then
\[
N(f)=\sum_j a_jN_j+tD,\qquad
G_f=G\gcd(Y_0,c).
\]
At each actual target step the coefficients satisfy
\[
a_{j,i+1}=2^{e_{j+i}-f_i}a_{j,i},\qquad
t_{i+1}=\frac{3t_i+1-\sum_j a_{j,i}}{2^{f_i}}.
\]
The coefficient seam closes automatically at the same counts, but the
scalar seam is exactly the full numerator identity. No formal recursion
alone supplies it. Every retained witness also reconstructs all heights
and carries in [[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|the variable-height divisor transport]],
with a separate check of the original primitive rank and actual minimum.

## Paying a pole and changing the marker

For the failed seven-pole fold on $w=1^6 2^{10}$, test every actually
integral seed $(X_i+6X_j)/7$ with $X_i\equiv X_j\pmod7$.
Every same-cell return is a source phase. Midpoints likewise supply no
strict target. Denominator payment does not imply closure or rank decrease.

The signed seed $X_8+X_{14}-X_0=124230139$ does close, with target
\[
(1,6,1,1,1,1,3,1,1,1,1,1,1,1,1,4).
\]
It preserves the full $G=7$ and lowers rank from
$(10,10,14656759)$ to $(10,3,8869207)$. Its complete variable-height
carry has level eight. This repairs that exact native failure.

Other selected literal witnesses are retained in
`evidence/assets/marked_witnesses.json`. Indices are zero-based and
refer to the displayed source, not a separately chosen rotation.

| source | source rank | target rank | seed |
| --- | --- | --- | --- |
| $1^7 2^{10}$ | $(10,10,3496357)$ | $(10,6,2197157)$ | $X_5+X_{16}-X_{12}$ |
| $21212222221221111$ | $(10,10,931457)$ | $(10,5,705185)$ | $X_{11}+X_{14}-X_{15}$ |
| $112111121212222222222$ | $(13,13,151685)$ | $(13,6,121333)$ | $X_2+X_{12}-X_8$ |
| $1^4 2^8$ | $(8,8,274013)$ | $(8,4,135485)$ | $X_2+X_{11}-X_8$ |

All four preserve their source's full gcd. For the third source, an
additional dyadic marker
\[
Y_0=c+(X_{11}-X_{20})/4=518509
\]
gives target
$(1,1,1,1,3,2,1,1,1,2,4,1,1,1,1,3,5,1,1,1,1)$,
with rank $(13,6,75469)$ and full gcd $200063$.
For the fourth source, $c+(X_3-X_1)/2$ has target rank
$(8,5,198197)$ and full gcd five. The identities transport the full
divisor under their complete seed and return conditions. The supplied
examples themselves have nonunit forcing.

## First sign failure and its repair

The family $X_i+X_j-X_h$ fails uniformly on native binary sources.
Its first failure in the declared increasing-count and lexicographic
necklace search occurs after $6074$ tested primitive necklaces, at
\[
w=(1,1,1,2,1,1,2,2,2,2,1,2,2,2,2,2,1,2),
\quad (K,A,D,G,c)=(18,29,149450423,1,149450423).
\]
All $2339$ distinct positive seeds in that dictionary fail to give a
strict return. The source rank is $(11,11,1170972365)$.

Write $d_i=X_i-c$ and allow both signs in
\[
Y_0=c+\sum_i a_id_i,\qquad a_i\in\mathbb Z,\quad
\sum_i|a_i|\le3.
\]
The complete three-slot test on this source has $3978$ distinct positive
seeds and two strict target classes. One is
\[
Y_0=X_{12}-X_0-X_{16}+2c=1095142271,
\]
with target $(2,1,2,1,1,1,1,1,3,1,2,1,1,1,1,2,3,4)$ and rank
$(11,7,858719309)$. The other uses $X_5-X_{10}-X_{15}+2c$ and has
rank $(11,7,1243546921)$. Its larger minimum is harmless because the
block coordinate already decreases.

This enlarged family succeeds on all $206$ retained source classes:
$196$ selected witnesses have radius two and $10$ radius three.
The $38$ repeated sources are first reduced to their primitive roots,
then the strict selected target is repeated back. Every full displayed
conductor, numerator identity and original primitive rank is rechecked.
The excluded word $22$ remains a boundary control, outside $A<2K$.

## Stronger failure and its best tested repairs

[[theory/g0_cycles/L9081_sparse_native_binary_supplier/_index|The retained 306-letter source]]
refutes the enlarged native rule, including all legal dyadic divisions
and all repeated presentations. The word, not a random replacement, is
reused from the earlier pair obstruction. This is a counterexample to a
specified native supplier, not to either ordinary gap.

For $\Delta=\sum a_i(X_i-c)\ne0$, a divided seed
$Y_0=c+\Delta/2^h$ is odd integral exactly when $h<v_2(\Delta)$.
Its complete numerator identity, if it closes, is
\[
2^hN(f)=\sum_i a_iN_i+(2^h-\sum_i a_i)D.
\]
All allowed heights and sign patterns are exhausted for radius three.
The pair-contrast subfamily, allowing $c$ as one further coordinate,
has $81011$ distinct positive seeds on the long source and no same-cell
return. For the larger signed family the claim's refutation records all
certificate counts and the source-phase aliases accounting for every
non-strict closure.

A different target cell is a distinct repair. The
[[theory/g0_cycles/L9082_rank_cell_conductor_filter/_index|complete conductor filter]]
computes $H=c/L$ from every positive target determinant of excess at most
the original excess, excluding the original cell. A seed feeding such a
cycle must be divisible by $H$, even after a transient. On the long word,
$L=929$, $H=c/929$, and no nonzero radius-three contrast is divisible by
$H$. Thus **any** integral division of one of those contrasts fails to
feed a different cell of excess at most $179$. This statement does not
exclude a transient to another cycle in the original $(306,485)$ cell.
At $c=1$ the filter is vacuous.

## Actual primitive reduction is possible without unit association

Let
\[
W=11122222,\quad U=112212221,\quad V=121222121,\quad
P=221111213.
\]
The complete primitive source $WUWV$ has $(K,A)=(34,54)$ and $G=1$.
The seed $(X_0+X_{17})/2=165945992139345881$ closes with target
$(WP)^2$. Its full gcd becomes $263357891$, while its original-forcing
primitive rank drops
\[
(20,20,97334578838371213)\longmapsto
(10,9,76342666597946857).
\]
The complete half-sum numerator identity, intermediate phase charts and
carry rows are in the witness replay. The minimum is **not** divided by
the target's larger gcd. This example also demonstrates why coprimality
is needed in the repetition obstruction: $\gcd(34,54)=2$.

Four explicit asynchronous connector fixtures are additionally replayed
in `evidence/util/extra_checks.py`. If a word $Q$ has affine return
$F_Q(x)=a_Qx+b_Q$, their connector condition is
\[
a_Q=r a_V+(1-r)a_U,\quad a_Pa_Q=a_Ua_V,
\]
\[
b_Q=r b_V+(1-r)b_U,\quad
 a_Qb_P=r a_Vb_U+(1-r)a_Ub_V.
\]
With the actual equal-count contexts in the fixture, these imply the
half- or quarter-weighted complete numerator identity. The four tested
primitive rank pairs in the first two coordinates are
$(13,13)\to(13,8)$, $(10,10)\to(10,7)$,
$(17,16)\to(17,15)$, and $(20,20)\to(10,9)$.
These explicit conditional languages do not assert arbitrary-source
coverage or replace the actual-path integrality check.

## Affine spanning is not a selector

On any native source-one row, put
$u=(X_i-c)/2$, $v=(X_{i+1}-c)/2$. The actual row gives
\[
2v-3u=c,\qquad \gcd(u,c)=1,\qquad \gcd(u,v)=1.
\]
The middle equality follows from $\gcd(X_i,c)=1$; the last follows
from the first two. Hence unrestricted integer combinations of two
centered phases already give every even integer, and adding $c$ gives
every odd seed. This also holds for the complete native nonbinary rank
counterexample, where no strict same-cell target exists.

At actual unit forcing one has, for every integer $n$,
\[
1-3n(X_i-1)+2n(X_{i+1}-1)=2n+1.
\]
At general native forcing the corresponding expression gives $(2n+1)c$.
The unit input is explicit, but it erases useful source information by
encoding arbitrary odd starts. In particular the seed three enters the
base cycle; that does not contradict leastness among nontrivial cycles.
A useful coefficient choice must still control closure, nontriviality and
original rank together.

## Controls and current standing

The radius-three native tests on $3x-1$ have only the source phases as
returns through five and seventeen: respectively $12$ and $101$ positive
seeds, with $2$ and $7$ closures. For $5x+1$, the source through thirteen
has $32$ positive seeds and only its three phases as returns. The source
through seventeen has $19$ positive seeds and four closures; the genuine
seed $2\cdot17-1=33$ closes with word $151$ and lowers rank
$(4,2,17)\to(4,1,13)$. It ends at another real cycle, not a
contradiction. Positive one and word $22$ give only their unchanged
primitive base cycle. Negative unit-three cycles are checked at native
signs and lie outside the positive-source hypothesis.

All nine selected witnesses are checked at presentations repeated two,
three and five times: entire gcd, every numerator and carry row, and the
same original primitive rank. The proof of transport is complete at author
standing; uniform native sparse coverage is false; and both ordinary
selection alternatives in [the whole-target sketch](_index.md) remain
unknown. No independent review or whole-pillar conclusion follows from
these exact finite computations.
