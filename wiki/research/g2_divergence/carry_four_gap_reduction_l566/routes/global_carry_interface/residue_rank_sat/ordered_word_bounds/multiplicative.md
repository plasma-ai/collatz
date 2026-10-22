---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative
desc: |
  Ordinary products retain digit order, but every single strictly
  positive two-state product fails on actual words. Specified finite
  mixtures also fail; sparse pairs, larger dimensions and general
  noncomplementary mixtures remain outside the arguments.
tags: []
sources: []
created: 2026-10-21T13:25:22Z
updated: 2026-10-21T13:25:22Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
SAT sketch]] admits a distinct arithmetic for its paths. Use ordinary
nonnegative rational matrices, add the weights of paths, and multiply
weights along a path. The whole word can retain its order even when
all its finite-window counts and longest runs are fixed. This page
tests concrete coupled families toward the same all-depth bound;
neither successful coefficients nor an actual-orbit restriction are
assumed.

## The proposed positive-integer consumer

For the canonical low-to-high binary word of `n`, consider

\[
 H(n)=u_r A_{b_0}\cdots A_{b_{\ell-1}}v_r,
 \qquad r=n\bmod2^s.                               \tag{1}
\]

Here `u_r,v_r` are strictly positive rational boundary vectors and
the digit matrices are nonnegative rational. The scalar ordering is
the ordinary real ordering. A finite maximum with binary length,
or its sum with binary length, makes a nonnegative such quantity
coercive. A weak decrease on every actual guarded positive step
would bound each capped orbit and exclude both growth cases. A
family for every finite cap would supply SAT.

The initial, edge and complete-flush comparisons on the exact carry
graphs have the same orientation as the max-plus comparisons, now
with ordinary matrix multiplication, nonnegative comparison matrices
and entrywise order. Take low prefixes long enough to determine
both boundary selectors. Nonnegative matrix multiplication is
monotone, so the induction still proves whole-word decrease. This
is sufficient, not asserted necessary.
Direct comparisons below refute the proposed whole-word ranks
themselves, independently of those sufficient local inequalities.

Unlike a fixed rational max-plus automaton, ordinary matrix products
need not have only linear growth in binary length. Thus this proposal
does not demand the same polynomial excursion bound. The tested
families have dimension two and genuinely coupled coordinates.

## Actual segments for periodic-word tests

For `S>=s+3` and `S>=8`, start from the fixed low input and output
words representing `2^S-5` and `2^(S-3)-5`. The continuation carry
is eight for the exact macro

\[
 n=2^S A-5\longmapsto T^3(n)=9\,2^{S-3}A-5.        \tag{2}
\]

Every segment has actual parities `110`, odd depths two and one,
and positive inputs greater than one. Both endpoints have the same
low residue. A carry loop reading a word `w` and emitting `z` can
be repeated arbitrarily often inside (2), without losing integrality.
For carry `k`, the complementary words form a loop at carry `8-k`.

The following exact loops are used, with words written low bit first:

| Carry | Input | Output | Complementary carry |
| --- | --- | --- | --- |
| 0 | `100000` | `100100` | 8 |
| 2 | `11100` | `10000` | 6 |
| 0 | `1000` | `1001` | 8 |

Concatenate `t` repetitions of the selected loop, fixed connecting
paths, and `t` repetitions of its complement. Four input zeros clear
any carry to zero. From zero, `10`, `11` and `1111` reach carries
two, six and eight respectively. These give explicit fixed connectors
between these loops. Finish with a clear to zero and `1111`,
so the final carry is eight and the final input bit is one. Flushing
`0001` gives the positive canonical output, with one more bit than
the input. All connectors are fixed independently of `t`.

Each two-loop pair has exactly the same total zero and one counts
on its input and output, before the fixed connectors are counted.
Therefore multiplying either digit matrix by an arbitrary positive
scalar changes the asymptotic input and output growth by the same
factor. Fixed positive boundary vectors and fixed connectors affect
only positive multiplicative constants.

For a strictly positive two-by-two core matrix with Perron root
`rho`, dividing its powers by `rho^t` tends to a positive rank-one
matrix whenever its other eigenvalue has strictly smaller modulus.
For entries `p,q,r,s>0`, the larger eigenvalue is
`(p+s+sqrt((p-s)^2+4qr))/2`, which exceeds both diagonal
entries; `(q,rho-p)` and `(r,rho-p)` give positive right and
left eigenvectors. The positive trace makes the other eigenvalue
smaller in absolute value. Diagonalization proves the stated limit.
Hence two such
cores, separated by a fixed nonnegative nonzero context, grow at
the product of their Perron roots. The matrices used below satisfy
these properties. An output product of roots strictly larger than
its input product makes `H(output)/H(input)` tend to infinity.

