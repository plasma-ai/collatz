---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling
desc: |
  Constant continuations force incompatible input states in a local
  max-plus simulation at carry one. This rejects that certificate for
  the both-slope family. The argument alone does not reject its scalar
  whole-word reader.
tags: []
sources: []
created: 2026-10-21T20:38:45Z
updated: 2026-10-21T20:38:45Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling

The attempted supplier is a coercive weak rank on every locally
depth-two-guarded positive step, using the three-state rational family
in [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|the
both-slope construction]], equation (5). The proposed coupling is a
max-plus relation matrix at each exact carry and memory state, with
initial, edge and terminal comparisons as in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
criterion]], equation (2). It transfers each output path to input
paths before the remaining digits are known. The deciding test is
whether its usable input states survive both constant continuations
at carry one. They do not when both endpoint slopes exceed one.
No finite coefficient fit is used in this test.

## The exact failed coupling

Write the input-state indices as 0, 1, 2. A zero matrix is full
upper triangular with diagonal `(alpha,1,1)`, and a one matrix is
full lower triangular with diagonal `(1,1,beta)`. All displayed
entries are finite rationals and `alpha,beta>1`. Memory has one
bit. Initial rows are finite with all entries at least one, and
terminal columns are zero. The argument allows any finite supports
and arbitrary finite weights in the relation matrices.

An even-step comparison is already supplied by
`u_0 A_(0,b)>=u_b` for both bits. Retain these complete inequalities.
The obstruction below concerns the odd comparison and is independent
of those even controls and of the boundary weights.

For an odd input write `n=2p+1`, so the output is `3p+2`.
After the allowed low input prefix `110` and low output prefix
`10` have been read, the exact multiplication carry is one and
both memories are zero. This is the residue class `n=3 mod 8`,
not an arbitrary residue path. Every finite continuation followed
by a most significant one is a canonical positive allowed input;
the output includes the full terminal carry.

Let P be the relation matrix at this state. Iterating the proposed
edge inequalities along a continuation gives

\[
 A_{\rm in}(w)P_w\ \ge\ P A_{\rm out}(w),       \tag{1}
\]

entrywise. There are only finitely many comparison states, so the
finite entries of all P_w have a common finite upper bound.

For input `0^h`, the emitted output is `1 0^(h-1)`.
Starting from input state i>0, an upper triangular zero product
cannot reach state zero. Its path weight is at most `h+C`:
all its available diagonals are one and it can change state at
most twice. The left side of (1), in that row and any column,
is therefore at most `h+C'`, or is absent. On the right, a finite
entry P_ij is followed by the first lower triangular one matrix.
From every j that matrix has a finite edge to state zero. The
remaining zeroes stay there with weight alpha. Thus the column-zero
entry on the right is at least

\[
 P_{ij}+(h-1)\alpha-C''.
\]

Letting h grow contradicts (1). Consequently every usable entry
of P must lie in input row zero.

For input `1^h`, the emitted output is `0 1^(h-1)`.
Starting from input state i<2, the lower triangular one product
cannot reach state two; its path weight is at most `h+C`.
From every output state j, the first upper triangular zero matrix
can reach state two. The remaining output ones collect beta per
digit. The same argument, now in column two, forces every usable
entry of P to lie in input row two.

The two conclusions have disjoint rows, so P is entirely absent.
The initial inequality is then impossible: its output prefix row
is finite. Choosing a longer fixed low prefix does not escape the
contradiction. Its multiplication carry is zero, one or two; from
zero the input bit one reaches carry one, and from two the input
bit zero reaches carry one. The same argument applies there,
regardless of the incoming memories. If a relation at a successor
state is entirely absent, the edge inequality forces the preceding
relation to be absent as well, because every output matrix has a
finite diagonal. Propagating backward reaches the initial inequality.
This also allows any finite refinement by past input/output data:
the relation entries still have a common finite upper bound and
both constant continuations are available. No future lookahead is
part of this relation system.

Thus no relations of the proposed form certify this family at
depth two. The argument uses arbitrarily
long finite continuations, each with a positive accepting extension;
it introduces neither an infinite parity realization nor a negative
integer orbit.

## Scope and post-mortem

The attempted coupling fails because it commits an input state
before seeing whether the future continuation is predominantly
zero or one. Whole-word maximization may choose different input
paths for the two continuations. Therefore the contradiction is
not a nonexistence theorem for the ranks themselves. Complete
comparison of two determinized whole-word values remains a
different, open construction problem. Adding entries, weights,
or coefficient range to P cannot repair this local coupling.

The strict inequalities on the slopes are material. If beta=1,
the actual long `110` family has input rank `3r+O(1)` but output
bitlength at least `r log_2(9)+O(1)`, so weak coercive decrease
already fails. If alpha=1, the
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|zero-slope
obstruction L963]] applies to the persistent state-zero path.
Thus any successful rank in the specified family would need both
slopes above one, exactly the range where this local coupling fails.

The depth-one length-plus-parity calibration has unit slopes and
is unaffected. The retained failures `73 -> 110` and
`4194310 -> 2097155` test their exact coefficients; this argument
does not replace them with a claim about a divergent orbit.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|anticipatory
test]] resolves the support choice with one future bit but rejects
every finite collection of fixed-window input selectors. That page
also states a separate provisional obstruction to the same complete
scalar reader, regardless of its comparison certificate. The present
local argument does not prove or depend on that stronger assertion.

The post-mortem favors a different source of information: a positive
integral coalescence path may depend on the actual orbit and need
not transfer every internal matrix state on every continuation.
The next attempted supplier is a longer capped predecessor of an
actual future endpoint. It must supply positivity, divisibility,
the entire capped path and strict size decrease together. The
all-depth SAT exclusion and both growth cases remain open. This
argument is author-recorded by Plasma AI.
