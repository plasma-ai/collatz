---
name: theory/g1_tower/L10753_periodic_h1_source_calibration
desc: Full periodic content supplies two logarithmic-depth H1 words, while a prescribed adjacent-swap word defeats four natural completions.
tags: []
sources: []
id: L10753
statement: |
  In the shortcut 3x+1 map use B(d,g)=O^d E O E^g and bank Y=x+1.
  For a formal infinite word let theta be its compatible 2-adic bank,
  and let S_H,lambda_2 be the full-source mass and maximal-degree
  contact second minimum of L3899, with N=2n,H=N-1 and base 3^n.
  Consider the words W_2 with d_j=8+floor(log_2 j),g_j=2, and
  W_T with d_j=8+floor(log_4 j),g_j=2+(binary digit sum of j mod 2),
  for j>=1. Both satisfy recurrent H1, DIV*, bounded real source mass,
  and irrational theta. Both have cofinal lambda_2<3^n, and their
  full-order paid rate has liminf 1-log_2(3).
  For W_2 at j=2^k,k>=2, complete by B(k+8,2) repeated. Put d=k+8,
  m=(k+7)2^k-7,E=(2k+22)2^k+k-2,D=3^(d+1)-2^(d+4).
  The full numerator-denominator gcd before reduction is 3^(d+1),
  the reduced denominator is 3^(m-d-1)D, and its exact error precision
  is E. At N=2*floor(E/2), lambda_2<=256*max(2^N/3^m,3^m)<3^(N/2).
  For W_T at j=p=4^k, let T be the first p Thue--Morse bits and
  complete by complement(T) repeated. Its exact precision is
  E=((18k+217)p+6k+8)/6, and log_2 of its fully reduced ordinary
  height is K*log_2(3)+O(k), where
  K=((3k+23)p-23)/3+(k+9)(p/2+2).
  A modified word W_* has initial gap bits 110 and successive
  stages A,A,T, where A swaps the first two bits of complement(T),
  retaining d=k+8 and p=4^k. It also has H1, DIV* and bounded source.
  Completing each stage beginning by A repeated gives ordinary height H
  and exact error E_* satisfying
  (E_*-log_2 H)/(kp) -> 3-2*log_2(3)<0.
  The three clean-period repairs specified in the proof have excess
  limits 2-(3/2)log_2(3), 3-(5/2)log_2(3), 4-(7/2)log_2(3),
  all negative. These failures include the complete integer gcd.
  They concern those prescribed completions, not all possible shadows.
  These four completion failures do not decide irrationality of W_*;
  arbitrary-H1 irrationality and L527 remain open.
  Both offset signs preserve the arithmetic; multiplier five reverses
  the positive excess signs of the two successful calibrations.
status: proved
tier: 0
depends_on: [L3899, L10752]
created: 2026-10-28T19:00:00Z
updated: 2026-10-29T00:31:43Z
---

# theory/g1_tower/L10753_periodic_h1_source_calibration

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10753_periodic_h1_source_calibration/_proof|_proof]]: Complete periodic tails prove two source irrationalities and expose the exact failure of four completions on a modified word.

[[theory/g1_tower/L10753_periodic_h1_source_calibration/evidence/_index|evidence/]]: Exact full-prefix completion, reduced-height, defective-word repair and actual-root checks for two fixed H1 calibrations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
uses completed entire periods, retains the full original prefix,
and removes the complete integer gcd. Its conclusions concern two
specified infinite formal words. They do not prove L527, exclude
all H1 words, or identify finitely many integer realizers with one orbit.
The [evidence](evidence/_index.md) checks exact completion errors,
full content, controls, and the specified defective-word repairs.

**Dependency roles.**
[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|L3899 supplies the full endpoint metric comparison and conditional irrational-source rate]];
[[theory/g1_tower/L10752_complete_complement_content/_index|L10752 supplies complete complement content and the all-order swap bound]].
The [periodic-completion continuation](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/periodic_completions.md)
places the fixed-word suppliers and their tested repairs in the L527 sketch.

The complete-word construction differs from L3342's paired ramp source
and its obstruction to fixed finite additive-shift recurrences. No
irrationality of an auxiliary series is substituted for that of the
compatible original bank. The actual seed-seven root remains Y=8,
with s=7,M=1 and Delta(s)=9(s-7)/4096.

## Roadmap

The two fixed-word calibrations and four specified completion failures
are closed at author standing.
[[theory/g1_tower/L10756_modified_source_irrationality/_index|L10756 proves irrationality of the complete modified word by a separate nonperiodic construction]].
An arbitrary-H1 source-selection estimate remains open.
