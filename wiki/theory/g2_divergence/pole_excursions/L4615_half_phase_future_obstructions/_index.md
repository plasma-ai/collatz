---
name: theory/g2_divergence/pole_excursions/L4615_half_phase_future_obstructions
title: "A fixed half-phase palette does not bound the complete output future"
desc: "A fixed half-phase palette does not bound the complete output future."
tags: []
sources: []
id: L4615
statement: "Let B and U be the displayed original prefix and negative -17 cycle word, P0=3^23/2^36 and mu=2187/2048. For c in {-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34}, put H_c(x)=c+(x+17)/2. On guarded U histories each H_c intertwines U with the corresponding cycle rotation and K_(m_c)(11k)=(P0/2)K_n(36+11k)+(c+9)/mu^k for m_c=H_c(T^36(n)). There are arbitrarily long finite positive ordinary histories, with all displayed original input prefixes paid and 0<m_c<n, whose full input envelope at a selected cut is bounded by 36 but all eleven corresponding output envelopes are at least 33r-316. The single phase H_-17 also has the explicit -47 shadow family with full input D=12 at forty U cuts and output lower bounds 9r-878+22k. Thus this fixed palette does not provide a uniform same-cut full-envelope bound; later exits remain unexcluded."
status: proved
tier: 0
depends_on: [L4602, L4612, L4613]
created: 2026-10-27T02:59:36Z
updated: 2026-10-27T03:08:42Z
---

# A fixed half-phase palette does not bound the complete output future

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4615_half_phase_future_obstructions/_proof|_proof]]: Whole-cost half-phase failures and the precise later-exit escape.

***

**Statement.** Let B and U be the displayed original prefix and negative -17 cycle word, P0=3^23/2^36 and mu=2187/2048. For c in {-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34}, put H_c(x)=c+(x+17)/2. On guarded U histories each H_c intertwines U with the corresponding cycle rotation and K_(m_c)(11k)=(P0/2)K_n(36+11k)+(c+9)/mu^k for m_c=H_c(T^36(n)). There are arbitrarily long finite positive ordinary histories, with all displayed original input prefixes paid and 0<m_c<n, whose full input envelope at a selected cut is bounded by 36 but all eleven corresponding output envelopes are at least 33r-316. The single phase H_-17 also has the explicit -47 shadow family with full input D=12 at forty U cuts and output lower bounds 9r-878+22k. Thus this fixed palette does not provide a uniform same-cut full-envelope bound; later exits remain unexcluded.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed. The [argument](_proof.md) supplies the exact scope.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_index|L4602 supplies complete ordinary future-depth recognition]]; [[theory/g2_divergence/pole_excursions/L4612_odd_prime_phase_return_language/_index|L4612 supplies the original paid entry and its literal guards]]; [[theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions/_index|L4613 supplies ordinary completions with a zero terminal envelope]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/_index|The off-language exit sketch]] explains how this result changes the source-descent attempt and what remains open.

## Roadmap

The stated proposition is complete at author standing. Actual-source acquisition and cofinal bounded-full-depth exit supply remain open toward L528.

## How to verify

Read the argument. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence/_index|The shared evidence entry point]] replays the exact finite domains and states their limitations.
