---
name: theory/g2_divergence/pole_excursions/L8391_ancestor_paid_closed_return
title: "A paid closed return survives the two-even ancestor floor"
desc: "A paid closed return survives the two-even ancestor floor."
tags: []
sources: []
id: "L8391"
statement: "There is an explicitly retained positive ordinary pair (n,m), with n of 17346 bits and m of 17342 bits, original n=6 mod103, m=-17+9(T^36(n)+17)/206 and 0<m<n, whose displayed 17338-step input history satisfies P_n(t)>=G2(T^t(n)) at every clock. At input clocks 14985 and 17120, the paired endpoint data (D_n,D_m,J,c,v3(x+1),G2(x)) are both (3,360,0,-203,3,27/8). Full companion depth stays at least 100 between them, K_m<(n+1)/10 through companion clock 17084, and log2 P_n increases strictly between 213 and 214. Hence no potential depending only on those endpoint data restores universal one-return monotonicity under the displayed ancestor floors. No minimum-source or infinite-orbit conclusion is asserted."
status: "proved"
tier: 0
depends_on: ["L8390", "L4646"]
created: 2026-10-27T21:49:07Z
updated: 2026-10-27T21:49:07Z
---

# A paid closed return survives the two-even ancestor floor

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L8391_ancestor_paid_closed_return/_proof|_proof]]: Exact argument with ordinary guards, controls, and limitations.

***

**Statement.** There is an explicitly retained positive ordinary pair (n,m), with n of 17346 bits and m of 17342 bits, original n=6 mod103, m=-17+9(T^36(n)+17)/206 and 0<m<n, whose displayed 17338-step input history satisfies P_n(t)>=G2(T^t(n)) at every clock. At input clocks 14985 and 17120, the paired endpoint data (D_n,D_m,J,c,v3(x+1),G2(x)) are both (3,360,0,-203,3,27/8). Full companion depth stays at least 100 between them, K_m<(n+1)/10 through companion clock 17084, and log2 P_n increases strictly between 213 and 214. Hence no potential depending only on those endpoint data restores universal one-return monotonicity under the displayed ancestor floors. No minimum-source or infinite-orbit conclusion is asserted.

**Standing.** Author-recorded proof, tier 0. The conditional hypotheses and finite scopes below are part of the statement. No independent review, Lean warrant, or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 supplies the complete G2 ancestor family]]; [[theory/g2_divergence/pole_excursions/L4646_full_depth_charge_counterexamples/_index|L4646 supplies the finite certificate of full ordinary depth]].

**Argument.** [The proof](_proof.md) gives the full deductions. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/_index|The source-descent sketch explains the remaining acquisition and coverage obligations]].

## Roadmap

The stated result is complete at author standing. The unrestricted source supplier and the negative-cycle bridge remain open at their stated scopes.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/evidence/_index|the executable evidence contract]]. The finite checks certify the named witnesses and arithmetic constants; the written arguments carry the all-parameter conclusions.
