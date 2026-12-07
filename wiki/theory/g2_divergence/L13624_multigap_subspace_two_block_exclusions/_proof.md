---
name: theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_proof
desc: |
  Proof of L13624: reduction via L13593 clause (a) to S_inf = sum t_k,
  construction of primitive (m + 2)-dimensional integer vectors x_K with
  determinant +-1 rational linear forms at S = {infinity, 2, 3}, exact
  S-product cancellation, Subspace Theorem hyperplane confinement, 2-adic
  ultrametric elimination via growing gaps, and deduction for arbitrary
  liminf I_(k + 1)/I_k > 1.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_proof

[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|..]]

***

## Proof of (a): multi-gap $S$-adic Subspace irrationality

By [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593 clause (a)]],

$$x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) S_\infty \qquad \text{in } \mathbb{Q}_2,$$

where $r_a = 2^{L_a} / 3^{O_a} \in (0, 1)$, $x^*_0 \ne x^*_1$, and

$$S_\infty := \sum_{k=0}^\infty t_k \in \mathbb{Z}_2, \qquad t_k := r_0^{I_k - k} r_1^k = \frac{2^{Q_k}}{3^{P_k}}.$$

Hence $x(c) \in \mathbb{Q} \iff S_\infty \in \mathbb{Q}$. Suppose for
contradiction that $S_\infty = P / Q \in \mathbb{Q}$ in lowest terms
with $Q \ge 1$ odd (since $S_\infty \in \mathbb{Z}_2$). Put
$S_K := \sum_{k=0}^K t_k$ and $\rho := \max(r_0, r_1) \in (0, 1)$. In
$\mathbb{R}$, $0 < S_K < 1 / (1 - \rho)$ for every $K \ge 0$, and
$3^{P_K} S_K \in \mathbb{Z}$ because $P_k$ is strictly increasing.

### Step 1: primitive integer vectors and linear forms on $S = \{\infty, 2, 3\}$

For each $K \in \mathcal{K}$, define the integer vector
$\mathbf{x}_K = (x_{-1}, x_0, x_1, \dots, x_m) \in \mathbb{Z}^{m + 2}$
by

$$x_{-1} := Q \cdot 3^{P_K} S_{K - m}, \qquad x_0 := 3^{P_K}, \qquad x_j := 2^{Q_{K - m + j}} 3^{P_K - P_{K - m + j}} \quad (1 \le j \le m).$$

Note that $x_{-1} = 3^{P_K - P_{K - m}}(Q \cdot 3^{P_{K - m}} S_{K - m}) \in \mathbb{Z}$
and $x_j \in \mathbb{Z}$ since $P_k$ is strictly increasing. Moreover:

- **Primitivity and $S$-norms:** Because
  $\gcd(x_0, x_m) = \gcd(3^{P_K}, 2^{Q_K}) = 1$, $\mathbf{x}_K$ is
  primitive, with $\|\mathbf{x}_K\|_2 = 1$ (since $x_0$ is odd),
  $\|\mathbf{x}_K\|_3 = 1$ (since $x_m = 2^{Q_K}$ is prime to $3$), and
  $$3^{P_K} \le H(\mathbf{x}_K) := \|\mathbf{x}_K\|_\infty \le C_1 \cdot 3^{P_K}, \qquad C_1 := \max\!\left(1,\, \frac{Q}{1 - \rho}\right)$$
  (using $0 < x_j = 3^{P_K} t_{K - m + j} \le 3^{P_K}$).
- **Linearly independent rational forms at each $v \in S = \{\infty, 2, 3\}$:**
  - At $v \in \{\infty, 3\}$: $L_{v, i}(\mathbf{x}) := x_i$ for
    $-1 \le i \le m$ (determinant $1$).
  - At $v = 2$: $L_{2, -1}(\mathbf{x}) := P x_0 - x_{-1} - Q \sum_{j=1}^m x_j$
    and $L_{2, i}(\mathbf{x}) := x_i$ for $0 \le i \le m$ (determinant
    $-1 \ne 0$).

### Step 2: exact $S$-product bound

Evaluating $L_{2, -1}$ at $\mathbf{x}_K$ gives

$$L_{2, -1}(\mathbf{x}_K) = Q \cdot 3^{P_K}\left(\frac{P}{Q} - S_{K - m} - \sum_{j=1}^m t_{K - m + j}\right) = Q \cdot 3^{P_K}(S_\infty - S_K).$$

Because $Q_k$ is strictly increasing, the leading term $t_{K + 1}$ has
strictly smallest $2$-adic valuation among all $t_k$ with $k \ge K + 1$,
so $v_2(S_\infty - S_K) = Q_{K + 1}$. Since $Q$ and $3^{P_K}$ are odd,
$|L_{2, -1}(\mathbf{x}_K)|_2 = 2^{-Q_{K + 1}}$.

For every $1 \le j \le m$, $x_j$ is an $\{2, 3\}$-unit (up to powers of
$2$ and $3$), so $|x_j|_\infty |x_j|_2 |x_j|_3 = 1$, and likewise
$|x_0|_\infty |x_0|_2 |x_0|_3 = 1$. For $x_{-1}$, we have
$|x_{-1}|_\infty \le C_1 3^{P_K}$ and
$|x_{-1}|_3 \le 3^{-(P_K - P_{K - m})}$. Multiplying across all
$v \in \{\infty, 2, 3\}$ and $-1 \le i \le m$, and dividing by
$\prod_{v \in S} \|\mathbf{x}_K\|_v^{m + 2} = H(\mathbf{x}_K)^{m + 2}$,
gives

