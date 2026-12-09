---
name: theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_proof
desc: |
  Complete proof of L13694: Hadamard discriminant bound and number-field L13653
  transcendence measure for L1206/L9960/L9400, sharp L13650 vs L13653 Mahler
  Z_{p/q} dichotomy and Galois-conjugation close-repetition ceiling, and 4-way
  quantitative obstruction on L13598 (w_tm).
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_proof

[[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_index|..]]

***

This page proves [[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_index|L13694]] conditionally on `L13653`, `L13650`, `L13651`, `L13674`, `L13666`, and `L13667`, building on `L13677`, `L13684`, `L13593`, `L13598`, and `L13624`.

## 1. Proof of Clause (a) (Algebraic Two-Block Height Floor & Transcendence Measure)

### Hadamard discriminant bound and linear Weil height shift

Let $x_0 \in \overline{\mathbb{Q}}$ have degree $d = [\mathbb{Q}(x_0) : \mathbb{Q}] \ge 1$ and primitive minimal polynomial $f(X) = a_d \prod_{i=1}^d (X - \alpha_i) \in \mathbb{Z}[X]$ ($a_d \ge 1$), with Mahler measure $M(f) = a_d \prod_{i=1}^d \max(1, |\alpha_i|) = e^{d h(x_0)}$. Then $\beta := a_d x_0 \in \mathcal{O}_{K_{\mathrm{f}}}$ ($K_{\mathrm{f}} := \mathbb{Q}(x_0)$) has monic minimal polynomial $g(Y) = \prod_{i=1}^d (Y - a_d \alpha_i) \in \mathbb{Z}[Y]$, so $|\Delta_{K_{\mathrm{f}}}| \le |\operatorname{disc}(g)|$. By Hadamard's row inequality on $\widetilde{V} = (\alpha_i^j)$, $|\det \widetilde{V}|^2 \le d^d (M(f)/a_d)^{2(d - 1)}$, whence
$$|\Delta_{K_{\mathrm{f}}}| \;\le\; a_d^{d(d - 1)} |\det \widetilde{V}|^2 \;\le\; d^d a_d^{(d - 1)(d - 2)} M(f)^{2(d - 1)} \;\le\; d^d M(f)^{d(d - 1)} \;=\; d^d e^{d^2(d - 1) h(x_0)},$$
giving $\ln |\Delta_{K_{\mathrm{f}}}| \le d \ln d + d^2(d - 1) h(x_0)$. For $\xi := (x_0^* - x_0)/\gamma = (u_\alpha + u_\beta x_0)/g_{\mathrm{den}} \in K_{\mathrm{f}}$ ($\kappa_{\mathrm{pair}} = \max(|u_\alpha| + |u_\beta|, g_{\mathrm{den}})$), the product formula gives $H_{K_{\mathrm{f}}}(\xi) \le \kappa_{\mathrm{pair}}^d H_{K_{\mathrm{f}}}(x_0)$, i.e., $h(\xi) \le h(x_0) + \ln \kappa_{\mathrm{pair}}$.

### Embedding place $v_0 \mid 2$ and `L13653` over $K_{\mathrm{f}}$

Let $\iota : K_{\mathrm{f}} \hookrightarrow \mathbb{Q}_2$ be the $2$-adic embedding. Since $\mathbb{Z}_2$ is integrally closed in $\mathbb{Q}_2$, $\iota(\mathcal{O}_{K_{\mathrm{f}}}) \subseteq \mathbb{Z}_2$, so $\mathfrak{p}_{v_0} := \mathcal{O}_{K_{\mathrm{f}}} \cap \iota^{-1}(2 \mathbb{Z}_2)$ lies over $2$ with $e_{v_0} = f_{v_0} = 1$, giving $|z|_{v_0} = 2^{-v_2(\iota(z))}$ for every $z \in K_{\mathrm{f}}$. Extending $W_{K+1}$ by $B_0$'s (`L13593` display (68)) and using $v_2(\gamma) < L_1$ across all six ordered pairs yields $v_2(\iota(\xi) - S_K) = Q_{K+1} < \infty$ (so $\xi \ne S_K$).

