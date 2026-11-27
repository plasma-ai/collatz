---
name: theory/models_computation/weak_proper_interpretations/L5310_order_independent_properness_obstruction
desc: "Every order-independent weak mixed-word value fails uniform binary properness."
tags: []
sources: []
id: L5310
statement: |
  Let V be a finite real function on {f,t,0,1,2}* depending only on the five letter counts. If V is nonincreasing at every canonical occurrence of the eleven rules of L5300, then V is not uniformly proper on binary words. No dimensional, continuity, polynomial, or positivity hypothesis is imposed.
status: proved
tier: 0
depends_on: ["L5300"]
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5310_order_independent_properness_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 supplies the rules and finite conversion chain]].
Write u~v when the two words have the same counts. In any fixed context,

    f1 -> 0t ~ t0 -> 1t ~ t1 -> 2f ~ f2 -> 1f ~ f1.

Every weak inequality on this cycle is equality. In particular
V(1wf)=V(1wt) for every mixed word w; the equality is the t1->2f
inequality combined with the f2->1f equality in that same context.

Define W(w)=V(1w). It is order-independent and inherits all eleven weak
rules. A/D act after the added marker. For B, permute the marker to the
right, apply the original B rule at the left boundary, and permute back.
If V were uniformly proper on binary words, so would W be, since

    W(w)=V(1w)>=V(ffw)

by L1->Lff, and ffw is binary of length |w|+2.

The equality above allows changing any binary letter of W, so W on binary
words depends only on length. Put a_N=W(f^N)=W(t^N). Terminal f deletion
gives a_N>=a_(N-1). The finite t^N conversion gives

    a_N>=a_(g(N)),   g(N)=floor(log_2(2*3^N-1))>N  (N>=1).

Monotonicity forces equality throughout each interval [N,g(N)]. Iteration
of g from 1 gives unbounded endpoints, so a_N=a_1 for every N>=1. This
contradicts properness of W.

## Consequences and limits

Commuting ordinary letter matrices make their scalar word value
order-independent, including singular matrices and signed coefficients.
Commuting state matrices followed by any readout are likewise excluded.
Simultaneously triangular matrices need not commute and are not excluded
by this theorem. All numeral comparisons are finite and use the actual
leading 1; neither a density argument nor formal subtraction of letter
counts replaces the marked-word construction.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
