---
name: research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/anchor_and_tail_limits
title: "Anchor prices, real tails and the conditional consumer"
desc: "Scoped limits of shallow-anchor rows and fractional-tail transfer, without mistaking a contradiction consumer for a supplier refutation."
tags: []
sources: []
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T07:15:36Z
---

# Anchor prices, real tails and the conditional consumer

These author-recorded deductions test inputs to the
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|whole-L528 source-exchange sketch]].
They concern specified constructors or missing hypotheses. AF remains open.

## Birth rows using full pd

The row q_t^+=(X_t+1)/P_t has leading1 at birth, is unchanged across an
odd step and increases by1/P_t across an even step.
[[theory/g2_divergence/L12994_full_pd_anchor_price_floor/_index|L12994 gives a linear complete-price floor]]
for the row born after a depth-d full-pd anchor's d odd steps and the
following even step. For bounded d it cannot supply fixed power saving at
unbounded X. The proof uses the actual whole-future pd inequality.

For distinct comparable birth rows at t and u=t+L, L>=d_t, the necessary
variable-window bounds are

    L >= (3/5)((1-eta)log2 X_u-log2 C_J),
    L-d_t <= (3/2)log2 X_u+log2 C_a.

Logarithmic windows remain possible. Overlap of these necessary bounds does
not prove the needed approximation, initial acquisition or next-cut payment.
On a divergent source with real completion, q_t^+ increases to kappa, since
q_t^+=kappa_t+1/P_t. For all sufficiently late t it is at least kappa/2,
so comparability holds with every later birth row.

For the L12993 source, actual iteration reaches1 at658. Backward propagation
from the known1,2 future computes the full envelope. There are79 full-pd
anchors of positive depth with t<149; every adjacent comparison satisfies the
floor. Among distinct birth-row pairs t<u<149 there are10,860 comparisons,
10,774 paying both bodies, and no complete prototype price. All6,118
anchor-starting comparisons satisfy the variable-window floor. Cuts104 and109
are not themselves full-pd anchors; paid arithmetic does not make them so.

## Formal H2 does not bound the real tail

Conditional on real completion for an actual divergent source, its exact tail is

    R_t=P_t(kappa-kappa_t), kappa_t=X_t/P_t,
    R_(t+1)=R_t/2 at an even step, (3R_t-1)/2 at an odd step.

[[theory/g2_divergence/L12995_formal_h2_unbounded_real_tail/_index|L12995 constructs a formal full-H2 word with unbounded R_t at depth-two anchors]],
despite P_t tending to infinity and finite real completion. Thus those formal
conditions do not imply R_t=O(1). Positive ordinary realization of that word
is not established or excluded by the construction.

For an actual divergent integer orbit,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author-recorded reciprocal bound]]
gives a weaker conclusion. Its states are distinct and
m_t=min_(i>=t)X_i tends to infinity. Apply the finite bound to every finite
tail and take the limit. With K=8/(1-2^(-1/40)),

    log(kappa/kappa_t)<=K/(3 m_t^(1/40)),
    R_t/X_t<=exp(K/(3 m_t^(1/40)))-1 -> 0.

This uses positive ordinary integer values and nonrepetition. It gives
neither absolute boundedness nor X_t=floor(P_t*kappa).

At genuine future-minimum indices m_t=X_t, this does give
R_t=O(X_t^(39/40)). The
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/carry_price_forcing|quantitative carry analysis]]
combines that subsequence bound with the paid-leading window and the
retained Matveev statement. Its resulting subpower lower bound on the
relative core product is compatible with the polynomial price allowance;
coincidence of those times with shallow anchors also remains open.

The [[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto--Lagarias--Pollington card]]
retains claims-checked, proof-unverified standing. Proposition2.1 and Lemma2.1,
pages131--132, use a fixed expanding p/q, actual fractional parts confined
by0<qt<=1, and an additional bound putting two congruent integers in[0,q),
so they are equal. This is the decisive step in equations(2.9)--(2.16).
A finite-digit affine relation alone does not supply it. The Collatz tail
switches between multipliers3/2 and1/2 and has no proved fixed short
confinement interval or floor identification. The published decoupling cannot
be applied as stated. A different nonstationary theorem is not excluded; no
source theorem is adopted here as a lemma about Collatz tails.

## The pointwise consumer does not refute AF

For fixed paid-body constants, eta0=max(eta,0)<1, K=C_v C_a^2 and B=C_J/c,
the complete primitive comparison obeys

    H<=K X^4, CS/H<=B X^(-(1-eta0)), H>=B^(-1)X^(1-eta0).

Hence CS<=B K^((1-eta0)/4)H^(1-(1-eta0)/4). Its three coordinates are
nonzero, sum to zero and have no proper vanishing subsum. Conditional on
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's recorded Corollary1]],
only finitely many such triples exist. If H0 bounds their heights, then
X<=(B H0)^(1/(1-eta0)) for every paid pair. No effective height bound or
higher standing for the external proof is inferred.

This pointwise ceiling strengthens the consumer; it does not refute a
counterexample-conditioned supplier. A valid contradiction argument may
force an object which its consumer excludes. The missing step is exactly
the source-to-object implication with one initial payment independent of
the requested horizon. The same arithmetic at native places2,5 does not
exclude native-five orbits either.

For fixed body constants and inspection horizon,
[[theory/g2_divergence/L12990_positive_h2_expanding_prefixes/_index|L12990's positive full-H2 controls]]
can start above the conditional ceiling with a longer expanding prefix.
They then have neither a paid pair nor descent inside that horizon. This
refutes that uniform finite-prefix forcing rule, not source-dependent
constants or windows, global leastness, or an eventual actual exit.

## A weaker price loses the available consumer

Keep q in[q0,4q0/3) by multiplying it by32/27 when q<9q0/8, and by8/9
otherwise. Both branches preserve the interval. Their complete CS/H are5/32
and1/9. Choosing the next cut5 or3 clocks later, respectively, keeps t-e
fixed in the dyadic leading formula.

On the same source and initial payment, twenty such edges through terminal149
pay both bodies, transport and4Jstar<X. None pays Jstar^16<=X^15. All
ratios have S0=1 and the two triples repeat. This is a first test of the
relaxation, not an AF witness. The recorded consumer needs a fixed positive
power saving. A logarithmic-saving or chain-sensitive replacement consumer
remains unproved; finite counts establish neither its existence nor its
impossibility.

The finite checks are run by
[[theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/_index|the full affine-block evidence entry point]].
The surviving joint producer is developed in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/affine_return_blocks|the affine return-block analysis]].