## Two positive shears fail for every coefficient

Choose any positive rationals `a,b,x,y` and put

\[
 A_0=x\begin{pmatrix}1&a\\0&1\end{pmatrix},\qquad
 A_1=y\begin{pmatrix}1&0\\b&1\end{pmatrix}.        \tag{3}
\]

Without the scalar factors, write these matrices as `A,B` and set
`z=ab>0`. For the length-six loop, the input and output cores are

\[
 U=BA^5,\qquad V=(BA^2)^2.
\]

Both have determinant one, and direct multiplication gives

\[
 \operatorname{tr}U=2+5z,
 \qquad\operatorname{tr}V=2+8z+4z^2
                         >\operatorname{tr}U.      \tag{4}
\]

The complementary cores have the same respective traces. For
determinant one and trace above two, the Perron root
`(tr+sqrt(tr^2-4))/2` increases strictly with the trace. Thus the
paired-loop output grows strictly faster for every `a,b>0`.
The two scalar factors cancel in that comparison: each side uses
six zeros and six ones per paired repetition.

No rank (1) with (3) weakly decreases on all allowed depth-two
steps. The same conclusion holds for any finite sum or finite
maximum of such shear components, with or without a binary-length
component. The same actual family makes every component increase
for all sufficiently large `t`, and the binary length also increases.
Parameters and positive boundary vectors may differ between the
finitely many components. These particular words do not combine the shear family with other
families whose maximizing component could behave differently. The
common-family argument below does make that comparison.

**Post-mortem.** These products keep order, but their shear coupling
rewards the repeated mixing of the digits. Multiplication by nine
increases that mixing on the displayed actual loops. Unequal digit
weights cannot repair it because the complementary loop cancels
their asymptotic contribution. A different coupling, rather than
larger shear coefficients, is needed.

## Symmetric persistence and alternation weights also fail

A different coupling can reward long persistent blocks. Choose
positive rationals `a,b,c,x,y`, with `a!=b`, and put

\[
 A_0=xC_0,\quad A_1=yC_1,\qquad
 C_0=\begin{pmatrix}a&c\\c&b\end{pmatrix},\quad
 C_1=\begin{pmatrix}b&c\\c&a\end{pmatrix}.          \tag{5}
\]

Let their common eigenvalues be `lambda>|mu|`, with `lambda>0`,
and let `delta=ab-c^2=lambda mu`. Orthogonal diagonalization gives
some `0<eta<1` such that

\[
 \operatorname{tr}(C_0^rC_1^t)
 =(1-\eta)(\lambda^{r+t}+\mu^{r+t})
 +\eta(\lambda^r\mu^t+\mu^r\lambda^t).             \tag{6}
\]

Here `eta` is the squared sine of the angle between the two leading
eigenvectors. It is nonzero because the positive symmetric matrices
do not commute when `a!=b` and `c>0`.

If `delta>0`, use the length-five loop at carry two. Its input
core is `C_1^3 C_0^2`; its output core is `C_1 C_0^4`. Equation
(6) gives the strictly positive trace difference

\[
 \eta\lambda\mu(\lambda+\mu)(\lambda-\mu)^2>0.      \tag{7}
\]

The determinants are both `delta^5`, so the output Perron root
is larger. The complementary cores have the same respective
spectra, and both sides of the paired repetition have five bits
of each kind. The same positive-orbit contradiction follows.

If `delta<0`, use the length-four loop at carry zero. Its cores
are `C_1 C_0^3` and `C_1 C_0^2 C_1`. By cyclic invariance of trace,
the latter has trace `tr(C_0^2 C_1^2)`. The trace difference is

\[
 -\eta\lambda\mu(\lambda-\mu)^2>0.                \tag{8}
\]

Their determinants are both `delta^4`. Again the paired loops
force strictly greater output growth, with four bits of each kind
on both sides. Thus neither sign of the nonzero determinant
provides a weak bound in (5).

If `delta=0`, both matrices have rank one. Write them as outer
products. The scalar value of a digit word is a boundary factor
times one factor for each adjacent digit pair and the digit scalar
factors. It is a function of the one-bit window profile and the
fixed low residue. If `a=b`, the two matrices are identical before
their scalar factors and the same conclusion is immediate from
length and digit counts. In either degenerate case a coercive weak
bound is rejected by
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958's
profile obstruction]].

