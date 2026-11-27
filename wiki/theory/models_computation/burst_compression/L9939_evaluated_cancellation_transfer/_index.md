---
name: theory/models_computation/burst_compression/L9939_evaluated_cancellation_transfer
title: "Evaluated cancellation does not force a coefficient block"
desc: "An exact nonzero-image vector refutes the unrestricted transfer from three-adic evaluation cancellation to individual coefficients."
tags: []
sources: []
id: L9939
statement: |
  For every infinite binary epsilon, with q=8/9, z=128/243,
  F(X)=sum_{j>=0}q^(j(j-1)/2+sum_{i<j}epsilon_i)X^j, every n>=1,
  M=8n and every nonzero integral r=(r_0,...,r_(2n)), put
  Q(X)=sum r_k q^(kM)X^k, P=[QF]_(degree<=M), c_m=[X^m]QF.
  If ord_0(QF-P)>=M+n+1, Q(z)!=0 and v3(P(z))>=v3(Q(z)),
  then v3(c_m z^m)>=v3(Q(z)) for every M-3n<=m<=M.
  Here v3(0)=infinity. No coefficient-height restriction is imposed.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:56:11Z
updated: 2026-10-28T05:06:14Z
---

# Evaluated cancellation does not force a coefficient block

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9939_evaluated_cancellation_transfer/_refutation|_refutation]]: An exact nonzero-image vector refutes the unrestricted transfer from three-adic evaluation cancellation to individual coefficients.

***

**Statement (refuted).** For every infinite binary word $\epsilon$, put
$q=8/9$, $z=128/243$ and
$F(X)=\sum_{j\ge0}q^{\binom j2+\sum_{i<j}\epsilon_i}X^j$.
For every $n\ge1$, $M=8n$, and nonzero $r\in\mathbb Z^{2n+1}$, put
$Q(X)=\sum_{k=0}^{2n}r_kq^{kM}X^k$, $P=[QF]_{\le M}$, and $c_m=[X^m]QF$.
The proposed implication is

$$\operatorname{ord}_0(QF-P)\ge M+n+1,\quad Q(z)\ne0,\quad
v_3(P(z))\ge v_3(Q(z))$$

implies $v_3(c_mz^m)\ge v_3(Q(z))$ for every $M-3n\le m\le M$.
Here $v_3(0)=\infty$, and no coefficient-height restriction is imposed.

**Current verification record.** Author-recorded, tier 0. No independent mathematical review or formal verification is claimed.

The [refutation](_refutation.md) retains a nonzero evaluated pair at
order four. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|exact checker]] reads its
complete vector and prefix from the retained witnesses and recomputes
the original equations and all valuations.

## Roadmap

The unrestricted statement is refuted. A version with a paid bound and
nonzero evaluation is not refuted by this witness. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/limits|carry analysis]] explains why transporting the
two-adic Newton-polygon argument to three also fails.
