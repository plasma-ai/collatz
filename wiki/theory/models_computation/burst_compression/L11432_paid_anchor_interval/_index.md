---
name: theory/models_computation/burst_compression/L11432_paid_anchor_interval
title: "The paid original-source anchor interval"
desc: "A strict terminal character and the complete prefix denominator give a uniform consumer for anchors between sixteen and twenty times the order."
tags: []
sources: []
id: L11432
statement: |
  Fix a binary word, C_j=sum_(a<j)epsilon_a, q=8/9, z=128/243 and
  F(X)=sum_(j>=0)q^(binom(j,2)+C_j)X^j. For n>=3, 16n<=M<=20n and
  2<=c<=n with epsilon_(M+1-c)>=epsilon_(M-c), put
  u_h=binom(h,2)+C_(M+h)-C_M and Lambda=ker(q^u_(i-k)) intersect Z^(2n-c+1)
  on rows 1..n and columns c..2n. For r in Lambda, with Q_r=sum r_k q^(kM)X^k,
  P_r=[Q_r F]_(<=M), E=M^2+4n^2+6M-2n and
  V=3M(M-1)/2+3M(n+1)+7(M+n+1), the pair
  (A_r,B_r)=3^E(P_r(z),Q_r(z)) is integral, has maximum absolute
  coordinate at most 5||r||_infinity 3^E, and v2(B_r F(z)-A_r)>=V.
  If r_(c+n) is odd its entire remainder is nonzero. If F(z) is one
  ordinary integer, all such odd vectors have norm exceeding
  9^(n^2+1)2^(16n^2) for all sufficiently large n, uniformly over M,c.
status: proved
tier: 0
depends_on:
  - L11430
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T08:09:14Z
---

# The paid original-source anchor interval

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11432_paid_anchor_interval/_proof|_proof]]: An interval of anchors and any negative strict-curvature terminal start feed the same original-integer consumer.

***

Fix a binary word $\epsilon$, write $C_j=\sum_{a<j}\epsilon_a$,
$q=8/9$, $z=128/243$ and
$F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j$.
Let $n\ge3$, $16n\le M\le20n$, and $2\le c\le n$ satisfy
$\epsilon_{M+1-c}\ge\epsilon_{M-c}$. Put
$u_h=\binom h2+C_{M+h}-C_M$ and
$\Lambda=\{r\in\mathbb Z^{2n-c+1}:\sum_{k=c}^{2n}r_kq^{u_{i-k}}=0,\
1\le i\le n\}$.
For $r\in\Lambda$, define

$$Q_r(X)=\sum_{k=c}^{2n}r_kq^{kM}X^k,\qquad
P_r=[Q_rF]_{\le M},\qquad
(A_r,B_r)=3^E(P_r(z),Q_r(z)),$$
$$E=M^2+4n^2+6M-2n,\qquad
V=\tfrac32M(M-1)+3M(n+1)+7(M+n+1).$$

Then $A_r,B_r$ are integers,
$\max(|A_r|,|B_r|)\le5\|r\|_\infty3^E$, and
$v_2(B_rF(z)-A_r)\ge V$.
If $r_{c+n}$ is odd, the entire remainder $Q_r(z)F(z)-P_r(z)$
is nonzero in $\mathbb Q_2$.
Consequently, if $F(z)=w\in\mathbb Z$, then for all sufficiently
large $n$, uniformly over the allowed $M,c$, every such odd vector
satisfies $\|r\|_\infty>R_n=9^{n^2+1}2^{16n^2}$.

**Current verification record.** Author-recorded, tier 0.
[The complete proof](_proof.md) keeps the original prefix, all
denominators and every tail coordinate floor. No independent or
formal verification is claimed.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/_index|Finite checks]] use three allowed anchors of
one fixed word and verify the exact original equations and odd character.

**Dependency roles.** [[theory/models_computation/burst_compression/L11430_eventual_odd_image/_index|L11430's normalized
terminal pivot argument]] supplies the unit lowest determinant and
integral cofactor valuations used in the parity calculation.
The original-pair and weighted-tail constructions are extended with
their estimates rederived explicitly in the proof.

## Roadmap

The conditional consumer is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|The open supplier]] must produce a paid odd vector
cofinally on each fixed binary word. No such existence result, actual-H2
acquisition theorem, or solution of L528 is part of this claim.
