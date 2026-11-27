---
name: theory/g2_divergence/L10302_fixed_source_code_height
title: "Fixed-source height bounds on repeated block codes"
desc: "Integer divisibility forces a quantitative factor-complexity bound and excludes eventual Thue-Morse codes in all three guarded block maps."
tags: []
sources: []
id: L10302
statement: |
  Let p>q>=2 be coprime integers, c an integer, and let one strictly
  increasing positive integer sequence satisfy qg_(j+1)=pg_j+c+e_j,
  e_j in {0,1}. Set r=p/q, A=max(c+1,0)/(p-q), H=g_0+A.
  If equal words of integer length k>=1 occur in e at 0<=i<j, then
  q^k divides g_j-g_i and q^k<=g_j-g_i<H r^j.
  The number P_e(k) of distinct length-k factors therefore satisfies
  P_e(k)>(k log q-log H)/log r, hence liminf P_e(k)/k>=log q/log r.
  For (p,q,c)=(9,8,0),(2187,2048,0),(243,128,-9), no such infinite
  ordinary sequence can have, after a fixed finite prefix, a fixed shift of
  the Thue-Morse code or its complement. All three complete two-symbol
  languages remain open; no arbitrary-H2 coverage is asserted.
status: proved
tier: 0
depends_on: [L10300]
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:58:25Z
---

# Fixed-source height bounds on repeated block codes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10302_fixed_source_code_height/_proof|_proof]]: Integer divisibility forces a quantitative factor-complexity bound and excludes eventual Thue-Morse codes in all three guarded block maps.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is asserted.

Read the [argument](_proof.md) for the complete statement, proof and limits.

## How to verify

Read the argument and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared evidence]].
The finite tests supplement the proof; they do not establish an infinite
original-source mass bound.

## Roadmap

The stated result is complete at author scope. Its role and the remaining
quantitative gap are in the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]].
Neither L528 nor any of the three full ordinary infinite block exclusions
is proved here.
