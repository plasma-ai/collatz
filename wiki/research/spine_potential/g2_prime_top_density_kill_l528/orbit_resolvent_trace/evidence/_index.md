---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/evidence
title: Exact controls for orbit resolvents
desc: Integer and rational checks of complete control histories, terminal terms, formal right-limit windows and finite integer completions.
tags: []
sources: []
created: 2026-10-26T07:10:52Z
updated: 2026-10-26T07:10:52Z
---

# Exact controls for orbit resolvents

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/evidence/main.py
~~~

The full run normally takes under five seconds and uses integers and
Fractions only. There are no external inputs or cached-result dependencies.

It checks:

- The complete shortcut 3x+1 orbit from 3 and the 3x-1 cycle 5,7,10,
  their rational generating expressions, and their monomial root selectors.
- The exact 24-step 5x+1 segment from 7, ending at 68354, and its
  finite resolvent identity including the terminal monomial.
- Complete depth-one pd orbits from (4^j-1)/3 for j=1,...,24;
  exact parity traces for j=1,...,7; and the compact-interior bound
  at time argument 1/3 and value radii 1/2,3/4,7/8 for j=2,...,7.
- The first 96 stages of each L4901 family k=1,2, and the first
  256 L4902 stages with alternating permitted middle-block order:
  all shallow cuts except the final stage satisfy the pd inequalities
  to the finite horizon, and the complete zero/one windows around
  stage starts have the asserted shape.
- The first failure of literal integer parity for the prescribed real
  control started at x=3.
- Positive integer completions of the first 8,16,32,64,128,256,512
  bits of that L4902 tape, their exact parity words, lower bounds on
  their values, and their terminal resolvent terms.

These are finite checks. Infinite pd recurrence for the calibration tapes
uses their owning proofs. Natural boundaries, the local quadratic
reflection lemma, and the trace criterion use the written analytic
arguments. No finite base-five segment is classified as divergent; no
infinite seed is inferred from the sequence of positive completions.
