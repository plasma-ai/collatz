---
name: theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound
title: A finite-height bound for the two expanding return blocks
desc: Binary short forms and exact finite recurrence give an effective lifetime under an explicit source-height and coefficient
  ceiling.
tags: []
sources: []
id: L5296
statement: Let a=3^14, N=2^22, d=a-N, B0=6867833, B1=6886265 and Delta=B1-B0. Let m_0,...,m_L be positive ordinary integers
  following L consecutive native returns f_e(m)=(a*m+B_e)/N, e in {0,1}, on the two guards of L5294; no further allowed guard
  is assumed at m_L. Put beta=-a*(d*m_0+B0)/(Delta*d) and let K be its reduced rational height. For every integer r>=1, set
  S_r=(2r+1)(2r+2)(4r+3). If (2r+1)(4r+3)<N and K*a^(2r)*S_r<N^(3r+1), then L<2r^2+3r+2. In particular an initial canonical
  original R=2^i*w, i>=3, gcd(w,6)=1, on the overlap U=3^i*w=11 mod 64 with m_0=(3U+31)/64 and R<=2^9837 satisfies L<1047629.
  This concerns only the specified consecutive return language and finite original-height range, not arbitrary orbits, all
  source heights or payment of positive exits.
status: proved
tier: 0
depends_on:
- L5294
created: '2026-10-27T00:00:00Z'
updated: 2026-10-27T23:39:47Z
---

# A finite-height bound for the two expanding return blocks

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound/_decoder_limits|_decoder_limits]]: Exact carry identities, disjoint code images and physical-word support delimit direct arithmetic-to-source conversions.

[[theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound/_proof|_proof]]: The eleven-bit endpoint loss, small-coefficient noncancellation and exact binary recurrence determine the finite range.

***

The [proof](_proof.md) is author-recorded at tier 0. It bounds visits to
one specified two-block language through a finite source range. It does
not itself pay any positive exit or cover larger originals.

**Dependency roles.** [[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|L5294 supplies the actual positive return maps and their complete native guards]].
The short-form and binary recurrence arguments are re-derived here.
[[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 is the related binary short-form construction with different parameters and endpoint convention]],
not an all-height premise. The present endpoint precision loses eleven
binary factors when the path exits its allowed guards.

## Evidence

Run `uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_arithmetic/main.py`.
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_arithmetic/_index|The exact evidence]]
recomputes the identities, finite coefficient and source ceilings, selected
contact forms, native factorization failures and code-separation tests.
It does not enumerate every source in the stated range or replace the proof.

## Roadmap

The finite-height implication is complete. An all-height actual-source
nonvanishing estimate and a consumer covering every possible exit remain open in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_return_payment|complete source-payment argument]].
[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_index|The guarded quarter absorption theorem]]
supplies one paid exit after arbitrary finite return codes, without
asserting that every exit lies in its guard.
The [decoder limitations](_decoder_limits.md) identify why the direct
carry conversion and tested factor splits do not supply that consumer.
