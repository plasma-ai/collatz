---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/regular_tree_interface
desc: |
  A two-grid incidence bound for regular subsets of the actual
  half-laws. Source translations are retained as grid addresses;
  near-full branching has an explicit gain, while one-child
  address incidence remains the arithmetic supplier.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/regular_tree_interface

***

**Standing.** Author conditional argument by Plasma AI, tier 0.
The elementary incidence inequality is proved below. Its application
to a full decomposition of the actual half-laws and its one-child
address estimate are open. It is a refinement of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/located_packets|located
packet supplier]], not an unconditional estimate for L526.

## Why keep two grids

The inverse theorem's structured subsets may use different
translations. Aligning their two trees silently would change the
closing address. Instead keep two grids on the same circle, compare
their overlapping occupied cells, and pay their bounded incidence
explicitly.

First form the actual residue laws `f_j,g_j` from the packet page,
modulo `D=2^A-3^K`. Fix `0<=delta<1` and a positive integer
block length `b`, let
`M=b ceil(A/b)`, `U=2^M`, and embed the representatives in
`{0,...,U-1}`. Equality remains exact. The padding changes the root
normalization to `D/U`; it does not change the original conductor.

For integer grid shifts `theta_f,theta_g`, define level-`s` cells
on this circle by

\[
 [\theta_f+i n_s,\theta_f+(i+1)n_s),\qquad
 [\theta_g+i n_s,\theta_g+(i+1)n_s),\qquad
 n_s=U/B^s,\quad B=2^b.                                 \tag{1}
\]

All endpoints are integers, and the cells are interpreted cyclically.
These partitions are nested for `0<=s<=m=M/b`.

This records the source translations without an extra common-grid
regularization. In integer coordinates, suppose the inverse theorem
is applied to `f` and the reflection `nu(z)=g(-z mod U)` and
translates them by `t_mu,t_nu`. This reflection is taken on the
padded circle after the original reduction modulo `D`.
Pulling the left standard grid back gives `theta_f=-t_mu`.
Reflecting the translated right grid back to the original `g`
gives `theta_g=t_nu+1`: on integers the reflection of
`[i n,(i+1)n)` is `[-(i+1)n+1,-i n+1)`. Thus the relative grid
shift retains the convolution's actual translated target, with its
half-open endpoint convention. No factor is independently realigned
with zero.

## A regular-pair inequality with a proved branching gain

Let `X,Y` be nonempty sets of integer residues in the two original
located supports. Assume they are regular on their respective grids:
at each level every occupied `X` cell has exactly `r_s` occupied
children and every occupied `Y` cell has exactly `v_s` occupied
children. Put

\[
 F_s=\prod_{i<s}r_i,\qquad G_s=\prod_{i<s}v_i.
\]

Then `F_s,G_s` count occupied cells, and their respective numbers of
leaves are `|X|/F_s` and `|Y|/G_s` in every occupied cell.

Let the edge set `E_s` consist of the pairs `(I,J)` of occupied
cells from the two grids whose intersection is nonempty, and put
`R_s=|E_s|`.
Define

\[
 W_s=\frac{D R_s}{n_s F_s G_s}.                          \tag{2}
\]

At the root `R_0=1`, hence `W_0=D/U`. At the unit-cell level
both grids are the same partition into integer residues, so

\[
 W_m=\frac{D|X\cap Y|}{|X|\,|Y|}.                        \tag{3}
\]

No primitive-word restriction occurs.

For `(I,J) in E_s`, let `w_s(I,J)` be the number of
overlapping occupied child pairs. Each child pair has a unique
parent pair, giving

\[
 R_{s+1}=\sum_{(I,J)\in E_s}w_s(I,J),\qquad
 W_{s+1}=\frac{B\overline w_s}{r_s v_s}W_s,\quad
 \overline w_s=\frac1{R_s}\sum_{(I,J)\in E_s}w_s(I,J).    \tag{4}
\]

If `R_s=0`, all later values are zero and no average is needed.

Two cyclic interval grids of the same mesh have incidence at most
two: a child of one grid intersects at most two children of the other.
Consequently

