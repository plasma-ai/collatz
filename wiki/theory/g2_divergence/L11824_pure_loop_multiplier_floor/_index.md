---
name: theory/g2_divergence/L11824_pure_loop_multiplier_floor
title: Pure-loop envelope transfer from an all-clock multiplier floor
desc: A complete offset-five pure-loop recoding with a positive input multiplier floor at every clock has cofinal output envelope at most 48, without a bound on loop lengths or padding.
tags: []
sources: []
id: L11824
statement: |
  Let (u_j,v_j) be an infinite concatenation of nonempty positive-three
  affine word pairs of equal lengths L_j and equal odd counts r_j>=1,
  with v_j=1^(r_j)0^(L_j-r_j) and
  F_v_j((x-5)/2)=(F_u_j(x)-5)/2 identically. Put
  P(t)=3^(O_u(t))/2^t for the complete input tape. If inf_t P(t)>0,
  then the output tape has cofinally many clocks s with
  D_v(s)=sup_(h>=0)(3*d_v(s+h)-2h)<=48, where d_v(t) is its
  initial run of ones at t. In particular all D_v are finite and
  cofinally many present-dominated clocks have d_v<=17.
  No upper bound on r_j, L_j or consecutive copies of (110,110)
  is assumed. These are formal tape assertions, not ordinary
  infinite realization or arbitrary-source coverage assertions.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# Pure-loop envelope transfer from an all-clock multiplier floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/_proof|_proof]]: A rational source shadow bounds each pure-loop product; a descending potential contradicts eventual large output envelope under an all-clock input floor.

[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/evidence/_index|evidence/]]: Local entry point for L11824, retaining exact finite inputs and fail-fast checks; infinite scope belongs to the mathematical proof.

***

The statement is the all-clock multiplier-floor implication in the
frontmatter. A pure loop has a single output odd run followed by even
steps, and preserves the offset-five half map as an affine identity.
The pair $(110,110)$ is itself a permitted loop.

**Standing.** Author-recorded by Plasma AI, tier 0. The
[complete proof](_proof.md) is not independently reviewed or formalized.
Finite tests do not supply an ordinary infinite realization.

**Role.**
[[theory/g2_divergence/L11825_pure_loop_paid_output/_index|L11825 uses this
envelope bound after constructing a paid ordinary output from a complete
input parse]]. The
[[research/g2_completed_coordinate_selection/_index|source-selection sketch]]
keeps complete-language acquisition and arbitrary-H2 coverage open.

## Roadmap

The stated conditional theorem is proved at author standing. Expanding
return-boundary products alone do not provide the required all-clock
floor. A positive ordinary divergent source does supply that floor through
its finite completed coordinate, but must still have the complete parse.

## How to verify

Read the proof and run the local entry point described in
[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/evidence/_index|the
exact evidence]]. It reconstructs only four specified loops and the four
short exceptions; it does not extrapolate a loop census.
