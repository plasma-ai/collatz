---
name: theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge
desc: "Finiteness of the coefficient stopping time for every positive integer is equivalent to absence of divergent positive orbits."
tags: []
sources: []
id: L6001
statement: |
  For shortcut T, put A_t(m)=#{0<=j<t:T^j(m) odd} and
   chi(m)=min{t>=1:3^A_t(m)<2^t}, with infinity if this set is empty.
   No positive T-orbit tends to infinity if and only if chi(m)<infinity
   for every positive integer m. More precisely, every divergent orbit
   has a suffix all of whose nonempty coefficient prefixes exceed one,
   and an integer with chi(m)=infinity has a divergent orbit.
status: proved
tier: 0
lean: Collatz.L6001.claim
depends_on: [L6000]
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_proof|_proof]]: Proof of L6001: Finiteness of the coefficient stopping time for every positive integer is equivalent to absence of divergent positive orbits.

***

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies uniform finite-prefix carry control]],
which makes the multiplier walk tend to infinity on a divergent orbit.
The target identified by this equivalence is
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529's no-divergence statement]],
not full convergence: nontrivial positive cycles are a separate obstruction.
This supplies the two implications sought by the
[[research/spine_potential/no_divergent_orbit_l529/leads/chi_finiteness_reformulation/_index|coefficient-stopping reformulation]].

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md).

The declaration named in the `lean:` field, `Collatz.L6001.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the card stays author-recorded (tier 0).

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.
