---
name: theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support
desc: "Every finite binary automaton has a closed nonempty endpoint support on arbitrarily large fair expanding Collatz segments."
tags: []
sources: []
id: L5348
statement: |
  Let A be a deterministic finite automaton reading the canonical
  binary tail b(n), let H>=1 be an integer, and let delta,eta,epsilon>0
  with eta<=1. There exist a positive integer t and a nonempty set S
  of states such that, for each s in S, arbitrarily large odd positive
  integers x,y are joined by t odd shortcut Collatz steps, one even
  step, and K odd steps, all above 1; A(b(x))=s and A(b(y)) belongs to S;
  both tails are (H,delta)-fair on every interval of at least eta times
  their own length; and L(y)>=(q0-epsilon)L(x), where
  q0=2 log_2(3)/(1+log_2(3)). Fair means that each block of length
  1<=h<=H has relative frequency error at most delta from 2^(-h),
  counting the fitting windows in the interval. The same t and S
  apply to arbitrarily large witnesses, and no equality of endpoint
  states is asserted.
status: proved
tier: 0
lean: Collatz.L5348.claim
depends_on: ['L5347']
created: 2026-10-27T09:00:00Z
updated: 2026-11-17T00:21:39Z
---

# theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_proof|_proof]]: Minimum-rank suffixes, common period phases, and positive source-state support.

[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/evidence/_index|evidence/]]: Exact finite endpoint-support, prefix, suffix, period and orbit checks for three nonsynchronizing automata.

***

## Meaning

The [proof](_proof.md) uses a common suffix whose transformation has minimum
rank, a shared leading component, and matching graph-period phases. It
applies to nonsynchronizing automata. Every state in S occurs at arbitrarily
large sources, and the associated targets remain in S; exact equality of
the two endpoint states is unnecessary.

**Dependency role.** The arithmetic fairness lemma in
[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|L5347 supplies the integral fair-segment construction and its bounded-density estimates]].
The present argument adds the finite-automaton constraints without assuming
independence of endpoint states.

A conditional consequence excludes sparse counter values if they admit a
finite-state uniform fair-word rate approximation.
[[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|Finite phase transfer]] supplies that
approximation for finite floored min/max counters at author standing, as
the [[research/models_computation/weak_proper_interpretations/counter_rate_boundary|rate-boundary discussion]] states, so the consequence
excludes them. The endpoint theorem alone does not exclude sparse counters.

## Standing and verification

Author-recorded, tier 0. The proof has no independent whole-statement
examination. The declaration named in the `lean:` field,
`Collatz.L5348.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
proof follows the construction of the prose proof but replaces the bottom
component's cyclic classes and the Markov-chain lower bound by eventually
periodic reachable sets, a recurrent state and a fixed-length steering
suffix, and the random-block fairness estimate by a second-moment count; it
proves the fairness and unit-counting facts it needs and does not use the
L5347 module. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays 0.
The finite evidence checks specified identities and interfaces;
it does not certify the universal asymptotic argument or orbit boundedness.
Its checks remain active under `python -O`.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/evidence/main.py`
from the repository root. It checks 750 exact integer segments on three
nonsynchronizing automata, including their endpoint support and period phases.

## Roadmap

The stated endpoint theorem has an author proof. The rate approximation
for floored min/max counters is L8280's and is not part of this claim.