Suppose for contradiction that $h(x_0)$ is strictly smaller than the right-hand side of (a1), so BOTH (i) $B(m + 2, m + 3, d, n)(1 + h(\xi) + \ln |\Delta_{K_{\mathrm{f}}}| + d \ln 6) < P_K \ln 3$ and (ii) $2 d(2 \cdot 4^{m + 2}(m + 3)^2 + 1)(1 + h(\xi)) \le G_{\min}(K, m) \ln 2$. Form the pure rational integer primitive vector $\mathbf{x}_K = (3^{P_K} S_{K - m}, 3^{P_K}, 2^{Q_{K - m + 1}} 3^{P_K - P_{K - m + 1}}, \dots, 2^{Q_K}) \in \mathbb{Z}^{m + 2}$, with $3^{P_K} \le \|\mathbf{x}_K\|_\infty \le 9 \cdot 3^{P_K}$ and $H_{K_{\mathrm{f}}}(\mathbf{x}_K) = \|\mathbf{x}_K\|_\infty^d$. Apply `L13653` over $K_{\mathrm{f}}$ ($r = m + 2, R = m + 3, T = \{v \mid 6\}$) with coordinate forms $L_i$ and $L_{\mathrm{extra}}(\mathbf{z}) = \xi z_0 - z_{-1} - \sum_{j=1}^m z_j$ (`listHeight` $= h(\xi)$), replacing $L_{-1}$ by $L_{\mathrm{extra}}$ at $v_0$ only. Using $\prod_{v \mid p} |a|_v = |a|_p^d$ gives
$$\Lambda(\mathbf{x}_K) \;\le\; H_{K_{\mathrm{f}}}(\mathbf{x}_K)^{-(m + 2)} \cdot 9^d \cdot 3^{d P_{K - m}} 2^{-Q_{K+1}} \;\le\; H_{K_{\mathrm{f}}}(\mathbf{x}_K)^{-(m + 2)} \cdot 9^d \cdot 2^{-d \delta P_K}.$$
Condition (2) holds by (i), and at $n = \lceil (2 \log_2 3)/\delta \rceil$ Condition (1) reduces to $P_K \ge \frac{4}{\delta} \log_2 9$, automatically subsumed by (i). `L13653` returns a nonzero $\mathbf{y} \in K_{\mathrm{f}}^{m + 2}$ with $\mathbf{y} \cdot \mathbf{x}_K = 0$ and $h_{\mathrm{proj}}(\mathbf{y}) \le H_y := 4^{m + 2}(m + 3)^2(1 + h(\xi))$. Normalizing one coordinate to $1$ and dividing by $3^{P_K}$ yields
$$M_0 + \sum_{j=1}^m d_j t_{K - m + j} - y_{-1}(\xi - S_K) = 0, \qquad M_0 := y_{-1} \xi + y_0,\quad d_j := y_j - y_{-1}.$$
Every nonzero coefficient $u \in \{M_0, d_1, \dots, d_m, y_{-1}\}$ obeys $h(u) < (2 \cdot 4^{m + 2}(m + 3)^2 + 1)(1 + h(\xi))$, whence $|v_2(\iota(u))| \le d h(u) / \ln 2 < \frac{1}{2} G_{\min}(K, m)$ by (ii). Strict $2$-adic ultrametric separation forces $M_0 = 0$, then $d_1 = \dots = d_m = 0$, then $y_{-1} = 0$ (as $\xi \ne S_K$), contradicting $\mathbf{y} \ne 0$ and proving (a1).

If $\liminf I_{k+1}/I_k > 1$, choosing $m$ with $(1 + \eta)^{m + 1} > d (O_0 \log_2 3)/L_0$ drives (a1)'s lower bound to $+\infty$, proving $x(c) \notin \overline{\mathbb{Q}}$ (a2). Under $1 < \alpha \le I_{k+1}/I_k \le \Lambda$, the same step-4 bound as `L13684` with $G_{\min}(K, m) \ge \frac{1}{2} L_0 \min(1, \alpha - 1) \Lambda^{-(m - 1)} I_K$ proves (a3). (Archimedean `L13650` cannot engage `L1206`/`L9960`/`L9400` because convergence to $x(c)$ occurs at $v_0 \mid 2$, not at $\infty$.)

