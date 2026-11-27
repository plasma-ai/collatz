---
name: research/models_computation/base_six_costs/registers
title: "Matrix payment and correlated cone certificates"
desc: "Regular bounded-height sets constrain matrix ranks; expanding and diagonal classes fail, while proper sparse register payment remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:43:32Z
---

# Matrix payment and correlated cone certificates

The target remains convergence of every positive ordinary integer. The
[complete shortcut product and natural-tuple implication](argument.md)
reduce the construction to a natural-valued h that is weakly decreasing
on all unit edges and drops by at least one on odd unit edges. The leading
unit flag pays 9 to 14; h must pay 41 to 62 and the retained eight-odd-step
path. An unrestricted natural-valued payment is equivalent to convergence:
under convergence, take the number of odd steps remaining to one.
Necessity is unknown for the finite matrix readout with a finite cone
certificate, rather than for an arbitrary natural-valued payment.

## The universal certificate that is still missing

For nonnegative integer matrices and vectors, let

    h(n)=o M_(last digit)...M_(first digit) v.

Canonical END freezes the registers. At each state s of the complete
carry/halt/unit product, seek a finitely generated rational cone K_s in
the pair of readout vectors together with a constant coordinate t. The
three obligations are:

1. The actual initial pair (v,v,1) belongs to K_start.
2. Every permitted paired digit update maps K_s into K_next.
3. At a terminal, o*v_source-o*v_target-eta*t is nonnegative on K_s,
   with eta=1 on odd sources and zero on even sources.

For fixed matrices and generators, each inclusion is checked by expressing
the image of each generator as a nonnegative rational combination of the
target generators. Terminal forms are checked on generators. Induction
along the same canonical product path proves payment for each actual
ordinary integer. The [natural-tuple argument](argument.md) then proves
convergence conditionally on the certificate.

No completeness or synthesis-decidability claim is made for general cones.
The open link is the construction of the matrices and correlated cones.
The [sparse exclusions and binary repair](sparse_and_binary.md) give the
precise additional matrix boundaries, an all-input halving normalization,
and the unresolved two-block positive-integer exclusion GE_bin.
The [counter and tuple repairs](comparison_repairs.md) retain literal reset
failures and the unresolved lexicographic interface; neither supplies an
alternative universal certificate.

## What a bounded level can and cannot contain

[[theory/models_computation/L9492_regular_bounded_odd_height/_index|L9492]]
proves that every regular subset of H_K, the integers reaching one with
at most K odd steps, is finite in any radix not a power of two. An
infinite regular language contains a whole family A*b^(p*k)+B. Its binary
significands are dense, whereas bounded odd height confines normalized
3^K*n to a compact countable set of sums of at most K+1 signed powers.
The proof does not assume convergence outside H_K.

For a nonnegative integer matrix readout, every sublevel h<=B is regular:
truncate coordinates at B+1. A paying readout must therefore be proper on
units, with each unit sublevel finite. This excludes hiding an infinite
bounded-height input language inside a constant rank level. It does not
exclude all matrix readouts or make properness sufficient for payment.

## Expanding registers: exact verifier and analytic failure

A particularly tractable matrix form uses a finite state and

    x'=x+p*w(q,d),     p'=lambda*p,     h=x+p*tau(q),

with one fixed integer lambda>1 and nonnegative rational costs. On the
complete paired product, let Delta_e be the source-minus-target cost
charged by an edge. A suffix potential p_s satisfies

    p_start=0,
    p_s <= Delta_e+lambda*p_next-eta_e,
    p_s <= Delta_terminal,

where eta_e is one only on the first edge of an odd branch. Multiplying
the inequalities by lambda^position and telescoping proves universal
payment. These constraints are linear for a fixed state table and lambda.

They are also necessary. For each productive state take the infimum of
the lambda-weighted costs of its accepting suffixes. It is bounded below:
fix one reaching prefix, and any suffix with arbitrarily negative cost
would violate payment on a completed literal pair. The suffix infima
satisfy all interior and terminal inequalities. The actual initial payment
provides the required first-edge margins with p_start=0. With rational
data, feasibility of this finite linear system admits rational potentials.

