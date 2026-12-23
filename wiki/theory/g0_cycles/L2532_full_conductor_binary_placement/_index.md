---
name: theory/g0_cycles/L2532_full_conductor_binary_placement
desc: "Open full-conductor and primitive-rank selector for binary targets of singular V-block sources."
tags: []
sources: []
id: L2532
statement: |
  Write P=(1,2), E=(2), V_r=(1,1)(2,1)^{r-1}(3), and W_r=P^r E.
  For every primitive word u=V_{r_1}...V_{r_N}, r_i>=1, let R=sum r_i,
  K=2R+N, A=3R+2N, D=2^A-3^K>0, and G=gcd(D,rho_u), where
  rho_w=sum_i 3^{length(w)-1-i} 2^{w_0+...+w_{i-1}}. Assume that
  G does not divide rho_{W_{r_1}...W_{r_N}}. Then there exist nonnegative
  t_1,...,t_N of sum R such that v=P^{t_1}E...P^{t_N}E satisfies
  G | rho_v and its positive rational 3x+1 cycle has strictly smaller
  rank (primitive odd period, maximum odd phase) than the cycle of u.
status: open
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-22T21:08:03Z
---

# theory/g0_cycles/L2532_full_conductor_binary_placement

[[theory/g0_cycles/_index|..]]

***

The statement asks for all of G, including other primes and higher
powers of seven. It is a rational-source statement stronger in domain
than the desired ordinary-source construction; its relation to the
whole cycle statement is unknown. No claim of strict weakening or
keystone status is made.

**Standing.** Open. A complete finite test covers 89,312 singular
primitive sources and 6,007,232 binary target necklaces with no failure.
None of the tested sources is an ordinary unit-offset source. The
[[research/g0_cycles/higher_support_literal_descent/evidence/_index|evidence page]]
states the exact cells, algorithms, reproducible command and limits.

## Why this is the missing arithmetic

With the same determinant D, a cycle's reduced conductor is
$q_w=D/\gcd(D,\rho_w)$. Consequently $G\mid\rho_v$ is exactly
$q_v\mid q_u$. An ordinary source has $G=D$, so this condition would
give an ordinary target. Since R is positive, a candidate binary word
contains a 1 and cannot be the trivial all-2 cycle.

For aligned V and W words the elementary affine dictionary
$h_0(x)=(7x+2)/9$ gives

$$
9\rho_V=7\rho_W+2D,\qquad
G_V=\gcd(D,7G_W).
$$

Here D is coprime to 3, so multiplication by nine does not alter the
gcd. The direct reverse dictionary therefore loses exactly one factor
of seven when it fails. In particular its conductor is exactly seven
when the V source is ordinary and the reverse map is not ordinary.
The [[research/g0_cycles/higher_support_literal_descent/_index|descent sketch]]
derives the dictionary and its rank bound, and explains the separate
gap between this grammar and arbitrary sources.

## Roadmap

Prove a placement theorem preserving all of G and a strict rank bound,
or exhibit a source refuting it. The
[[research/g0_cycles/higher_support_literal_descent/repairs|grouped-reset examples]]
rule out replacing full divisibility by a congruence modulo seven or
minimizing the real peak without a conductor constraint. Even a proof
would leave arbitrary-source coverage open.

The [[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|rank-guarded reset criterion]]
is sufficient. Source heights bound allowed reset displacements,
and one modular sum tests their full conductor. In the 109 selected
tests of L2535, allowing a value two where the height permits it
repairs all 21 binary displacement failures. For the
[[theory/g0_cycles/L2536_height_guarded_placement_count/_refutation|two period-58 sources in L2536]]
the sum never vanishes within the height bounds, yet the same
unrestricted placement lowers the rank of both.
