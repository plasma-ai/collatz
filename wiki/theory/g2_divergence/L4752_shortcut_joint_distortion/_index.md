---
name: theory/g2_divergence/L4752_shortcut_joint_distortion
title: Joint distortion for the no-EE/no-EOE language
desc: An open polynomial correlation bound for a canonical ternary past and the actual dyadic future of the same positive integer.
tags: []
sources: []
id: L4752
statement: |
  With the exact G-word candidates, terminal states W_q(K), and Haar
  probabilities H_q(T) defined on this page, there exist constants C>0,
  A>=0 and b_0 such that every integer b>=b_0 with
  K_b=min{k:3^k>2^(b+1)} and 1<3^K_b/2^(b+1)<21/20 satisfies
  M_b(T)<=C*b^A*sum_{q=0}^2 W_q(K_b)*H_q(T)
  for all integers 0<=T<=b+1. Each counted past and future belongs
  to one fixed ordinary positive endpoint in [2^b,2^(b+1)).
status: open
depends_on: []
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:11:49Z
---

# Joint distortion for the no-EE/no-EOE language

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. The finite checks do not bound the constants or the last
exceptional band. The estimate retains the same integer for the real band,
ternary past and dyadic future; its right side uses formal word counts and
Haar probabilities, whose product is not asserted to be the actual count.

Let O and E denote z -> 3z/2 on even z, and z -> (z+1)/2 on odd z,
respectively. The admissible language G forbids EE and EOE. A finite word
has affine data 2^T z_end=3^o z_start+A. Append O by
(T,o,A)->(T+1,o+1,3A), and E by (T,o,A)->(T+1,o,A+2^T).
For words starting O with exactly K odd symbols, let
r_w=A*2^(-T) modulo 3^K be the least nonnegative residue.

Keep r_w if 2^b<=r_w<2^(b+1). Its state q is the number of trailing O's
capped at two. M_b(T) counts these words for which the actual future of
r_w extends the same G word for T further shortcut steps. No terminal
anchor condition is added: a final partial odd run is allowed. The
canonical inverse in L4751 proves that retained words are actual positive
histories and have distinct endpoints.

The weights and future probabilities are

```text
(W_0,W_1,W_2)=(F_K,F_(K-1),F_K), F_0=0,F_1=1,
H_q(0)=1,
H_0(T)=H_1(T-1)/2,
H_1(T)=H_2(T-1)/2,
H_2(T)=(H_2(T-1)+H_0(T-1))/2.
```

The statement below is called (JG) in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/_index|the proof sketch that uses this correlation input]].
[[theory/g2_divergence/L4751_shortcut_joint_count_consumer/_index|L4751 proves its conditional exclusion consequence]].
Neither implication supplies (JG), and neither supplies unrestricted H2
coverage.

## Roadmap

Prove the uniform bound, or construct selected bands with superpolynomial
distortion. The exact transfer and the failed L2 estimate are retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/joint_counts|the coupled count construction]].
The selected bands b=18 and b=37 satisfy the stronger unit bound in the
complete finite tests. A full hit at b=30 disproves blanket finite-band
emptiness; it does not refute this eventual phase-restricted statement.
