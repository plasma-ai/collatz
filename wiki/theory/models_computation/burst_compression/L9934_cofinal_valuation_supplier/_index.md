---
name: theory/models_computation/burst_compression/L9934_cofinal_valuation_supplier
title: "Cofinal short ternary-gap vectors"
desc: "The universal supplier asks for a ternary valuation gap within the complete rectangular coefficient budget."
tags: []
sources: []
id: L9934
statement: |
  For every infinite binary sequence epsilon, use C_j=sum_{i<j}epsilon_i,
  q=8/9, z=128/243, F(X)=sum_{j>=0}q^(j(j-1)/2+C_j)X^j.
  For arbitrarily large integers n there exists an integral vector
  r=(r_0,...,r_(2n)) with 0<||r||_infinity<=B_n, where
  B_n^ (n+1)=(2n+1)^n 3^((7n^3+3n^2+2n)/3), such that, for
  M=8n, Q(X)=sum r_k q^(kM)X^k and P=[QF]_(degree<=M),
  ord_0(QF-P)>=M+n+1 and v3(P(z))<v3(Q(z)). Here v3(0)=infinity.
status: open
depends_on: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:06:14Z
---

# Cofinal short ternary-gap vectors

[[theory/models_computation/burst_compression/_index|..]]

***

**Statement.** For every fixed infinite binary word $\epsilon$, put
$C_j=\sum_{i<j}\epsilon_i$, $q=8/9$, $z=128/243$, and
$F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j$. For arbitrarily large
integers $n$, there exists $r\in\mathbb Z^{2n+1}$ with

$$0<\|r\|_\infty\le\mathcal B_n,\qquad
\mathcal B_n^{n+1}=(2n+1)^n3^{(7n^3+3n^2+2n)/3},$$

such that, with $M=8n$, $Q(X)=\sum_{k=0}^{2n}r_kq^{kM}X^k$ and
$P=[QF]_{\le M}$,

$$\operatorname{ord}_0(QF-P)\ge M+n+1,\qquad
v_3(P(z))<v_3(Q(z)).$$

Here $v_3(0)=\infty$. This universal cofinal assertion is open.

**Current verification record.** Open; no proof or verification tier is claimed.

The budget is the one in [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470's original-prefix certificate]].
No paid source-avoiding vector is supplied by that theorem alone.

[[theory/models_computation/burst_compression/L9937_rationality_alternative/_index|The rationality alternative]] proves that, for each fixed word,
this cofinal assertion is equivalent to exclusion of rational values
integral at three. It is therefore stronger in its requested exclusion
than the integer-only binary-ramp application. Its relation to the whole
L528 statement is not established as strict weakness, and no keystone
standing is claimed.

## Roadmap

[[theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion/_index|The local quotient criterion]] gives sufficient quantitative
and direction-change conditions. [[theory/models_computation/burst_compression/L9938_cofinal_direction_change/_index|The cofinal direction-change assertion]]
is the concrete open input in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/_index|current sketch]].
Arbitrary-no33 and actual-H2 coverage remain separate open implications.
