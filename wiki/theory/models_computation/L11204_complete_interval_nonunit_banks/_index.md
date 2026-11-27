---
name: theory/models_computation/L11204_complete_interval_nonunit_banks
title: "Complete interval banks and a uniform product consumer"
desc: "Exact endpoint content yields a fixed-prime nondegenerate bank and a conditional quadratic dimension-loss threshold."
tags: []
sources: []
id: L11204
statement: |
  For the complete Thue source of L11178 put epsilon_k=popcount(k) mod 2,
  E_k=sum_(i<=k)epsilon_i, A_k=10binom(k,2)+38k+E_k,
  B_k=8binom(k,2)+30k+15+E_k and N_k=7*2^(5k+28)-51*3^(3k+15).
  Assume xi=M for one fixed positive integer M. Define
  X_K=5*3^(B_K+7)(27M+35)+sum_(k<K)2^(A_k+11)3^(B_K-B_k)N_k
  and e_K=B_K-B_(K-1), H_K=X_K/(2^11*3^e_K). For 1<=J<K the
  zero sum consisting of 3^(B_K-B_J)X_J, the terms
  7*2^(A_k+5k+39)3^(B_K-B_k) and
  -51*2^(A_k+11)3^(B_K-B_k+3k+15) for J<=k<K, and -X_K is
  nondegenerate. Its
  whole gcd is 2^(A_J+11)3^e_K. Its primitive height is H=H_K/2^A_J.
  For S={2,3,7,17}, its product P of non-S parts satisfies
  P<=(H_J/2^A_J)(H_K/2^A_K). Put alpha=4log2(3). A uniform bound
  P>2^(-C*m^2)H^(1-epsilon), with C>0, on these primitive interval
  banks at all sufficiently large lengths m=2(K-J)+2 excludes xi=M
  if 0<epsilon<5/alpha and, for some
  0<theta<1, C<[5-alpha*epsilon-(alpha-5epsilon)*theta^2]/[4(1-theta)^2].
  The maximum threshold is
  (5-alpha*epsilon)(alpha-5epsilon)/[4(alpha-5)(1+epsilon)].
  The uniform bound is a premise, not a conclusion; C=5 and epsilon=1/100
  would suffice with J/K=3/4. All original and both endpoint prices remain.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:07:08Z
---

# Complete interval banks and a uniform product consumer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11204_complete_interval_nonunit_banks/_proof|_proof]]: Exact endpoint content yields a fixed-prime nondegenerate bank and a conditional quadratic dimension-loss threshold.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|The complete source convention]]
fixes every deposit and the unchanged xi. The [proof](_proof.md) derives
the exact contents and the conditional consumer directly. The numerator
N here is undivided: f_k=2^A_k*N_k/(5*3^B_k).

**How to verify.** The proof carries the universal statement. Run
`--part interval_banks` of the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared evidence entry point]]
for all 66 intervals 1<=J<K<=12, exact content and mass bounds, and
all subset sums when K-J<=4. Those examples use explicitly changing
finite residue lifts, not an infinite ordinary original.

## Roadmap

The exact bank and implication are proved. The
[[research/models_computation/source_arithmetic_tools/mahler/interval_arithmetic|uniform interval product inequality]]
is open. Fixed-dimensional finiteness does not give its dimension constant.