\[
 w_s(I,J)\le2\min(r_s,v_s),\qquad
 W_{s+1}\le\frac{2B}{\max(r_s,v_s)}W_s.                  \tag{5}
\]

In particular, at a near-full first-tree level
`r_s>=B^(1-delta)` there is the proved estimate

\[
 W_{s+1}\le2B^\delta W_s.                               \tag{6}
\]

The factor two is a cost **per block**, not per occupied node.
It cannot simply be omitted. For example, with `U=16`, `B=4`,
shifts zero and one, the second child interval `[1,5)` meets
both first-grid children `[0,4)` and `[4,8)`. Occupied sets
`X={0,4,8,12}` and `Y={2}` realize these two coarse incidences,
even though their final intersection is empty.

Suppose instead the second tree has one child, `v_s=1`. The new
arithmetic input that would suffice is the **located incidence bound**

\[
 \overline w_s\le\frac{r_s}{B}\,\Gamma_s.                \tag{7}
\]

It then follows from (4) that `W_{s+1}<=Gamma_s W_s`.
Equation (7) concerns where the unique second child lies relative to
the actual first children, including the two grid shifts. Counts
`r_s,v_s` alone do not imply it. This input can be tested at an
intermediate block without testing equality of full words. It is
stronger and more local than a terminal phase bound; no such estimate
is assumed merely because the inverse theorem gives `v_s=1`.

## A complete conditional loss calculation

Assume at every block either the near-full case of (6), or the
one-child case with (7) and `Gamma_s<=B^delta`. Iterating the
proved inequalities gives

\[
 \frac{D|X\cap Y|}{|X|\,|Y|}
 \le\frac DU(2B^\delta)^m
 \le2^{(\delta+1/b)M}.                                  \tag{8}
\]

For example `delta=1/400` and any fixed `b>=400` give
`eta=delta+1/b<=1/200<1/100`. Since `M<A+b`, a valid explicit
bound is

\[
 \frac{D|X\cap Y|}{|X|\,|Y|}
 \le 2^{\delta b+1}\,2^{\eta A}.                        \tag{9}
\]

This includes the rounding of the padded grid. The source's block
length may be very large; the displayed constant depends on that
fixed length.

If normalized measures on `X,Y` have leaf weights within a factor
two of each other, each measure is pointwise at most twice the uniform
measure. Their final overlap is therefore at most four times (9).
This is a **single factor four**, not a factor four at every level.

For the actual balanced half-laws on the even positive deep strip,
the [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap|half-law
injectivity argument]] makes each law uniform on its residue support.
If regularization only partitions these supports into subsets, their
normalized restrictions remain exactly uniform and the factor four
can be omitted. It is retained below as a safe allowance for the
more general comparable-weight interface.

For the whole balanced law, suppose each factor is decomposed into
such normalized pieces with nonnegative mass coefficients summing to
one, and every pair of pieces in a fiber has the stated regular-tree
and incidence bounds with the same parameters. Linearity of overlap
and `sum_j p_j=1` then give

\[
 1+R_{A,K}\le4\,2^{\delta b+1}\,2^{\eta A}.               \tag{10}
\]

There is no factor for the number of pieces: **all cross pairs** are
included with their product mass coefficients. The consumer could
take `C=4*2^(delta b+1)` and `d=0`. If decomposition itself has a
proved polynomial comparison loss, that loss must be included in
`C,d`. A blockwise comparison loss instead changes the exponent.

Discarded components are not covered by (10). One sufficient way to
charge them is the following. In each fiber write
`f=f_kept+f_rem`, `g=g_kept+g_rem`, and use any common partition
`P` of the original embedded residue representatives. The omitted
part of the normalized final overlap is at most

\[
 D\sum_jp_j\sum_{I\in P}
 \bigl[f_{\mathrm{rem},j}(I)g_j(I)
       +f_{\mathrm{kept},j}(I)g_{\mathrm{rem},j}(I)\bigr]. \tag{11}
\]