This exact criterion is a useful special case of correlated cones, but
its intended all-edge construction is impossible.
[[theory/models_computation/L9493_expanding_register_obstruction/_index|L9493]]
excludes even state-dependent factors lambda(q,d)>1. Properness forces
the last positive charge to lie a bounded distance from the top, making
log h differ by O(1) from an additive sum of log multipliers. L9491's
correlated endpoint means then force a negative logarithmic drop on a
literal long odd chain.

The same claim excludes strictly positive integer digit matrices, using
quasi-multiplicative product norms, and diagonal nonnegative integer
matrices, using a maximum of finitely many component means. These are
separate arguments: zeros can destroy the norm estimate. For
A=diag(2,1), B=diag(1,3),

    2*|A^k B^k|/(|A^k|*|B^k|) -> 0.

Both vectors (2^k,1) and (1,3^k) have the same support but very different
block gains. A finite support flag cannot replace their unbounded ratio.
The diagonal class is nevertheless excluded by the separate component
argument. General sparse non-diagonal matrices are not excluded, including
neutral triangular updates. Commutativity alone is not a settled boundary.

## Exact tests and the remaining construction

The [retained finite searches](evidence/_index.md) distinguish three kinds
of result. Geometric readouts on 35 fixed tables at multipliers 2,3,6 give
89 exact rational full-product duals and 16 solver UNKNOWNs. An unrestricted
two-state geometric search reports UNSAT and a four-state query times out.
L9493 closes the mathematical class independently of those solver outcomes.

Two affine registers, initialized at (0,1), with nonnegative integer digit
matrix entries at most 1,2,3 or 6, report UNSAT on 61 literal sources.
The bounded encoding uses exact bit vectors wide enough to prevent all
sample overflow. These are reproducible solver reports, not an arbitrary
dimension theorem or an independently replayed UNSAT certificate.

A larger positive sum of 96 fixed triangular families gives three exact
sample fits, respectively on 61,73 and 85 sources. Each fails on fresh
literal inputs; the first new witness is 80 to 40. The next 97-source fit
is UNKNOWN after exact support repair times out. Another fit to finite
sources would still require all three universal cone obligations above.

There are nontrivial all-input halving controls within the remaining class.
The numerical readout has the invariant
source_value-2*target_value=carry*6^position on the complete seven-state,
36-edge halving product. A neutral triangular register gives
h(n)=length_6(n)^2. Its cone source_length>=target_length and
source_square>=target_square is preserved by every halving-product edge.
It fails the odd edge 5 to 8, with cost difference -3. Thus properness,
sparse matrices and universal even payment do not supply odd payment.

The next construction must couple sparse non-diagonal registers and their
unbounded relative sizes to the arithmetic carry guards. The hardest gap
is a paying readout together with a finite correlated cone family; neither
is held. An argument treating only the support of the registers, or merely
enlarging a resolved finite orbit hull, does not fill that gap. The matrix
mechanism remains first-tested and unrefuted at this general scope.

[[theory/models_computation/L9494_positive_word_product_obstruction/_index|L9494]]
excludes positive word products and
[[theory/models_computation/L9495_irreducible_weighted_track_obstruction/_index|L9495]]
excludes irreducible weighted deterministic tracks. Their hypotheses do
not classify every sparse family: the explicit
[[theory/models_computation/L9499_sparse_growth_countermodels/_index|countermodels of L9499]]
prevent unrestricted mortality and polynomial-growth inferences.
[[theory/models_computation/L9496_reset_and_binary_affine_duals/_index|L9496]]
retains exact exclusions of three specified generating cones, including
binary odd-part readers whose every halving edge is paid identically.
Arbitrary binary coefficients and dimensions remain open.

The separate necessary test
[[theory/models_computation/L9497_binary_block_integer_exclusion/_index|GE_bin]]
requires excluding a positive integer with an infinite tape in
{1101110,1110110}. Payment would telescope five odd drops per block.
[[theory/models_computation/L9498_paired_block_valuation_resets/_index|L9498]]
proves that the two individual shifted-valuation ranks have unbounded
switching resets. It excludes their stated nonnegative combined-counter
repair, not all coupled ranks or the infinite integer tape.

The native 3n-1 and 5n+1 cycles have positive total odd margins and zero
telescoping scalar difference. They defeat every proposed all-edge rank,
while allowing the partial halving controls. All retained results have
author standing; no candidate solution or strictly weaker keystone is claimed.
