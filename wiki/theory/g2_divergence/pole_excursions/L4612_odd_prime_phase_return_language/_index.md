---
name: theory/g2_divergence/pole_excursions/L4612_odd_prime_phase_return_language
title: An odd-prime guard gives a paid recurrent phase language
desc: An odd-prime guard gives a paid recurrent phase language.
tags: []
sources: []
id: L4612
statement: 'Let U=11110111000, A(x)=-17+9(x+17)/206 and

  G(x)=-17+243(x+17)/206. There are exact 70-step A-to-G and 28-step

  G-to-G paired words, of respective input/output weights (40,43) and

  (17,17), displayed in the argument; U is a common self-return for

  both states. They preserve 103 | x+17. On an actual input with prefix

  B and n=6 mod103, the following guarded language pays one original

  0<m=A(T^36(n))<n: at least 65 U blocks, the entry, then repeated groups

  of at least 12 U blocks and the 28-step return, with optional further

  U repetitions. Terminal odd input guards force the literal output

  words. Every output odd run has length at most four. Hence any

  divergent ordinary source realizing the entire language has a smaller

  divergent H2 companion. The graph is not locally complete: x=189,

  G(x)=226 is integral and has full input envelope three, but neither

  available recurrent input token starts there.'
status: proved
tier: 0
depends_on:
- L4506
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# An odd-prime guard gives a paid recurrent phase language

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4612_odd_prime_phase_return_language/_proof|_proof]]: Exact argument and scope of L4612.

***

**Statement.** Let U=11110111000, A(x)=-17+9(x+17)/206 and
G(x)=-17+243(x+17)/206. There are exact 70-step A-to-G and 28-step
G-to-G paired words, of respective input/output weights (40,43) and
(17,17), displayed in the argument; U is a common self-return for
both states. They preserve 103 | x+17. On an actual input with prefix
B and n=6 mod103, the following guarded language pays one original
0<m=A(T^36(n))<n: at least 65 U blocks, the entry, then repeated groups
of at least 12 U blocks and the 28-step return, with optional further
U repetitions. Terminal odd input guards force the literal output
words. Every output odd run has length at most four. Hence any
divergent ordinary source realizing the entire language has a smaller
divergent H2 companion. The graph is not locally complete: x=189,
G(x)=226 is integral and has full input envelope three, but neither
available recurrent input token starts there.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No
independent verification or Lean warrant is claimed. The
[argument](_proof.md) gives the hypotheses, proof and limitations.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts the uniform output depth bound to H2]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/_index|The source-conditioned selection sketch]]
states the actual-source coverage gap that remains toward L528.

## Roadmap

The stated proposition is complete at author standing. It does not
supply cofinal certificates on an arbitrary divergent H2 source.

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/evidence/_index|shared evidence page]]
states the finite checks and their limitations.
