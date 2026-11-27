---
name: theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion
title: "Local quotient area and a direction-change supplier criterion"
desc: "A prefix-cut congruence lattice has a fully charged area bound; a short change of minimizing direction supplies a paid ternary gap."
tags: []
sources: []
id: L9936
statement: |
  For an infinite binary epsilon put C_i=sum_{a<i}epsilon_a, q=8/9,
  z=128/243, a_i=q^(i(i-1)/2+C_i), F(X)=sum a_i X^i, and S_i=sum_{a=0}^i a_a z^a.
  For n>=2 put M=8n, d=2n, E=68n^2+46n, V=120n^2+75n+7,
  t=q^M z, s=d(2M+5), beta=E-s, and
  rho=(2n+1)q^(40n^2+4n-1)z^(9n+1)/(1-t).
  Let K be the rational kernel of [X^(M+i)]QF=0 (1<=i<=n), where
  Q(X)=sum_{k=0}^d r_k q^(kM)X^k; put P=[QF]_(degree<=M),
  Lambda=K intersect Z^(d+1), A=3^E P(z), B=3^E Q(z),
  W0={r in K:P(z)=Q(z)=0}, and let pi be orthogonal projection
  in K_R to W0-perp. For 0<=j<=6n set H_j=j^2+4j, E_j=H_j+2C_j,
  D_j=beta-H_j, A_j=3^E(P(z)-S_j Q(z))/q^C_j,
  Lambda_j={r in Lambda:3^D_j divides A_j(r)}, Gamma_j=pi(Lambda_j).
  These are rank-two projected lattices; A_j is integral on Lambda and Gamma_j
  depends only on the bits in [j,9n). Every r in Lambda with v3(A)>=v3(B)
  lies in Lambda_j. Their Euclidean areas satisfy
  area(Gamma_j)>=8*3^(16n^2+33n+3-E_j)*(1-t)*sqrt(1-t^2)/(2n+1).
  For a reduced Gram form with rows (a,b) and (b,c) of Gamma_(3n), define
  chi=c/a-(b/a)^2. If chi<=3^(4n^2), there is an r in Lambda with
  0<||r||_infinity<=B_n and v3(A)<v3(B), where
  B_n^ (n+1)=(2n+1)^n 3^((7n^3+3n^2+2n)/3).
  For n>=4 this shape inequality follows if shortest nonzero vectors
  of Gamma_(3n) and Gamma_(3n+floor(n/4)) can be chosen nonparallel.
  Cofinal satisfaction of either condition for one fixed epsilon excludes
  rational values integral at three for its two-adic F(z).
status: proved
tier: 0
depends_on: ["L4470", "L4471", "L4474", "L9933"]
created: 2026-10-28T04:56:11Z
updated: 2026-10-28T09:04:00Z
---

# Local quotient area and a direction-change supplier criterion

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion/_proof|_proof]]: A prefix-cut congruence lattice has a fully charged area bound; a short change of minimizing direction supplies a paid ternary gap.

***

**Statement.** Fix an infinite binary word $\epsilon$, and put
$C_i=\sum_{a<i}\epsilon_a$, $q=8/9$, $z=128/243$,
$a_i=q^{\binom i2+C_i}$, $F(X)=\sum_{i\ge0}a_iX^i$, and
$S_i=\sum_{a=0}^i a_a z^a$. For $n\ge2$ put

$$M=8n,\quad d=2n,\quad E=68n^2+46n,\quad V=120n^2+75n+7,$$
$$t=q^Mz,\quad s=d(2M+5),\quad\beta=E-s,\quad
\rho=\frac{(2n+1)q^{40n^2+4n-1}z^{9n+1}}{1-t}.$$

Let $K$ be the rational kernel of $[X^{M+i}]QF=0$ for $1\le i\le n$,
where $Q(X)=\sum_{k=0}^d r_kq^{kM}X^k$, and put $P=[QF]_{\le M}$,
$\Lambda=K\cap\mathbb Z^{d+1}$, $A=3^EP(z)$, $B=3^EQ(z)$.
Let $W_0=\{r\in K:P(z)=Q(z)=0\}$ and let $\pi$ be orthogonal projection
inside $K_{\mathbb R}$ to $W_0^\perp$. For $0\le j\le6n$ define

$$H_j=j^2+4j,\quad E_j=H_j+2C_j,\quad D_j=\beta-H_j,
\quad A_j=3^E(P(z)-S_jQ(z))/q^{C_j},$$
$$\Lambda_j=\{r\in\Lambda:3^{D_j}\mid A_j(r)\},\qquad
\Gamma_j=\pi(\Lambda_j).$$

Then $A_j$ is integral on $\Lambda$, $\Gamma_j$ is a rank-two lattice depending only
on the bits in $[j,9n)$, and every $r\in\Lambda$ with
$v_3(A)\ge v_3(B)$ belongs to $\Lambda_j$. Its Euclidean area satisfies

$$\operatorname{area}(\Gamma_j)\ge
\frac{8(1-t)\sqrt{1-t^2}}{2n+1}3^{16n^2+33n+3-E_j}.$$

For a reduced Gram form with rows $(a,b)$ and $(b,c)$ of $\Gamma_{3n}$,
put $\chi=c/a-(b/a)^2$. If $\chi\le3^{4n^2}$, some $r\in\Lambda$ obeys

$$0<\|r\|_\infty\le\mathcal B_n,\qquad v_3(A)<v_3(B),\qquad
\mathcal B_n^{n+1}=(2n+1)^n3^{(7n^3+3n^2+2n)/3}.$$

For $n\ge4$ this shape inequality follows if shortest nonzero vectors
of $\Gamma_{3n}$ and $\Gamma_{3n+\lfloor n/4\rfloor}$ can be chosen
nonparallel. Cofinal satisfaction of either condition for one fixed word
excludes rational values integral at three for its two-adic $F(z)$.

**Current verification record.** Author-recorded, tier 0. No independent mathematical review or formal verification is claimed.

The containment quantifier is over the integral coefficient lattice
$\Lambda$, not rational $K$. For example, half a primitive integral vector
in the nonzero common kernel has $A=B=0$ but is not in $\Lambda$ and hence
is not in any $\Lambda_j$. This does not contradict the stated integral
containment or its proof.

The [proof](_proof.md) charges the whole congruence-image index, preserves
the original $3^E$ denominator, and uses projected vectors only for a
lower bound. It never assumes a cheap integral lift of a real direction.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 gives the original integer forms, precision, and a short nonzero evaluated pair]];
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 gives the kernel dimension and rank-two evaluation]];
[[theory/models_computation/burst_compression/L4474_real_gap_source_avoidance/_index|L4474 bounds the real Jacobian through its explicit remainder estimate]];
[[theory/models_computation/burst_compression/L9933_ternary_valuation_consumer/_index|L9933 supplies the fixed-rational consumer after a ternary gap is obtained]].

**How to verify.** Read the proof's finite-form, area, index and planar
geometry steps. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|exact quotient checker]]
verifies saturation, full indices, reduced Gram forms and finite first tests.
Those tests do not prove the cofinal hypothesis.

## Roadmap

The conditional theorem is complete at author standing.
[[theory/models_computation/burst_compression/L9938_cofinal_direction_change/_index|Cofinal direction change remains open]]; direct uniform shape
control is an alternative. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/limits|failed stronger truncation]]
and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/_index|end-to-end sketch]] specify the remaining scope.
