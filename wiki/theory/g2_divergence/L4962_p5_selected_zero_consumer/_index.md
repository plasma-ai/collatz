---
name: theory/g2_divergence/L4962_p5_selected_zero_consumer
title: "Selected-zero matching consumer for P5"
desc: |
  L4962: Exact selected-phase polynomials and a coarse-cut refinement
  inequality give a conditional sublinear P5 count, with uniformity open.
tags: []
sources: []
id: L4962
statement: |
  For the complete ordinary P5 sets F_b,P_b defined below, let nu_B(m)
  count ordered triples of edges (b,a,p), with distinct future coordinates
  and distinct past coordinates, each satisfying (a-p)/4=0 modulo m.
  Then (S_B)_3<=nu_B(m), where S_B=sum_(3<=b<=B)|F_b intersect P_b|,
  and nu_B(m)=(S_B)_3 for m>=2^(B-2). The weighted rook polynomial
  G_q defined in the proof satisfies G_q(0)=nu_B(m) and
  G_q(1)=q^3 nu_B(qm), retaining both coordinate exclusions.
  There is an absolute C such that every path m_0=4,
  m_(j+1)=q_j m_j, q_j in {2,3,9,27}, to
  m_T>=2^ceil(9B/10), with e_j=[nu_B(m_(j+1))-q_j^(-2)nu_B(m_j)]_+
  and E=sum_j e_j product_(s>j)q_s^(-2), obeys
  (S_B)_3<=C 2^(-B/10)+E. If every B admits such a path with
  e_j<=A B^2, then S_B=O(B^(2/3)), and no infinite positive P5 orbit
  exists. The geometric toll constants are 4/3 for these paths and
  81/80 when every q_j is 9 or 27. A weighted E=o(B^3) also suffices.
  No uniform arithmetic estimate or unrestricted-H2 bridge is asserted.
status: proved
tier: 0
depends_on: [L1016, L4958]
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T15:02:25Z
---

# Selected-zero matching consumer for P5

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4962_p5_selected_zero_consumer/_proof|_proof]]: L4962: Partition inclusion-exclusion gives the exact weighted polynomial;
word entropy and weighted iteration give the conditional coarse-cut bound.

***

**Standing.** Author-recorded conditional proof, tier 0. Neither P5
exclusion nor L528 is proved. No independent review or classification
as a strictly weaker keystone is claimed.

**Conventions.** Write z=x+1>=4 and D={z:v2(z) in {2,3}}. A depth-d
block is f_d(z)=(3^d z+2^d)/2^(d+1), with inverse
g_d(z)=2^d(2z-1)/3^d. In I_b=[2^b,2^(b+1)), F_b requires a complete
future through shortcut cost L_b=b+1 and a terminal anchor in D.
P_b requires a positive inverse history of odd cost at least
K_b=min{k:3^k>2^(b+1)}, with oldest anchor at least four and current
anchor in D. Every affine deposit and literal interval guard is retained;
integers are deduplicated before counting. Cross-role equalities are allowed.

**Dependency roles.**
[[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958 supplies the complete-word upper bound with exponent below 17/30]];
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 converts a sublinear band count into fixed-source P5 exclusion]].
The [proof](_proof.md) derives the selected-phase identities and coarse cut.

Unlike the matching count in L4957, this count keeps only the specified
translation residue zero. It need not bound multiplicities of other
translations. It nevertheless retains every triple of actual intersections.

## Roadmap

The conditional implication is complete at author standing. The
[[theory/g2_divergence/L4963_p5_selected_block_bound/_index|open block supplier states the remaining uniform arithmetic estimate]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/_index|research account gives the signed repair and its finite failures and tests]].
The unrestricted fixed-source H2 bound in L4954 remains a separate obligation.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/_index|exact CRT and literal-matching evidence]].
Those finite checks establish no uniform bound.
