---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/refill_supply_census/evidence/FORMULATION
title: Formulation frozen before probe
desc: The S2 formulation frozen before execution; finite-prefix scope stated.
tags: []
sources: []
created: 2026-07-29T22:21:23Z
updated: 2026-07-29T22:21:23Z
---

# Formulation frozen before probe

***

## Survey lead

`refill_supply_census`: on long genuine anchor-hop prefixes, record
\(\Phi_i=v_2(m_i+1)\), every refill
\((\Phi_{i+1}-\Phi_i)_+\), and test the proposed cheap law

\[
\sum_{i<h}(\Phi_{i+1}-\Phi_i)_+=O(\log h).
\]

The survey proposes that a difference between genuine integer orbits and the
backward-CRT word model is measurable in this census.

## Exact sharpening actually probed

Generate 10,000 deterministic anchor hops with depths
\(d_i\in\{1,2,3,4\}\) and gaps \(v_i\in\{1,2,3\}\). Construct the unique least
positive residue \(r<2^N\) whose genuine shortcut-\(T\) orbit follows the
resulting parity word of length \(N\), verify all \(N\) parity decisions, and
compute the anchor mantissas and refill sum exactly.

This is a decisive probe of the claimed **finite-prefix
genuine-versus-CRT gap**: the CRT realizer is itself a genuine positive
integer orbit for the whole bounded prefix. It is not a disproof of a theorem
quantified only over a single infinite divergent orbit; changing the prefix
length changes the realizing seed, and a seed-dependent \(O(1)\) can absorb
any one finite trace.

Negative/control sharpening: compare total positive refill with record-only
reserve growth. The latter telescopes below the maximum observed \(\Phi\);
the former need not. Conflating them would manufacture the proposed
logarithmic law.