$$\prod_{v \in \{\infty, 2, 3\}} \prod_{i=-1}^m \frac{|L_{v, i}(\mathbf{x}_K)|_v}{\|\mathbf{x}_K\|_v} \le C_1\, H(\mathbf{x}_K)^{-(m + 2)} \cdot 3^{P_{K - m}} 2^{-Q_{K + 1}} \le C_1\, H(\mathbf{x}_K)^{-(m + 2)} \cdot 2^{-\delta P_K},$$

where the last inequality uses hypothesis (i):
$Q_{K + 1} - P_{K - m}\log_2 3 \ge \delta P_K$. Putting
$\varepsilon := \delta / (2 \log_2 3) > 0$, we have
$C_1 2^{-\delta P_K} < H(\mathbf{x}_K)^{-\varepsilon}$ for all
sufficiently large $K \in \mathcal{K}$ (as $H(\mathbf{x}_K) \asymp 3^{P_K}$
and $P_K \to \infty$).

### Step 3: Subspace Theorem and $2$-adic ultrametric elimination

By the published finite-place rational Subspace Theorem in dimension
$m + 2$ for $S = \{\infty, 2, 3\}$ (e.g.
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse-Schlickewei (2002)]],
Theorem 3.1), all vectors $\mathbf{x}_K$ ($K \in \mathcal{K}$ large)
lie in finitely many proper rational hyperplanes of $\mathbb{Q}^{m + 2}$.
By the pigeonhole principle, there exist an infinite subset
$\mathcal{K}' \subseteq \mathcal{K}$ and rational coefficients
$c_{-1}, c_0, c_1, \dots, c_m \in \mathbb{Q}$, not all zero, such that

$$c_{-1} x_{-1} + c_0 x_0 + \sum_{j=1}^m c_j x_j = 0 \qquad (\forall\, K \in \mathcal{K}').$$

Dividing by $3^{P_K}$ yields

$$c_{-1} Q S_{K - m} + c_0 + \sum_{j=1}^m c_j t_{K - m + j} = 0 \qquad (\forall\, K \in \mathcal{K}').$$

Letting $K \to \infty$ along $\mathcal{K}'$ in $\mathbb{Q}_2$ (where
$t_{K - m + j} \to 0$ and $S_{K - m} \to S_\infty = P/Q$) gives
$c_{-1} P + c_0 = 0$, so $c_0 = -c_{-1} Q S_\infty$. Substituting back
and setting $d_j := c_j - c_{-1} Q$ gives

$$\sum_{j=1}^m d_j\, t_{K - m + j} = c_{-1} Q \sum_{j=m+1}^\infty t_{K - m + j} \qquad (\forall\, K \in \mathcal{K}'). \tag{1}$$

Suppose some $d_j \ne 0$, and let $j_0 \in \{1, \dots, m\}$ be the
smallest index with $d_{j_0} \ne 0$. Because
$v_2(t_{k + 1}) - v_2(t_k) = Q_{k + 1} - Q_k = L_0(I_{k + 1} - I_k - 1) + L_1$,
hypothesis (ii) implies $Q_{K - m + j_0 + 1} - Q_{K - m + j_0} \to +\infty$
as $K \to \infty$ along $\mathcal{K}'$. Hence for sufficiently large
$K \in \mathcal{K}'$, the term $d_{j_0} t_{K - m + j_0}$ has strictly
smaller $2$-adic valuation than every term $d_j t_{K - m + j}$
($j > j_0$) and strictly smaller than
$c_{-1} Q \sum_{j \ge m + 1} t_{K - m + j}$ (whose valuation is at least
$v_2(c_{-1} Q) + Q_{K + 1}$ if $c_{-1} \ne 0$, and $+\infty$ if
$c_{-1} = 0$), contradicting the ultrametric triangle inequality in (1).

Therefore $d_1 = \dots = d_m = 0$, reducing (1) to
$0 = c_{-1} Q \sum_{j=m+1}^\infty t_{K - m + j}$. Since the tail series
has exact $2$-adic valuation $Q_{K + 1} < \infty$, it is nonzero,
forcing $c_{-1} = 0$, hence $c_0 = 0$ and $c_1 = \dots = c_m = 0$, a
contradiction. Thus $x(c) \notin \mathbb{Q}$.

---

## Proof of (b): arbitrary exponential growth $\liminf I_{k+1}/I_k > 1$

Suppose $\liminf_{k \to \infty} I_{k + 1}/I_k > 1$, so there exist
$\eta > 0$ and $k_0 \ge 0$ with $I_{k + 1} \ge (1 + \eta) I_k$ for all
$k \ge k_0$. Then $I_{k + 1} - I_k \ge \eta I_k \to +\infty$ (so
hypothesis (ii) holds for every fixed $m \ge 1$), and
$k = O(\log I_k) = o(I_k)$. Choose an integer $m \ge 1$ large enough
that $(1 + \eta)^{m + 1} > (O_0 \log_2 3) / L_0$. Then for all large
$K$, $I_{K - m} \le (1 + \eta)^{-(m + 1)} I_{K + 1}$, so

$$Q_{K + 1} - P_{K - m} \log_2 3 = L_0 I_{K + 1} - O_0 (\log_2 3) I_{K - m} + O(K) \ge \left(L_0 - \frac{O_0 \log_2 3}{(1 + \eta)^{m + 1}}\right) I_{K + 1} - O(K).$$

Since $P_K = O_0 I_K + O(K) \le O_0 I_{K + 1} + O(K)$, hypothesis (i)
holds for a fixed $\delta > 0$ on all sufficiently large $K$. Clause (a)
therefore yields $x(c) \notin \mathbb{Q}$ on `L1206`, `L9960`, and
`L9400`, and swapping $B_0$ and $B_1$ yields the symmetric conclusion in
the opposite minority-block direction. $\blacksquare$
