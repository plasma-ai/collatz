---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence
title: "Exact evidence for excursion transport"
desc: "All-time identities, explicit word maps, literal finite positive histories, and formal envelope controls."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-10-26T18:42:44Z
---

# Exact evidence for excursion transport

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence/main.py|main.py]]: ...

***

From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence/main.py
~~~

The full deterministic check uses Python integers and fractions plus the
repository's `Checker`. Expected runtime is below one minute and memory
below 2 GiB. It needs no network, solver, Lean or private input. All required
words and construction parameters are explicit in `util/`; generated
JSON goes only to ignored `output/` and is never a cached success warrant.

The first leg checks 1533 exact all-time identities over the ternary,
signed and quinary controls; 256 literal finite B histories with the
necessary terminal lookahead; the stated finite prefix of the formal
H2/H1 pair; and separate positive integer lifts of one, two and four
stages. The second checks both closed pole identities, both paid B
bridges, their control residuals, 180 ordinary positive finite histories
in all three source residues modulo three, every literal output bit,
source descent, all expanding input prefixes, formal ramp envelopes,
the twelve-state example, and the negative quarter-pole carry.

The mathematical coverage is these identities and finite domains, not an
infinite realization theorem. Finite sources vary with the horizon. The
proofs of L4550–L4555 supply every infinite implication; no search cutoff
is used as a nonexistence premise. All checks fail explicitly under Python
optimization. This is author evidence, not independent examination.
