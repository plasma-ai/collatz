---
name: theory/g2_divergence/L4967_p5_lacunary_selected_consumer
title: "Selected pairs and triples on lacunary P5 bands"
desc: |
  L4967: Exact distinct-band polynomials and weighted path estimates
  reduce P5 exclusion to signed pair or triple block bounds.
tags: []
sources: []
id: L4967
statement: |
  Let b_j=floor(12*(3/2)^(j-1)), B=b_J, H_J count labels among
  b_1,...,b_J with F_b intersect P_b nonempty, and e_j(m) count
  literal edges (a,p) in the complete ordinary F_(b_j) x P_(b_j)
  with (a-p)/4=0 mod m. For r=2 or 3 put M_r(m)=sum over ordered
  distinct r-tuples of labels of the product of their e_j(m).
  Then (H_J)_r<=M_r(m). For paths m_0=4, m_(s+1)=q_s m_s,
  q_s in {9,27}, through Q_r=2^ceil(beta_r B), beta_2=19/20,
  beta_3=3/5, define epsilon_s=[M_r(m_(s+1))-q_s^(-(r-1))M_r(m_s)]_+
  and E_r=sum_s epsilon_s product_(t>s)q_t^(-(r-1)). There is an
  absolute C_r with (H_J)_r<=C_r J^r 2^(-delta_r B)+E_r,
  delta_2=1/180, delta_3=1/270. Thus E_r=o(J^r) along such paths
  excludes an infinite positive P5 orbit. The sufficient uniform local
  allowance epsilon_s<=A J^(r-1) gives H_J=O(J^(1-1/r)).
  The signed block estimate itself and the unrestricted-H2 bridge
  are not asserted.
status: proved
tier: 0
depends_on: [L1016, L4958]
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T19:56:15Z
---

# Selected pairs and triples on lacunary P5 bands

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_proof|_proof]]: Distinct literal bands preserve both coordinate exclusions;
their geometric spacing reduces the initial pair and triple mass.

***

**Standing.** Author-recorded conditional consumer, tier 0. The open
arithmetic input is not a premise established by this claim.

Use z=x+1, D={z>=4:v2(z) in {2,3}} and I_b=[2^b,2^(b+1)).
F_b requires the complete future cost b+1, including its terminal anchor
in D. P_b requires the complete positive inverse odd cost
K_b=min{k:3^k>2^(b+1)}, a current anchor in D and oldest anchor at least
four. Both sets contain ordinary integers, each counted once. The
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|fixed-source joint-hit criterion supplies eventual occupancy of these bands under infinite P5]].
The only quantitative input is the
[[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|complete-word mass estimate in L4958]].

The [proof](_proof.md) includes the exact signed polynomial. Different
band labels imply different future coordinates and different past
coordinates. No coordinate diagonal is silently restored, and every
true zero edge survives every refinement. This consumer bounds occupied
selected bands, not the total number of joint hits in all bands.

## Roadmap

Supply the weighted error estimate, or the stronger
[[theory/g2_divergence/L4968_p5_lacunary_pair_block_bound/_index|uniform pair block estimate L4968]].
The analogous triple allowance A J^2 remains open as well. The
[[theory/g2_divergence/L4970_p5_shared_past_variance/_index|shared past-variance inequality]]
supplies an explicit upper bound for E_pair, with its uniform arithmetic
estimate still open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|full-history construction states both suppliers and their separate H2 obligation]].
Neither necessity nor strict weakness against L528 is claimed.

**How to verify.** Read the proof and its cited mass estimate. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/_index|finite evidence reconstructs complete band cylinders and checks literal pairs, triples and signed polynomials]].
