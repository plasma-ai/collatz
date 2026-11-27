---
name: theory/models_computation/weak_proper_interpretations/L5311_full_state_order_obstruction
desc: "Monotone compositional states orienting every literal step force a constant binary pump."
tags: []
sources: []
id: L5311
statement: |
  Let F,T be monotone self-maps of a preordered set, with initial state s and binary state x(n)=A_b(n)s in left-to-right reading order. Suppose x(n)>=x(C(n)) for every n>=2, where C is shortcut Collatz. Every order-preserving real readout takes the same value on all states F^k T^2 s, k>=0. Consequently no such readout is uniformly proper on binary words.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5311_full_state_order_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

The actual finite paths 3->5->8->4 and 9->14->7 give

    Ts >= F^2 s,
    TF^2 s >= FT^2 s >= T^2 s.

Monotonicity of T applied to the first inequality gives

    T^2 s >= TF^2 s >= FT^2 s >= T^2 s.

Thus T^2 s and FT^2 s are preorder-equivalent. Repeated application of
the monotone F preserves that equivalence, so all F^k T^2 s are
equivalent. An order-preserving real readout is equal on equivalent
states. Their words are tt f^k of unbounded length, contradicting
uniform properness.

## Scope

The state-order hypothesis is essential to this argument. A scalar output
inequality after a terminal projection does not imply the internal vector
inequality and cannot be substituted for it. In particular this is not a
barrier to arbitrary matrix automata with hidden coordinates. A scalar
nondecreasing unary interpretation with its scalar state as readout does
satisfy the stated hypothesis. A state-order certificate for all eleven
mixed rules also implies the literal-step hypothesis by normalization.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
