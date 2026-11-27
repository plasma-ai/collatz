---
name: theory/g2_divergence/L4051_rational_boundary_countermodels
title: Countermodels to rational-bound-only boundary estimates
desc: Positive integer P5 histories with a uniform bound against every rational target violate weakened future bounds when the exact power equality is omitted.
tags: []
sources: []
id: L4051
statement: |
  For a reduced rational alpha=p/q with q>0 put H(alpha)=max(|p|,q).
  There is an absolute integer B0>=4 and an absolute c>0 such that,
  for every real B>=B0 and all sufficiently large integers K,
  at least c*3^(0.40K) positive integers U satisfy 3^K<=U<3^(K+1),
  U=1 mod 22, Z=7(U-1)/22 in D={z>=4:v_2(z) in {2,3}},
  fut(Z)>=ceil(4(K-2)/3), and
  v_2(U-alpha)<=B*max(log_2 H(alpha),1) for every rational alpha!=U.
  Here fut counts actual complete blocks f_d(z)=(3^d z+2^d)/2^(d+1),
  with d=v_2(z), whose departure and terminal anchors are in D;
  the exit block is excluded. Either initial depth may be prescribed.
  These integers have the signed banks and positive terminal terms of
  L4050. In addition there are explicit non-power witnesses satisfying
  the same hypotheses with B=12: at (a,k)=(40806,122420), k=3a+2,
  one has 3^k<=U<3^(k+1), 194030 seed bits and fut(Z)=163224=4a;
  at (a,k)=(1006,3020) one has 4786 seed bits and fut(Z)=4786.
  Both have initial depth three. The witnesses have v_3(U)=1 and 0,
  respectively, so neither satisfies U=3^k. Their exact integers are
  the strong_fake.json and weak_fake.json inputs of the linked evidence.
status: proved
tier: 0
depends_on:
- L4050
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Countermodels to rational-bound-only boundary estimates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4051_rational_boundary_countermodels/_proof|_proof]]: Disjoint P5 cylinders survive deletion of excessively close rational approximants, and exact two-dimensional lattices certify two retained integers.

***

**Standing.** Author-recorded proof and exact computational witnesses by
Plasma AI, tier 0. The asymptotic counting argument and the lattice certificate
are in the [proof](_proof.md). Neither the true power family nor its desired
future bound is refuted.

**Dependency roles.**
[[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_index|L4050]]
supplies the banks, positive endpoints, and independence of the frozen targets
for these actual ordinary integer histories. The countermodels omit the
specific equality U=3^k, hence omit its exact root ancestry.

The comparison bounds v_2(U-alpha) for every rational alpha other than U.
It includes numerical inequalities at all frozen targets, but it does not
replace the full arithmetic content of a logarithmic-form theorem for other
variables. In particular it is not an impossibility theorem for every use of
Bugeaud-Laurent or for a new multi-equation argument.

## Roadmap

The restricted countermodel statements are proved at the stated standing.
There is no asymptotic displayed-threshold countermodel theorem here. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|exact-power repair]]
retains arithmetic absent from these examples and remains open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|evidence entry point]].
It reconstructs each full integer future and its uniform rational certificate
from the two retained hexadecimal integer witnesses. Saved certificate
metadata is compared with fresh calculations and is never used as proof.
