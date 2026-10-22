---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds
desc: |
  A state-dependent right boundary calibrates natural word maps at
  depth one. Weak coercive bounds provide a divergence-only alternative
  to termination, while an exact dual rejects affine prefix and terminal
  accounting. Coupled natural or max-plus constructions remain open.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT target]]
only asks to exclude divergence. A well-founded termination rank would
also exclude bounded nontrivial cycles. The alternative here asks for
a nonincreasing word quantity that grows with the length of a canonical
binary representation. It retains the actual finite positive word and
requires no strict rewrite. The implication to boundedness is proved;
the needed coupled construction at every finite depth remains open.

## State-dependent terminal semantics

Keep L917's exact incoming-prefix labels and positive left boundary.
The final residue is also determined by the word. Interpret a digit
`s:q->r` by a monotone map `F_s` and the right boundary in state `q`
by a vector `r_q`. The complete word has value

\[
 R(w)=e_d^T F_{s_1}\circ\cdots\circ F_{s_k}(r_q),
 \qquad q=\operatorname{out}(w,1).                  \tag{T}
\]

Composition is opposite to numerical digit evaluation, as in the
interpretation convention of
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule, arXiv-v3, Sections 2.2--2.3]].
The local context arguments below are supplied here; no unread
interpretation theorem or external source certificate is consumed.

One may write the boundary as `R_q`: the terminal rules become
`f_q R_(2q) -> R_q` and the permitted
`t_q R_(2q+1) -> 2_q R_(3q+2)`. Erasing the uniquely determined
boundary label gives exactly L917's valid dynamics. The annotation
does not create positive integer realizers of arbitrary residue paths.

For natural affine maps `F_s(z)=A_s z+v_s` on `N^d`, use
nonnegative integer arrays. Exchanges compare all matrix and vector
entries componentwise; left conversions compare only the last row
and last constant coordinate. Terminal rules compare the evaluated
vectors with their respective outgoing right states. These conditions
make (T) weakly decrease in every compatible context. Requiring a
unit drop in each left constant coordinate gives termination by the
argument in the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests|strict interpretation route]].
Keeping the left inequalities weak instead permits the bound below.

## A two-coordinate strict calibration

At `B=1`, put `M=4`, `mu(0)=4`, and `mu(q)=q` for `q>0`.
If the numerical digit is `p->a p+b` and its output residue is `r`,
define

\[
 k_s=\frac{a\mu(q)+b-\mu(r)}4,\quad
 F_s(A,C)=(aA,k_s A+C+\mathbf1_{a=3}),\quad
 r_q=(4h_q,\mu(q)h_q),                               \tag{C}
\]

where `h_q=5` for odd `q` and `h_q=3` otherwise. All entries are
nonnegative integers. In particular `k_s>=0` because the positive
integer `a mu(q)+b` is in residue `r` and is at least its smallest
positive representative.

The two coordinates represent an affine suffix cost in
`z=(p-mu(q))/4`. Substitution of `z'=a z+k_s` proves that (T),
read in its second coordinate from the exact prefix one, is
`h(x)+a(w)`, where `a(w)` counts trits. Exchanges preserve it. A
left conversion has unit drop; an even dynamic step drops the
parity-weighted value; and an allowed odd step has value drop
`p-1`, offset by one new trit, leaving `p-2>=0`. Such an odd rule
has even incoming `p>=2`. This is a genuine two-coordinate natural
certificate with typed right vectors, distinct from the earlier
four-coordinate forward feature calculation and from the old
fixed-zero-boundary search class.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|checker]]
checks every local matrix/vector inequality, not just the displayed
rank on sampled values. This calibration does not extend to `B=2`
by changing the modulus.

## A bound that needs no strict left conversion

[[theory/g2_divergence/L922_typed_coercive_word_bound/_index|L922 proves the natural-matrix boundedness criterion]].
In addition to all weak inequalities above, require each binary map
to satisfy `A_s[d,d]>=1` and `v_s[d]>=1`. Then every binary digit
increases the last coordinate by at least one. Auxiliary normalization
cannot increase (T), so every actual orbit value before the guard or
one is reached satisfies

\[
 \lfloor\log_2 x_t\rfloor
 \le R(\operatorname{binary}(x_t))
 \le R(\operatorname{binary}(n))=K(n).                \tag{B}
\]

The entire capped orbit is bounded by
`max(2,2^(K(n)+1)-1)`, including the ordinary continuation after
one. This excludes both zero-rate and positive-rate divergence.
It does not require a recurrence supply or the exclusion of bounded
cycles. A certificate for every finite `B` would therefore discharge
the whole SAT branch, with L873's author-tier identification.

At depth one the scalar maps `F_binary(z)=z+1`,
`F_ternary(z)=z+2`, `r_q=q modulo 2` already work. Their rank is
`binary count + 2 trit count + value parity`. The exact local proof
is in L922. At depth two it fails on the actual step `3 -> 5`:
`t_1 R_3 -> 2_1 R_5` increases the rank from two to three.

