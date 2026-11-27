---
name: theory/g2_divergence/L4754_p5_phase_joint_distortion
title: Phase-restricted P5 joint distortion
desc: An open exact-word correlation bound sufficient for cofinal empty P5 joint bands.
tags: []
sources: []
id: L4754
statement: |
  For the P5 word count M_b(T), formal count W(K), and Haar tail p_T
  defined on this page, there exist constants C>0,A>=0,b_0 such that
  every integer b>=b_0 satisfying 1<3^K_b/2^(b+1)<21/20 obeys
  M_b(T)<=C*b^A*W(K_b)*p_T for all integers 0<=T<=b+1.
  Every retained word, boundary endpoint and actual future is tested
  on the same ordinary positive integer.
status: open
depends_on: []
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:11:49Z
---

# Phase-restricted P5 joint distortion

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open; the proposed polynomial distortion is not proved.
The selected finite tests do not warrant uniform constants.

Put D={z>=4:v_2(z) in {2,3}} and
f_d(z)=(3^d z+2^d)/2^(d+1). For a word w, write
2^T y=3^O z+E_w, with E_empty=0 and
E_wd=3^d E_w+2^(T_w+d). Let r_w be the least residue E_w 2^-T modulo
3^O. At height b set K=K_b=min{k:3^k>2^(b+1)} and enumerate words
K<=O<=K+2 with O minus their first letter strictly below K.
Keep those r_w in the band and D whose literal positive inverse follows w.
M_b(T) is their word count, with multiplicity, whose actual forward P5
history has time at least T. Count only complete blocks ending in D;
the first exit block is excluded.

If N(j) counts compositions of j into two and three, put
W(K)=N(K)+N(K+1)+N(K-1). Put p_T=1 for T<=0 and
p_T=p_(T-3)/8+p_(T-4)/16 for T>0. These are respectively a formal
word count and the Haar future probability conditional on D.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/joint_counts|exact coupled transfer]]
retains the residue, real interval and consumed dyadic digits. If the
statement holds, its negative entropy exponent makes cofinally many full
joint bands empty. Then
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 excludes an infinite positive P5 history]].
The estimate itself, and the bridge from general H2, remain open.

## Roadmap

Prove the correlation estimate without replacing the past candidates by
Haar-uniform samples. The same-integer finite tests pass the unit version
on every selected band through b=83. Small density bounds and an
unconditional unit bound fail at b=30, with witnesses in the linked
construction. Those failures do not refute the statement below.
