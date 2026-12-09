---
name: theory/models_computation/moving_scale_hubs/L5285_summable_predecessor_mass
title: "Summable predecessor mass and a uniformly controlled finite truncation"
desc: "A countably additive predecessor potential has a known truncation error and an exact boundedness consumer without a density premise."
id: L5285
statement: "For either shortcut ternary sign let P(a)=sum_{n in B(a)}1/(n(n+1)), and P_N(a) restrict the sum to n<=N while retaining whole-future hits. Then 1/(a(a+1))<=P(a)<=1, P(a)<=P(Ta), and 0<=P(a)-P_N(a)<=1/(N+1) uniformly in a. At every nonperiodic root, P(a)=1/(a(a+1))+sum_{Tz=a}P(z). On every proper infinite backward ray, P tends to zero. Every positive integer orbit is bounded if and only if liminf over dyadic A tending to infinity of max_{A<=a<2A}P(a)=0."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:15:00Z
updated: 2026-12-09T08:08:24Z
---

# Summable predecessor mass and a uniformly controlled finite truncation

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

This is a comparison construction, not natural or lower predecessor density.
The boundedness equivalence supplies no upper estimate for the potential.
The [[research/models_computation/moving_scale_hubs/predecessor_density|density comparison]]
explains its role alongside the open Green-cost estimate.

## Proof

The weights \(w(n)=1/(n(n+1))\) sum to 1 and their tail after \(N\)
is exactly \(1/(N+1)\). The self-start \(a\) belongs to \(B(a)\),
and \(B(a)\subseteq B(Ta)\). These facts prove the first three
assertions. At a nonperiodic root the decomposition

\[
B(a)=\{a\}\mathbin{\dot\cup}
\mathop{\dot\bigcup}_{Tz=a}B(z)
\]

is disjoint: each non-root start has a unique last step before its first hit
of \(a\), and a path cannot visit two distinct immediate predecessors
without making \(a\) periodic. Summing \(w\) proves the recurrence.
It is not asserted at a cyclic root.

On a proper backward ray \(T(a_{j+1})=a_j\) with all \(a_j\) distinct,
the sets \(B(a_j)\) decrease. Their intersection is empty. After any
finite cyclic prefix, choose a nonperiodic \(a_{j_0}\). If one integer
hit every \(a_j\), its first hitting time of \(a_{j_0}\) would be
at least \(j-j_0\) for every \(j\), a contradiction. Continuity from
above for the finite measure \(\sum_n w(n)\delta_n\) gives
\(P(a_j)\to0\). Unlike a natural-density argument, no assumption
about continuity of a finitely additive density is being made.

If every orbit is bounded, fix \(N\) and take \(A\) above the maxima
of the first \(N\) orbits. No \(a\ge A\) has any of those starts
as predecessor, so \(P(a)\le1/(N+1)\), uniformly in \(a\ge A\).
Letting \(N\to\infty\) proves the window condition, in fact a full
tail limit. Conversely, an unbounded orbit from \(n_0\) crosses every
sufficiently large dyadic window. Its first crossing of \(A\) is below
\(2A\), since the ternary map sends an integer below \(A\) to an
integer below \(2A\). At that point \(a\),
\(P(a)\ge w(n_0)>0\). This contradicts the cofinal window condition.

The complete escape mass \(Q(H)=\sum_n w(n)\mathbf1_{M(n)\ge H}\)
also satisfies \(Q(H)\downarrow\sum_{M(n)=\infty}w(n)\), and
\(\sup_{a\ge H}P(a)\le Q(H)\). Thus the new potential does not
supply an arithmetic estimate missing from the complete-future count.

## Scope and verification

The proof is author-recorded, tier 0. No density existence, positivity,
independence, source theorem or verification promotion is used. Finite
truncations are computable with a certified error only after all relevant
source futures have been resolved, or their unresolved weight is added to
the error. The
[[research/models_computation/moving_scale_hubs/evidence/_index|evidence]]
does exactly this, including an explicit quinary unresolved mass.

The measure and truncation facts hold for any self-map of the positive
integers. The dyadic crossing uses ternary growth; for the quinary map use
\([A,3A)\), or the full tail supremum. No quinary upper bound or
divergence assertion follows. This equivalence is not a strictly weaker
keystone than boundedness.

## Roadmap

The stated summable predecessor-potential identities and boundedness equivalence are closed at author standing (tier 0; no independent review or Lean formalization). Supplying an arithmetic upper estimate for the potential or the Green-cost bound in [[research/models_computation/moving_scale_hubs/predecessor_density|the predecessor-density comparison]] remains open.