The same boundedness argument has a max-plus version. Take maps
on `(Z union {-infinity})^(d-1) times N`, with last coordinate
always finite and nonnegative, and use componentwise order. A map
is `F_s(z)_i=max_j(a_s[i,j]+z_j, v_s[i])`. Finite coefficients
are integers and may have either sign. Require `a_s[d,d]>=0` or `v_s[d]>=0`
for every symbol, the same weak rule comparisons in max-plus
arithmetic, and `a_s[d,d]>=1` for binary symbols. Monotonicity
and binary coercivity prove (B) exactly as before.

This version has a useful quantitative consequence. Choose `C>=1`
and `R_0>=0` bounding every finite coefficient and right-vector
entry, respectively. Then
`K(n)<=R_0+C floor(log_2 n)`. Each digit raises the maximum vector
coordinate by at most `C`, because the incoming last coordinate
is nonnegative. Before reaching one, the resulting orbit bound is

\[
 x_t<2^{R_0+1}n^C.                                  \tag{MP}
\]

Thus a parameterized max-plus construction would give a polynomial
excursion bound for each fixed cap, with constants allowed to depend
on that cap. Existence of these maps is a stronger sufficient
statement than SAT, not an equivalent rephrasing asserted here.

## The affine-terminal repair fails exactly

A tractable natural template keeps the exact prefix quotient in (C)
and varies its nonnegative affine charges and the terminal charge.
It retains every prefix but still composes additively. The tested
rank is

\[
 \sum_i (A_{s_i}p_{i-1}+C_{s_i})+
 \alpha_r x+\beta_r,                                 \tag{A}
\]

with every individual charge nonnegative on its positive residue
class. [[theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_index|L921's exact dual]]
shows, at `B=2`, that weak descent on all valid rewrites forces all
binary costs and all terminal slopes to vanish, and every left drop
to be zero. On binary words (A) has at most eight values. It can
therefore provide neither strict left termination nor the coercivity
needed in (B). This covers all real coefficients, not a finite box.

The obstruction also survives allowing signed charges when positivity
is proved by a residue-selected affine storage potential: the
potential can be moved between local and terminal charges, changing
the whole rank by the single constant at the exact left boundary.
The proof includes this reduction. It does not rule out arbitrary
globally positive signed sums or nonlinear storage.

**Post-mortem.** Adding an exact boundary charge repairs the missing
depth-one matrix calibration, but does not create an unbounded word
bound at depth two in this additive template. A larger coefficient
search, affine storage reallocation, or removal of strict left
requirements cannot fix its lack of coercivity. Retain coupling that
cannot be written as (A), or give a different global positivity proof.
L921 is not an obstruction to all word matrices.

## Coupling attempts and the remaining construction

The general typed natural class allows the coordinates to interact,
with independent matrices for all labeled digits. An exact bounded
search in dimension two, matrix and constant entries `0..3` and
right entries `0..40`, supplied neither a strict-left certificate
nor a coercive weak certificate, and supplied no infeasibility proof.
The corresponding dimension-two max-plus test used
`{-infinity,0,1,2}` throughout, with the domain conditions above;
it likewise supplied no verdict for either target. These are
unsuccessful discovery attempts, not mathematical obstructions.
The depth-one scalar weak certificate is positive in both algebras.

Negative finite max-plus coefficients are allowed by the domain
argument and remain outside that bounded natural-coefficient test.
One can search rational weights without a coefficient cutoff: a
finite rational solution scales to integer weights by a common
denominator, preserving every weak comparison and increasing the
unit binary-growth margin. This is a finite-dimensional search
method, not an existence theorem or an all-dimension decision.

**Post-mortem.** A finite search has not isolated a conflicting
inequality in the genuinely coupled class. Enlarging its box would
leave the all-depth construction unchanged. The supported choice is
to develop the weak coercive version first: it keeps the actual
integer consumer while dropping strict left descent and the stronger
cycle-exclusion requirement. Max-plus composition offers finite
maxima of path weights rather than additive prefix accounting, and
its fixed-policy inequalities use only linear arithmetic. This names
a concrete way to construct and check a candidate; it is not a
claim that a successful policy exists.

Within the mixed-word route, the next construction is a coupled max-plus or natural
family that satisfies the weak local rules and binary coercivity,
starting with an explicit depth-two instance and then a symbolic
description for every finite `B`. Its active maximizing paths or
matrix structure must be specified so that the rule inequalities
can be proved, rather than inferred from a growing census. A
divergence-specific restriction of the admissible language must be
proved on the same positive orbit if used. No such family, no
depth-two exclusion and no easier proved residual for the whole
SAT target is presently supplied.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer|canonical transducer alternative]]
removes the auxiliary inequalities entirely and supplies global
positivity through a signed maximum. Its exact integer simulation
and conditional graph criterion are held in L924. However,
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958]]
rules out coercive readouts of finite-window counts at every memory,
including arbitrary signed maxima and fixed low-residue refinements.
This does not rule out genuinely ordered matrix products.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
canonical replacement]] combines such products with direct carry
comparisons, avoiding mixed-word auxiliary inequalities. Its
depth-one calibration passes, while its depth-two and all-depth
construction remain open. Both genuinely coupled routes retain
their unproved coefficient obligation.
