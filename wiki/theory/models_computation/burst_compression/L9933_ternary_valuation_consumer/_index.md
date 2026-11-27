---
name: theory/models_computation/burst_compression/L9933_ternary_valuation_consumer
title: "A ternary valuation gap for the original integer form"
desc: "A unique finite three-adic minimum supplies nonvanishing; cofinal paid gaps exclude fixed rational values integral at three."
tags: []
sources: []
id: L9933
statement: |
  Let epsilon be an infinite binary sequence, C_j=sum_{i<j}epsilon_i,
  q=8/9, z=128/243, a_j=q^(j(j-1)/2+C_j), F(X)=sum a_j X^j,
  and S_j=sum_{i=0}^j a_i z^i. For n>=1 put M=8n, d=2n,
  E=68n^2+46n and V=120n^2+75n+7. Let r be a nonzero integral vector,
  Q(X)=sum_{k=0}^d r_k q^(kM)X^k, P=[QF]_(degree<=M), and
  ord_0(QF-P)>=M+n+1. Set A=3^E P(z), B=3^E Q(z),
  E_*=M^2+4M+d^2+d+2C_(M-d),
  Delta_k=d^2+d+2C_(M-d)-k^2-k-2C_(M-k), and v3(0)=infinity.
  If mu=min_{r_k!=0}(v3(r_k)+Delta_k) is attained uniquely, then
  v3(A)=E-E_*+mu and v3(B)>=v3(A)+(M-d)^2+4(M-d)+2C_(M-d).
  More generally v3(A)<v3(B) implies A-wB!=0 for every rational w
  with v3(w)>=0. For one fixed epsilon, cofinal such vectors with
  V-log2(5||r||_infinity 3^E) tending to infinity imply that the two-adic
  value F(z) is not a rational number integral at three.
status: proved
tier: 0
depends_on: ["L4470"]
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:06:14Z
---

# A ternary valuation gap for the original integer form

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9933_ternary_valuation_consumer/_proof|_proof]]: A unique finite three-adic minimum supplies nonvanishing; cofinal paid gaps exclude fixed rational values integral at three.

***

**Statement.** Fix an infinite binary word $\epsilon$, and set
$C_j=\sum_{i<j}\epsilon_i$, $q=8/9$, $z=128/243$,
$a_j=q^{\binom j2+C_j}$, $F(X)=\sum_{j\ge0}a_jX^j$, and
$S_j=\sum_{i=0}^j a_i z^i$. For $n\ge1$ put
$M=8n$, $d=2n$, $E=68n^2+46n$ and $V=120n^2+75n+7$.
Let $r\in\mathbb Z^{d+1}\setminus\{0\}$, with

$$Q(X)=\sum_{k=0}^d r_kq^{kM}X^k,\qquad P=[QF]_{\le M},
\qquad \operatorname{ord}_0(QF-P)\ge M+n+1.$$

Set $A=3^EP(z)$, $B=3^EQ(z)$, and $v_3(0)=\infty$. Define

$$E_*=M^2+4M+d^2+d+2C_{M-d},\quad
\Delta_k=d^2+d+2C_{M-d}-k^2-k-2C_{M-k}.$$

If $\mu=\min_{r_k\ne0}(v_3(r_k)+\Delta_k)$ is attained uniquely, then

$$v_3(A)=E-E_*+\mu,\qquad
v_3(B)\ge v_3(A)+(M-d)^2+4(M-d)+2C_{M-d}.$$

More generally, $v_3(A)<v_3(B)$ implies $A-wB\ne0$ for every rational
$w$ with $v_3(w)\ge0$. For one fixed word, cofinal such vectors with
$V-\log_2(5\|r\|_\infty3^E)\to\infty$ imply that the two-adic
value $F(z)$ is not a rational number integral at three.

**Current verification record.** Author-recorded, tier 0. No independent mathematical review or formal verification is claimed.

The [proof](_proof.md) uses valuations of finite rational partial sums;
it does not assign a three-adic value to the infinite series.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the original denominator, height and two-adic precision]].

**How to verify.** Read the finite-minimum and integer-divisibility proof.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|exact evidence]] replays the retained
cone-failing vector and tests the valuation formulas without removing any
prefix cost.

## Roadmap

The stated implication is proved at author standing. [[theory/models_computation/burst_compression/L9934_cofinal_valuation_supplier/_index|The cofinal short-vector supplier remains open]];
the valuation condition is an alternative to the real-gap condition, not
a proved weaker hypothesis. The two conditions must not be identified.