For each fixed nonzero determinant sign separately, any finite
sum or maximum of components (5), with positive boundaries and a
binary-length component, is likewise rejected by its common
paired-loop family. These two sign-specific comparisons alone do not settle a mixture.
The common-family argument below supplies the additional joint step.

**Post-mortem.** Reversing the preference from mixing to persistence
escapes (4), but the actual multiplication machine also has the
different length-five loop. It moves the spectral growth in the
opposite direction. The sign of the determinant tells which exact
loop exposes the failure. This rejects the specified symmetric
coupling, not all positive matrices and not all ordered functions.

## Finite mixtures also fail

The two sign-specific trace conflicts do not alone reject a mixture.
A single common-family argument does, by
[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_index|L961]].
It includes finite sums and maxima of symmetric pairs (5), arbitrary
mixtures of their determinant signs, all positive shear pairs (3),
and strictly positive complementary asymmetric pairs

\[
 C_0=\begin{pmatrix}a&c\\d&b\end{pmatrix},\quad
 C_1=JC_0J,\quad
 \kappa=(a-b)^2-(c-d)^2\ne0.                       \tag{9}
\]

Every component can have its own positive digit scalars and positive
low-residue boundary vectors. A binary-length component is permitted.
The excluded readout is coercive and weakly decreasing on every
actual depth-two step; no assertion is made about a restricted
whole-future language.

When kappa is positive, a common positive quadratic norm makes the
constant words attain the component's largest unscaled per-digit
rate lambda. Every word containing both bits has strictly smaller
spectral radius than `lambda^L`. When kappa is negative, or for
shears after a positive diagonal similarity, the alternating-bit
change makes alternating words attain the rate instead. Every even
word that is not alternating has strictly smaller rate.

Two exact multiplication-by-nine loops reach these two word types:

| Carry | Length | Input value | Output value | Output bits, low first |
| --- | --- | --- | --- | --- |
| 1 | 6 | 7 | 0 | `000000` |
| 0 | 18 | 9709 | 87381 | `10` repeated nine times |

The equalities are `9*7+1=64` and `9*9709=87381`. Each input
contains both bits and is not alternating. Its complement has the
same properties. Thus BOTH input words have strictly submaximal
rates for EVERY component class. Carry one and its complement seven
are reached from zero by `100` and `111`; the other connectors and
positive terminal flush are as above.

For component j set `q_j=sqrt(x_j y_j) lambda_j`. Select a component
with largest q_j, and use the loop that emits its preferred word.
Pair it with its complementary loop. Every paired repetition has
L copies of each digit on both sides, so arbitrary scalar weights
cancel. The chosen output has growth factor `q_j^(2L)`, strictly
larger than every input component's factor. If this rate exceeds one,
it eventually beats the entire finite sum or maximum and length.
If it is at most one, all input components tend to zero; coercivity
then requires the length component, and the output's extra bit
forces the increase. The
[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_proof|complete
proof]] supplies the common norm, strict gap and positive boundary
argument. No numerical spectral estimate is used.

For the symmetric pair (5), the period-six core comparison alone has
the exact identity

\[
 \operatorname{tr}(C_0^6)-\operatorname{tr}(C_1^3C_0^3)
 =(a-b)^2(a^2+ab+b^2+c^2)^2>0.                   \tag{10}
\]

It covers both determinant signs simultaneously. Finite mixtures
of these modes cannot pay for each other on this common family.
L961 does not cover kappa-zero pairs, general noncomplementary
matrices, higher dimensions, or general ordered max-plus products.

A concrete prototype mixing the two symmetric determinant signs is

\[
 R(n)=\max\{\ell(n),H_+(n),H_-(n)\},\quad
 C^+_0=\begin{pmatrix}2&1\\1&1\end{pmatrix},\quad
 C^-_0=\frac1{21}\begin{pmatrix}100&11\\11&1\end{pmatrix},
 \qquad C^\pm_1=J C^\pm_0J,                       \tag{11}
\]

with boundary vectors `(1,1)`. It decreases on the three earlier
paired-loop controls at 32 repetitions, but fails the common
period-six family at the same number of repetitions. It also fails
`3 -> 5` exactly, since `R(3)=1385/49<29=R(5)`. The period-six
argument rejects all parameter repairs within that mixed family,
including changes to the positive residue weights. A second exact
control mixes the positive symmetric pair in (11) with unit shears
scaled by two. It fails the period-eighteen family at 32 repetitions.

