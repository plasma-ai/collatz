---
name: theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions
title: "Finite convergent completions with an original odd-prime guard"
desc: "Finite convergent completions with an original odd-prime guard."
tags: []
sources: []
id: L4613
statement: "For every nonempty finite shortcut parity word W ending in one and every h modulo 103, there are arbitrarily large positive integers n congruent to h modulo 103 which realize W literally and then reach a*2^J, where 1<=a<=927 is prime to three, reaches one, and J>=14. The endpoint has full depth envelope zero. Consequently every preceding full envelope is exactly obtained by propagating the finite word backwards from terminal envelope zero. The construction varies n with W and supplies no infinite ordinary realization."
status: proved
tier: 0
lean: Collatz.L4613.claim
depends_on: [L4602, L4506]
created: 2026-10-27T02:59:36Z
updated: 2026-11-23T20:33:20Z
---

# Finite convergent completions with an original odd-prime guard

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions/_proof|_proof]]: Guard-preserving ordinary completion and its finite terminal bank.

***

**Statement.** For every nonempty finite shortcut parity word W ending in one and every h modulo 103, there are arbitrarily large positive integers n congruent to h modulo 103 which realize W literally and then reach a*2^J, where 1<=a<=927 is prime to three, reaches one, and J>=14. The endpoint has full depth envelope zero. Consequently every preceding full envelope is exactly obtained by propagating the finite word backwards from terminal envelope zero. The construction varies n with W and supplies no infinite ordinary realization.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The frontmatter
is the exact statement; the [argument](_proof.md) supplies its proof and
scope. The declaration named in the `lean:` field, `Collatz.L4613.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and no independent examination is claimed,
so the card stays author-recorded (tier 0). The Lean proof uses L4506's
envelope recursion.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_index|L4602 supplies complete ordinary future-depth recognition]]. [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 supplies the depth envelope and its recursion]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/_index|The off-language exit sketch]] explains how this result changes the source-descent attempt and what remains open.

## Roadmap

The stated proposition is complete at author standing. Actual-source acquisition and cofinal bounded-full-depth exit supply remain open toward L528.

## How to verify

Read the argument. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence/_index|The shared evidence entry point]] replays the exact finite domains and states their limitations.