Each actual match lies in one common cell; this proves the bound.
There is **no divisor by the cell length** in (11). Charging only
discarded probability or a normalized coarse `Q` would omit a
necessary factor. A retained proof must bound (11), or a stronger
located replacement, within the consumer's budget.

## Keep the incidence estimate aggregated over the decomposition

The per-piece hypothesis (7) is stronger than necessary and is a poor
universal supplier. Restricting both pieces to one common coarse cell
forces alignment at their initial one-child levels. In particular,
partitioning each actual half-law into singleton pieces gives regular
trees and exact full coverage, yet any two distinct atoms sharing a
coarse child violate the per-piece bound with `Gamma<B`. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap|retained
plateau]] is such an actual example. This is selection within the
laws, not a translation of the target.

The more credible supplier keeps every component weight. Index all
cross pairs in all fibers by `c`, give each its product mass weight
`lambda_c` including the hypergeometric factor, and let
`sum_c lambda_c=1`. Use a common block length and padded grid size,
but retain each pair's two grid shifts and branching sequences.
Write

\[
 \omega_{c,s}=\frac{\lambda_c D}{n_s F_{c,s}G_{c,s}},
 \qquad \mathcal W_s=\sum_c\omega_{c,s}R_{c,s}.           \tag{12}
\]

Then `mathcal W_0=D/U`, and the actual normalized terminal overlap
is at most `4 mathcal W_m`, or exactly `mathcal W_m` for uniform
subset pieces. No bound is imposed separately on a selected small
piece.

Let `mathcal F_s` be the components with
`r_{c,s}>=B^(1-delta)` and `mathcal O_s` the others. The source-shaped
alternative must give `v_{c,s}=1` on `mathcal O_s`. The actual
arithmetic input, with `Gamma_s,e_s>=0`, is now the weighted
one-child incidence inequality

\[
 B\sum_{c\in\mathcal O_s}
       \frac{\omega_{c,s}}{r_{c,s}}R_{c,s+1}
 \le \Gamma_s\sum_{c\in\mathcal O_s}
                  \omega_{c,s}R_{c,s}+e_s.              \tag{13}
\]

This compares complete weighted forests of *coarse* occupied cells
and their actual next children. Source selection costs cannot be
erased before applying it. The proved near-full bound (6) gives

\[
 \mathcal W_{s+1}\le g_s\mathcal W_s+e_s,\qquad
 g_s=\max(2B^\delta,\Gamma_s).                           \tag{14}
\]

Therefore

\[
 \mathcal W_m\le\frac DU\prod_{s<m}g_s
       +\sum_{s<m}e_s\prod_{s<t<m}g_t.                  \tag{15}
\]

If `Gamma_s<=2B^delta` and `e_s=0`, (10) and its explicit constants
still follow. An adaptive or exceptional contribution must instead
fit the complete sum in (15), multiplied by the single leaf-weight
comparison factor and augmented by any remainder charge (11).

This aggregation removes the artificial need to control a piece
after it was selected for alignment. It does **not** prove (13).
For the degenerate singleton decomposition on a common grid,
`mathcal W_s` is the original coarse overlap `Q_s`. That case alone
is an unchanged recurrence and gives no estimate. The possible gain
comes from a useful full-mass decomposition with near-full blocks
controlled by (6), leaving a smaller, precisely weighted one-child
forest on which a new arithmetic argument must act.

## A coarse terminal mesh costs its width

The unit-mesh identity (3) must be changed if a decomposition stops
at a mesh `w=2^r>1`. To keep full blocks, choose
`M=r+b ceil((A-r)/b)` and `ell=(M-r)/b`, assuming `0<=r<=A`.
Then `U=2^M>=2^A`, `n_ell=w`, and `M<A+b`.
The same two-grid recurrence and near-full estimate hold up to
level `ell`.

Suppose the normalized component laws assign at most `2/F_ell`
and `2/G_ell` to each occupied terminal cell. This is a
comparability assumption on the **coarsened masses**, not a
consequence of equal branching numbers alone. Every actual equality
belongs to an intersecting pair of terminal cells, so

