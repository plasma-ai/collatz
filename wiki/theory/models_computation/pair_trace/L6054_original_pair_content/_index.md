---
name: theory/models_computation/pair_trace/L6054_original_pair_content
desc: "Two actual original rows have explicit complete coefficient content and nonzero evaluation on a nonperiodic orbit."
tags: []
sources: []
id: L6054
statement: |
  Let R_i(z)=3^s_i z+C_i and R_j(z)=3^s_j z+C_j be actual
  shortcut-three-map prefix rows of one positive n at 1<=N_i<N_j.
  For k_i,k_j>=0 set K_i=N_i-1+k_i and K_j=N_j-1+k_j,
  H=2^K_j R_i-2^K_i R_j. If the orbit is not eventually periodic,
  H(n) is nonzero whenever H is a nonzero coefficient row.
  For O=s_j-s_i>0, L=N_j-N_i, intervening carry C_v,
  d_+=max(K_j-K_i,0), d_-=max(K_i-K_j,0),
  D=2^d_+-2^d_-3^O, B=D C_i-2^(N_i+d_-)C_v,
  q=min(s_i,v3(B)), e=min(v2(D),v2(B)), and
  g0=gcd(oddpart(abs(D)),C_v), the full coefficient content of H is
  2^(min(K_i,K_j)+e)3^q g0. For B=0 use q=s_i and e=v2(D).
  When H(n)!=0, the exact primitive quality, the power of two dividing
  its primitive evaluation divided by its primitive coefficient l1-height,
  is formula (21) of the proof.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:58:00Z
updated: 2026-12-04T04:10:01Z
---

# theory/models_computation/pair_trace/L6054_original_pair_content

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6054_original_pair_content/_proof|_proof]]: Two actual original rows have explicit complete coefficient content and nonzero evaluation on a nonperiodic orbit.

[[theory/models_computation/pair_trace/L6054_original_pair_content/evidence/_index|evidence/]]: Check complete original pair content and the guarded three-row nonvanishing counterexample.

***

The [proof](_proof.md) states the complete conventions, integer inputs, and scope. Standing is author-recorded, tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains how this result constrains the still-open fixed-source JOIN construction.

[[theory/g2_divergence/L4913_original_pair_content/_index|L4913 (tier 0) states the same content formula in another normalisation]]: one integer `d` in the place of `K_j - K_i`, the common power of 2 removed, an odd `n`, and the nonvanishing stated for a divergent orbit. For an orbit of positive integers that is the hypothesis used here in other words: an orbit that is not eventually periodic takes each value at most once, so it leaves every finite set for good.

## Roadmap

The stated result is established at author standing. The original-source supplier, the signed annular estimate and nontrivial positive-cycle exclusion remain open. The claim does not supply a universal gaining head.