**Post-mortem.** Passing separate sign-specific loops was an
insufficient discrimination. The correct common test makes one
component attain the largest available rate while every input
component loses a strict factor. Complement pairing neutralizes
unequal digit scalars; fixed positive boundaries cannot repair an
exponential gap. Adding components, changing determinant signs or
mixing these persistent and alternating modes is therefore exhausted
within L961's stated class. Retain a different matrix geometry or
an actual whole-future restriction.

## The general positive two-state supplier fails

Removing complement symmetry gives the concrete single-product
proposal with arbitrary strictly positive rational matrices

\[
 A_0=\begin{pmatrix}a_0&b_0\\c_0&d_0\end{pmatrix},\qquad
 A_1=\begin{pmatrix}a_1&b_1\\c_1&d_1\end{pmatrix},\qquad
 R(n)=\max\{\ell(n),u_r A_{e_0}\cdots A_{e_{\ell-1}}v_r\}.
                                                               \tag{12}
\]

Here the e_i are the canonical low-first binary digits; the matrix
entry parameters and positive boundary vectors are fixed rationals.
To stay outside scalar-conjugate pairs, one can impose
`det(A_0) tr(A_1)^2 != det(A_1) tr(A_0)^2`; positive scalar
similarity would preserve this normalized determinant ratio.
The complete argument in
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|L962]]
rejects (12), even over positive real coefficients. It needs neither
that optional separation condition nor L961's common norm. For every
odd L, multiplication by nine permutes residues modulo `2^L-1`.
Each permutation arrow is an exact periodic carry loop inside an
actual positive `110` segment, with one extra output bit. Weak decrease
forces equality of the loop spectral radii around every permutation
cycle.

The equalities for blocks representing one and nine, for all odd
L>=5, force a common positive left or right eigenvector of the two
matrices whenever one is invertible, with a common eigenvalue lambda.
When both have rank one, their transition factors give the same
conclusion needed here: H is uniformly comparable to `lambda^ell`.
The all-zero loop forces lambda>1. A single actual segment of m
successive `110` macros takes `2^(S+3m)-5` to `9^m 2^S-5`.
Its length gain is unbounded with m, contradicting that uniform
comparison and weak decrease. The
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_proof|proof]]
includes the singular and negative-determinant cases and all positive
boundary constants.

**Post-mortem.** Breaking complement symmetry changes the proposed
geometry but does not evade the periodic permutation constraints.
An individual finite loop with unequal spectral growth would suffice
to refute a candidate; the all-length equalities instead rule out
every coefficient choice in (12). Reweighting the two digits or the
fixed low-residue boundaries cannot repair it. General finite mixtures
are outside this argument: equal maxima of spectral rates need not
give equality for each component. Sparse ordinary pairs and dimensions
above two are also outside it.

The distinct
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|sparse
max-plus construction]] uses opposite triangular supports and permits
arbitrarily many internal switches. Its unit-diagonal restriction
fails on the same long actual macro. L963 rejects the wider repair
that raises one slopes while keeping every zero diagonal at most one.
Raising both endpoint slopes escapes that proof and retains complete
word comparison, but its tested coefficients fail on actual positive
inputs. Successful coefficients are still missing. A whole-future restriction would
instead weaken universal-step comparison, but must be proved on one
fixed positive orbit with its integrality and positive boundaries
intact. Neither alternative supplies an all-depth bound here.

Uniform averaging of the middle word does not fill this comparison.
For any fixed incoming carry, `w -> 9w+k modulo 2^L` permutes the
L-bit words. An unweighted average of any function of that unflushed
word is therefore unchanged. The fixed low prefixes and the final
carry are different and correlated with the word, however; they are
part of the proposed rank. Discarding them proves no pointwise
comparison. Normalizing matrix weights also does not by itself give
a measure invariant under both circle multipliers. The joint
invariance, ergodicity and positive-entropy hypotheses in
[[../library/rudolph_1990_x2_x3_invariant_measures/_index|Rudolph's
circle statement]] would have to be constructed before a rigidity
argument applied. Its introduction and the held statement were
consulted for these hypotheses; its proof is not consumed here.
The direct carry-loop argument supplies the scoped decision above
without that additional measure construction.

All arguments are author-recorded by Plasma AI. These are decisions
between proposed rank mechanisms. Neither growth case of SAT, nor
any B>=2 nondivergence case, is excluded.
