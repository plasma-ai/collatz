---
name: theory/g2_divergence/L10277_mersenne_pair_reset
title: Exact all-weight quality collapse after a Mersenne pair reset
desc: A full-pd ordinary witness satisfies the original prefix floor but loses every useful weight after local endpoint advancement.
tags: []
sources: []
id: L10277
statement: |
  Let m>=6, m=6 modulo 16, and n=2^m-1. All T iterates
  through time m+4 are at least n. The original pair at cuts
  (m-1,m+3) and weight d=1 has primitive row (-1,-1),
  precision m and quality 2^(m-1). At cuts (m,m+4), over every
  integer dyadic weight d, the unique maximum primitive quality
  occurs at d=2 and equals
  2^(m+4)/(2*3^(m-2)-2^m). Its primitive row is
  (3^(m-2),3^(m-2)-2^m) and its precision is m+4.
  This maximum tends to zero and is below one for m>=22.
  For m=22 the four cuts (21,25,22,26) are all present-dominated:
  with d(x)=v2(x+1) and D(x)=max_{u>=0}(3*d(T^u x)-2*u),
  their (d,D) labels are (1,3),(2,6),(0,0),(1,3).
  No divergence or uniform present-domination over m is asserted.
status: proved
tier: 0
depends_on: [L4913]
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:00:54Z
---

# Exact all-weight quality collapse after a Mersenne pair reset

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10277_mersenne_pair_reset/_proof|_proof]]: Complete author argument with original-height costs and the precise scope of the obstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at its stated scope. No independent examination or formal verification is asserted.

**Dependency.** [[theory/g2_divergence/L4913_original_pair_content/_index|L4913]] supplies the original pair content used in this argument.

**How to verify.** Read the proof and replay the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|finite exact evidence]], including the original floor and full-future labels where claimed. Computation does not certify the universal proof or raise its standing.

## Roadmap

The stated proposition is complete at author standing. Its scope leaves source-dependent unbounded reselection open in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|whole-target pair sketch]]. No divergent positive orbit is excluded by this proposition alone.
