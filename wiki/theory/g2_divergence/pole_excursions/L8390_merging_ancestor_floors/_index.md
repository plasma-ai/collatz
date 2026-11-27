---
name: theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors
title: "Ordinary merging-ancestor floors and inherited shortening"
desc: "Ordinary merging-ancestor floors and inherited shortening."
tags: []
sources: []
id: "L8390"
statement: "A least-completion divergent H2 source n satisfies P_n(t)>=P_V for every positive ordinary ancestor of T^t(n) with literal word V. If T^r(p)=-1 with z even steps and 2^r divides x-p, then u=(x-p)/2^z-1>0 has an all-odd (r-z)-step merge with T^r(x) and completion kappa(u)=kappa(x)/2^z whenever x diverges. The maximum inverse multiplier G2(x) over positive ordinary ancestors with at most two even predecessor steps and arbitrarily many odd predecessor steps is the maximum of the four explicitly described strip candidates."
status: "proved"
tier: 0
lean: Collatz.L8390.claim
depends_on: ["L3924", "L4506"]
created: 2026-10-27T21:49:07Z
updated: 2026-11-23T20:33:20Z
---

# Ordinary merging-ancestor floors and inherited shortening

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_proof|_proof]]: Exact argument with ordinary guards, controls, and limitations.

***

**Statement.** A least-completion divergent H2 source n satisfies P_n(t)>=P_V for every positive ordinary ancestor of T^t(n) with literal word V. If T^r(p)=-1 with z even steps and 2^r divides x-p, then u=(x-p)/2^z-1>0 has an all-odd (r-z)-step merge with T^r(x) and completion kappa(u)=kappa(x)/2^z whenever x diverges. The maximum inverse multiplier G2(x) over positive ordinary ancestors with at most two even predecessor steps and arbitrarily many odd predecessor steps is the maximum of the four explicitly described strip candidates.

**Standing.** Author-recorded proof, tier 0. The conditional hypotheses and finite scopes below are part of the statement. The declaration named in the `lean:` field, `Collatz.L8390.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and no independent examination or solution of L528 is claimed, so the card stays author-recorded (tier 0).

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies the finite completion and its lower bound kappa(n)>=n+1 on divergent ordinary orbits]]. [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 supplies the H2 predicate, which the Lean statement and proof of this claim use]].

**Argument.** [The proof](_proof.md) gives the full deductions. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/_index|The source-descent sketch explains the remaining acquisition and coverage obligations]].

## Roadmap

The stated result is complete at author standing. The unrestricted source supplier and the negative-cycle bridge remain open at their stated scopes.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/evidence/_index|the executable evidence contract]]. The finite checks certify the named witnesses and arithmetic constants; the written arguments carry the all-parameter conclusions.