\[
 D\sum_x f(x)g(x)
 \le \frac{4D R_\ell}{F_\ell G_\ell}
 =4w W_\ell.                                           \tag{16}
\]

For exactly uniform terminal cell masses the factor four is omitted.
The factor `w` is still necessary: a pair of equal atoms in one
width-`w` cell has actual overlap `D` and coarse `W=D/w`.

All conductor folds and source translations must remain component
labels with their actual located intervals. If they form a full
mass-weighted decomposition, summing (16) costs `4w`, with no
factor for the number of labels. This statement does not authorize
discarding wrap cells, independently translating a folded support,
or forgetting a nonuniform terminal cell mass.

For the single product law `f_+ times g` on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/crossing_flux|crossing
page]], the component coefficients in (12) sum to one without a
hypergeometric weight. Under the full-coverage, mass-comparability,
and aggregate arithmetic assumptions already stated, with
`Gamma_s<=2B^delta` and no additive exception or remainder,

\[
 Q_+\le4w\,2^{\delta b+1}2^{\eta A},
 \qquad \eta=\delta+1/b.                                \tag{17}
\]

For the total-count crossing consumer, multiply this
once by `A p_a<=A`. If `w<=A`, the resulting sufficient bound
has `C=4*2^(delta b+1)`, `d=2`, and the same `eta` in the
repetition consumer's `C(A+K)^d 2^(eta A)` convention. At unit
mesh one may take `d=1`. Each additive term in (15) must also be
multiplied by `4w` and then `A p_a`; a remainder in actual overlap
units receives only the latter factor. These are conditional loss
calculations. Neither the full-cover source thresholds nor the
norm-flat or one-child arithmetic charges are established here.

## Source interface and remaining mathematical bet

The claims-checked, proof-unverified
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin
Theorem 2.1]] has exactly relevant output types: comparable leaf
weights, constant branching numbers on each extracted tree, and
at each block either one child for the second tree or nearly full
branching for the first. Its primary Section 2 statement and
definitions are the source of this proposed interface. The argument
above proves its own finite incidence estimates and imports no
source proof step.

An application still owes three distinct inputs. First it must obtain
a full decomposition or a located bound for the remainder (11);
one pair of extracted subsets is not full coverage. Second it must
keep the two shifts, the original conductor folding, and the actual
half-law dilations in every piece. Third it must prove the aggregate
bound (13), or a quantitative adaptive replacement, on the one-child
blocks. Only the first two are the proposed conditional-flattening
output here. The third is the hard actual-phase contribution still
being sought.

The remaining blocks cannot be called a small set merely from
branching counts. For a component of a length-`a` half-law, let
`mathcal F_c` denote its near-full block indices. Then

\[
 |\mathcal F_c|\,b(1-\delta)
       \le\log_2|X_c|\le a.
\]

This follows by multiplying its near-full branching numbers.
For an even balanced cut `a=A/2`, roughly half of the blocks can
still require the one-child estimate before any actual overlap
pruning. The estimate (6) has not removed that linear-size
arithmetic obligation.

The finite
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap|plateaus]]
and [[theory/g0_cycles/L898_common_grid_shift_not_enough/_index|common-grid
counterexample]] forbid simply postulating favorable incidence at
every short block or on every selected piece. They do not settle
(13) for an appropriate fixed large source block or an amortized
adaptive replacement. The next discriminating test is whether an
arithmetic address rule can bound the averaged incidence on
one-child blocks without dropping small
pieces that could contain repetitions. If that rule fails, its
failure must be charged or the sketch revised; (4) alone is only
bookkeeping.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/mixed_unit_precision|mixed
unit-rotation alternative]] specifies additional arithmetic labels:
the full-conductor folds, a left binary prefix residue and a right
ternary suffix residue, paired within the actual coarse cells.
No-wrap transport proves a coprime divisibility gain, but does not
make those digits fair. The required block covariance bound concerns
these labels; spatial regularity in the two source grids does not
imply it. A complete source decomposition can carry the original
word labels and masses into that test. It cannot substitute its
branching counts for the missing arithmetic estimate or discard the
unresolved pieces.