## 2. Proof of Clause (b) (Algebraic Mahler $Z_{p/q}$ & Close-Repetition Ceiling)

### Clause (b1) (`L13650` vs `L13653` dichotomy)

If $x_n = 0$, Cauchy's lower root bound $|\xi| > \|f\|_1^{-1}$ gives $\|f\|_1^{-1} (p/q)^n < \eta^n$, i.e., $n < \ln \|f\|_1 / \ln(p/(q \eta))$. For $x_n \ne 0$, put $g_n := \gcd(x_n, p^n)$, $X_n := q^n x_n / g_n$, $Y_n := p^n / g_n$. Since $|x_n| < (|\xi| + 1)(p/q)^n$, for every $x_n \ne 0$ (without assuming $\gcd(x_n, p) = 1$) we have $Y_n = p^n / g_n > q^n / (|\xi| + 1)$ (and $Y_n = p^n$ if $\gcd(x_n, p) = 1$). Since $q^n \mid X_n$ and $Y_n \mid p^n$, $|\xi - X_n / Y_n| \prod_{\ell \in S} |X_n|_\ell |Y_n|_\ell \le \eta^n / (g_n Y_n^2) \le Y_n^{-2 - 1/(t + 1)}$ for $t = \lceil \ln p / \ln(1/\eta) \rceil - 1$. `L13650` bounds $\ln Y_n$, giving the full-range bound with $\ln q$ denominator.

When $\eta < (q/p)^{d - 1}$, apply `L13653` over $K = \mathbb{Q}(\xi)$ at $r = 2, R = 3, T = \{v \mid p q\}$ to primitive $\mathbf{w} = (X_n, Y_n) \in \mathbb{Z}^2$ with $L_{\mathrm{extra}}(z_0, z_1) = z_0 - \xi z_1$ at the real embedding $w_0$ only. The $(d - 1)$ conjugate Archimedean places give
$$\Lambda(\mathbf{w}) H_K(\mathbf{w})^2 < (|\xi| + 1)^{d - 1} g_n^{-d} (p/q)^{(d - 1) n} \eta^n \le (|\xi| + 1)^{d - 1} e^{-\delta_\eta n}.$$
With $n_0 = \lceil (2 d \ln p) / \delta_\eta \rceil$, Condition (1) holds for $n \ge 4 d \ln(|\xi| + 1) / \delta_\eta$ and Condition (2) holds above the stated `B(2, 3, d, n_0)` threshold, contradicting `L13653`'s $r = 2$ hyperplane ceiling. When $\eta \ge (q/p)^{d - 1}$ and $g_n = 1$, $(p/q)^{(d - 1) n} \eta^n \ge 1$ never decays, so `L13650` strictly dominates in scope.

### Clause (b2) (Effective close-repetition ceiling)

Let $K = \mathbb{Q}(\xi)$ ($d \ge 2$) with real embedding $w_0$. Since $x_n = \xi (3/2)^n - \theta_n$ ($\theta_n \in [0, 1)$), $x_c - x_a \ge 1$ and $|2^c(x_c - x_a) - \xi 3^c + \xi 2^{c - a} 3^a|_{w_0} < 2^c$. Putting $3^s = \gcd(2^c(x_c - x_a), 3^c, 2^{c - a} 3^a)$ and primitive $\mathbf{z}' = (2^c(x_c - x_a), 3^c, 2^{c - a} 3^a) / 3^s \in \mathbb{Z}^3$, we have $2^{c + m}/\xi < \|\mathbf{z}'\|_\infty \le \max(1, \xi) 3^c$. Applying `L13653` over $K$ ($r = 3, R = 4, T = \{v \mid 6\}$) with $L_{\mathrm{extra}} = z_0 - \xi z_1 + \xi z_2$ at $w_0$ gives
$$\Lambda(\mathbf{z}') H_K(\mathbf{z}')^3 < \xi^{d - 1} (3/2)^{(d - 1) c} 2^{-d m} \le \xi^{d - 1} 2^{-d \varepsilon c},$$
returning for large $c$ a hyperplane $\mathbf{y} \cdot \mathbf{z}' = 0$ with $h_{\mathrm{proj}}(\mathbf{y}) \le H_y = 1024(1 + h(\xi))$. Writing $g := c - a$: (1) if $y_0 = 0$, $g \ln 3 = h((3/2)^g) \le H_y$; (2) if $y_0 = 1$ and $\alpha_1 \notin \mathbb{Q}$, applying $\sigma \in \operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ with $\sigma(\alpha_1) \ne \alpha_1$ to $z_0 = \alpha_1 3^c + \alpha_2 2^g 3^a \in \mathbb{Z}$ gives $(3/2)^g = (\alpha_2 - \sigma(\alpha_2))/(\sigma(\alpha_1) - \alpha_1)$, so $g \ln 3 \le 4 H_y + 2 \ln 2$; (3) if $y_0 = 1$ and $\alpha_1 \in \mathbb{Q}$, then $\alpha_1 - \xi \ne 0$ and Liouville's lower bound $|\alpha_1 - \xi|_{w_0} \ge e^{-d(H_y + h(\xi) + \ln 2)}$ bounds either $c$ or $g$. For each fixed $1 \le g \le G_{\max}$, applying `L13653` at $r = 2, R = 3$ to $\mathbf{w}' = (2^a(x_c - x_a), 3^a)/3^{s'}$ with $\xi_g = \xi((3/2)^g - 1)$ bounds $a$ and hence $c = a + g$.

### Clause (b3) (Sharp exponent $-2$ wall)

For $\{\xi (3/2)^n\} < 1/2$ with $g_n = \gcd(x_n, 3^n)$ and $Y_n = 3^n / g_n$, $|\xi - X_n / Y_n| \prod_{\ell \in \{2, 3\}} |X_n|_\ell |Y_n|_\ell \le 1 / (2 g_n Y_n^2)$, staying strictly above $Y_n^{-2 - \varepsilon}$ whenever $g_n = 3^{o(n)}$.

## 3. Proof of Clause (c) (4-Way Quantitative Obstruction on `L13598`)

For $S(Q, z) = \sum_{n \ge 0} (-1)^{e_n} Q^{n^2} z^n$ at $Q = 4/9$ and $z = 4(4/9)^{d + 1}$:

1. **Archimedean Ridout/Roth:** $Y_N = 3^{2 N^2 + O(N)}$ and $|S - P_N / Y_N|_\infty |P_N|_2 |Y_N|_3 \asymp (4/9)^{N^2} 3^{-2 N^2} = Y_N^{-(2 - \log_3 2) + O(1/N)} = Y_N^{-1.3690702\dots}$, failing $-2$.
2. **$2$-adic Subspace:** $|S - P_N / Y_N|_2 = 2^{-2(N + 1)^2 + O(N)}$ vs $H(P_N / Y_N) \asymp 3^{2 N^2 + O(N)}$ gives exponent $1 / \log_2 3 = 0.6309297\dots < 1$.
3. **Simultaneous $\{\infty, 2, 3\}$-adic multi-gap `L13653` & `L13674`:** Placing $L_{\mathrm{extra}}$ at both $\infty$ and $v = 2$ gives exact cancellation $2^{2(N + 1)^2 + (2 d + 4)(N + 1)} \cdot 2^{-(2(N + 1)^2 + (2 d + 4)(N + 1))} = 1$, leaving $3^{-4(m + 1) N + 2 m^2 - 2 - 2(d + 1)(m + 1)} = H(\mathbf{x}_N)^{-2(m + 1)/N + O_d(1/N^2)}$. Fixed $m$ forces $n \asymp N / (2 m)$ (`singleBound` $\ge 2^{C_m N^6 (\log N)^7} \gg 2 N^2 \ln 3$); growing $m = \frac{\varepsilon}{2} N$ blows up `singleBound` to $2^{(16 \varepsilon N)^{1.5 \varepsilon N}} \gg 2 N^2 \ln 3$ (and `L13674`'s `tower 5` faster).
4. **Algebraic-functional wall:** `L13598(b)–(c)` already proves the $\{T_1, T_2\}$-Mahler orbit of $S$ is infinite-dimensional and $S$ satisfies no linear $Q^2$-difference equation, blocking `L13666`, `L13667`, and `L13674`. $\square$
