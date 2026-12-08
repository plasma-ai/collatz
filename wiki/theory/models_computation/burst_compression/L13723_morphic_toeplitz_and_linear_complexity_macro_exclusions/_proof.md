---
name: theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_proof
desc: |
  Complete proof of L13723: Rauzy short-cycle power decomposition and
  countable-weight Hilbert polynomial contradiction for linear-complexity
  and exponentially growing morphic words, Schlickewei product-slope
  upgrade, Devyatov (2018) morphic complexity dichotomy, growing-hole
  Toeplitz floor >= log_9 8, Cauchy-Binet Hankel exclusion of
  0^1 1^2 0^3 1^4..., phase-rank block-Toeplitz exclusion through
  J = 100 / J = 50, and cyclotomic Phi_b(9, 8) exclusion of 19 distinct
  slopes plus Theta(L^(1 + 1/j)) morphic families.
tags: []
sources: []
created: 2026-12-08T14:50:00Z
updated: 2026-12-08T14:50:00Z
---

# theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_proof

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|..]]

***

## Proof of (a): linear complexity and exponentially growing morphisms

Put $z := 2/3$, $\alpha := \log_2 3$, $\delta := \alpha - 1$,
$P := a + q$, and $H := \max(a, q)$. For any tile $v$ of $m$ true gaps
with physical length $D_v$, tile sum $U_v$, and multiplier
$g_v := 3^m z^{D_v}$, we have $U_{a b} = U_a + g_a U_b$ and
$g_{a b} = g_a g_b$.

### Step 1: short-cycle power decomposition

Under $p_w(n) \le C n$, averaging selects $m / 2 \le n \le m$ with
$p_w(n + 1) - p_w(n) = O_C(1)$. In the length-$n$ Rauzy factor graph,
mark the initial vertex and all right-branching vertices ($b = O_C(1)$
marks) and compress forced paths between marks. Call edges of length
$< n / (3 b)$ *short*. Every strongly connected component of short
edges is a simple cycle or an acyclic singleton (two distinct simple
return cycles of lengths $u, v < n / 3$ at an $n$-word $w'$ give
periods $u, v$, forcing $w'[n - u] = w'[n - u - v] = w'[n - v]$,
contradiction). Hence any path of length $O(T m)$ crosses
$O_C(T + 1)$ long edges and visits each short component at most once
between crossings, decomposing the prefix into $O_{C, T}(1)$ powers
$v^a$ from a dictionary of $O_C(1)$ words of length $O_C(m)$. Putting
$u_v := U_v / (1 - g_v)$ gives $U_{v^a} = (1 - g_v^a) u_v$, where
each $u_v$ has real size $\Theta(1)$, $v_2(u_v) = 0$, and
$3$-denominator log size $O_C(D)$ ($D := d m$).

Under exponential coded growth $\liminf M_j^{1/j} > 1$ for a
prolongable morphism $\sigma$ and coding $\psi$, Jordan decomposition
of the incidence matrix, Vandermonde inversion on dominant unit-modulus
phases, and monotonicity of $M_j$ yield $M_j \asymp j^u \lambda^j$
($\lambda > 1$), expressing any $T M_j$-prefix in $O_T(1)$ level-$j$
tiles of lengths $O(M_j)$ with the exact same finite-dictionary
representation.

### Step 2: zero-import positive height slope

Suppose $\log H = o(N)$. Choose $m$ with $\log H = o(D)$, $D = o(N)$,
$m \to \infty$, and pass to a diagonal subsequence stabilizing
polynomial identities, normalized endpoint positions, and the two
normalized valuations $\nu_2 = \lim v_2 / D$ and
$\nu_\infty = \lim -\log_2 |\cdot| / (\delta D)$. Form $K_0$ from
$P / q$, $3^\ell$, and ratios of equal-weight monomials (all of height
$o(D)$), and $K$ from finite $K_0$-sums of lifted endpoint monomials;
least surviving weight dominates at both places, giving one common
completion $\widehat{K}$. The parsed prefix defines
$\mathcal{F} = P / q + \sum_v f_v u_v$ over $\widehat{K}$ with
$\mathcal{F}_2 = 0$ and $\nu_\infty(\mathcal{F}_\infty) = 0$, so the
global and local degree-$h$ monomial span dimensions obey
$r_2(h) + r_\infty(h - 1) \le r(h)$.

To kill weights $< S$ in the transition series from a global basis to
a local basis, only finitely many transition weights occur; let
$\Gamma$ be the finitely generated group they generate with $1$, let
$l \le 1$ generate $\Gamma \cap \mathbb{Q}$, extend $l$ to a
$\mathbb{Z}$-basis of $\Gamma$, and restrict transverse coordinates to
$[-B, B]$. For $S / k < r(h) / r_v(h)$, taking $k$ then $B$ large
yields a nonzero $K_0$-combination $W$ of valuation $\ge S$ and
denominator $\le 3^{(k + O_C(h)) D} 2^{o(D)}$; comparing at
$v = 2, \infty$ forces $r_2(h) \ge r(h) / \alpha$ and
$r_\infty(h) \ge \delta r(h) / \alpha$. By Dickson's lemma, all three
functions are eventually rational polynomials in $h$, squeezing the
rational limit $\lim r_2(h) / r(h)$ to $1 / \alpha$, contradicting
$\alpha \notin \mathbb{Q}$.

### Step 3: Schlickewei product-slope upgrade

If $\log_2(P q) < (1 - \varepsilon) N$, choose $m \asymp e / B$ ($B$
large), retaining length $n = N - O_C(N / B)$ and dictionary
denominator log size $D_0 = O_C(n / B)$. For any nonzero $W$ in the
degree-$h$ tile span (dimension $r$), applying published **Schlickewei
(1977, *Arch. Math.* 29, 267–270)** (journal-only) on a large
lattice-cube vector $t^a g u_i$ bounds
$|\log_2 |W| + \delta v_2(W)| \le 4 r h D_0 + o(n)$. Choosing $h$
(independent of $B$) with $s = r(h + 1) \le (1 + \eta) r(h)$
($\eta = \varepsilon / 30$) forces $P V_h$ and $q V_{h + 1}$ to be
independent (otherwise the imbalance bound fails for large $B$).
Replacing interior first-block pivots at $v = 2$ by multiples of
$P + q U$ yields per-pivot three-place log product
$\le (1 + \eta)^3 \log_2(P q) - n + O_C((h + 1) D_0) + o(n) < 0$,
contradicting Schlickewei. Since $P q \le 2 H^2$,
$\liminf \log_2 H / N \ge 1 / 2$.

---

## Proof of (b): morphic complexity dichotomy and growing-hole Toeplitz floor

### Part (1): morphic complexity dichotomy

Any morphic word admits a nonerasing presentation $(\sigma, \psi)$
(letter-to-letter coding $\psi$ of a pure morphic fixed point
$\sigma^\infty(a)$). By published **Devyatov (2018, *Moscow Math. J.*
18, no. 2, pp. 211–303, Theorem 1.1)** (journal-only), if $a$ has
infinite growth order then $|\psi \sigma^n(a)| = |\sigma^n(a)|$ grows
exponentially, which Clause (a)(1) excludes; if $a$ has finite
(polynomial) growth order, then the complexity is $O(1)$ (eventual
periodicity, excluded by positivity), $O(L)$ (excluded by Clause
(a)(1)), or $\Theta(L^{1 + 1/j})$ for a fixed positive integer $j$.

### Part (2): growing-hole Toeplitz floor $\ge \log_9 8$

Fix $t \ge 1$ and put $J := t P$, $\lambda := 9/8$, $r := 8/9$.
Comparing macro blocks at $0$ and $P$ through length $J$, mismatches
lie in a fixed number of intervals of total width $\le t W_P + O(1)$.
Writing each nonempty interval contribution as $Y_i = r^{e_i} G_i(r)$
(merging intervals at bounded gap so remaining starts diverge) and
putting $\Delta := q(h_P - h_0) \asymp \lambda^P$ gives the exact
identity $9 \Delta + q \sum_i Y_i = 9 q r^J (h_{P + J} - h_J)$.
Using coordinate forms at $\infty, 3$ and the left-hand side at $2$,
each $Y_i$ has $|r^{e_i}|_\infty |r^{e_i}|_2 |r^{e_i}|_3 = 1$, giving
three-place product $O_{q, t}(\lambda^P 8^{-t P} 9^{t W_P})$. If this
decays exponentially, published **Schlickewei (1977)** forces a fixed
rational hyperplane; real growth kills the $\Delta$-coefficient and
diverging $e_i$ kills the first surviving $Y_i$ at $v = 2$. Hence
$W_P / P \ge \log_9 8 - t^{-1}\log_9 \lambda - o(1)$; sending
$t \to \infty$ gives $\liminf W_P / P \ge \log_9 8 = 0.946394...$.

### Part (3): zero-import exclusion of $0^1 1^2 0^3 1^4 \cdots$

Put $T_i := i(i + 1)/2$. The jumps of $s = 0^1 1^2 0^3 1^4 \cdots$
obey $(1 - r) S(r) = 1 - \sum_{i \ge 0} (-1)^i r^{T_i}$. If this sum
equaled $A / B \in \mathbb{Q}$ in $\mathbb{Q}_2$ ($B$ odd), then
$X_t := (-1)^t B r^{-T_t}(A / B - \sum_{i < t} (-1)^i r^{T_i}) \in \mathbb{Z}$
with $|X_t|_\infty \le C \lambda^{T_t}$. By Cauchy–Binet on
$\det(X_{i + j})_{0 \le i, j < k}$, the $(j_0 < \dots < j_{k - 1})$
summand has $v_2 / 3 = \sum_{i < k}(T_{j_i} + 2(k - 1 - i) j_i)$,
uniquely minimized at $j_i = i$, so the determinant is a nonzero
integer divisible by $8^{\sum_{i < k} T_i}$ while
$|\det| \le k! C^k \lambda^{k T_{2 k - 2}}$. Comparing cubic
exponents contradicts $9^{12} < 8^{13}$ for large $k$.

---

## Proof of (c): block-Toeplitz Cauchy–Binet through $J = 100$ / $J = 50$

Suppose $F = \sum_{b \ge 0} r^{N(b)} = -9 h_0 \in \mathbb{Q}_2$ is
rational with denominator $B > 0$. Then
$X_b := B \lambda^{N(b)}(F - \sum_{j < b} r^{N(j)}) \in \mathbb{Z}$
obeys $X_b = C \lambda^{N(b)} + O(1)$ ($C < 0$). Choose phase width
$h \ge 1$ ($2 h - 2 < J$), put $D := J + (h - 1)^2$ (equal slopes) or
$D := J + 2 h(h - 1)$ (single exceptional slope), $K := h n$,
$T := \lceil K / D \rceil + 2$, and form the $K \times K$ block matrix
$H_{(i, s), (j, c)} := X_{J(T + i + j) + s + c}$ ($i, j < n$;
$s, c < h$).

- **Real nonvanishing:** Dividing out positive row/column factors
  leaves $C g_{s c}(i - j) + o(1/K)$ with
  $g_{s c}(u) = r^{a u^2 / 2 + d u (s - c)}$. Its Laurent symbol
  $G(z)$ has $G(1)_{s c} = \sum_u r^{a u^2 / 2} x_u^s x_u^{-c}$
  ($x_u = r^{d u}$ strictly decreasing); by Cauchy–Binet every term of
  $\det G(1)$ has the identical nonzero sign $(-1)^{\binom{h}{2}}$, so
  $\det G(1) \ne 0$, guaranteeing a nonzero minor of $H$ of order
  $K - o(K)$.
- **Phase-matrix rank mass:** For equal slopes, each mode $d m$ has
  phase matrix $r^{d(s + c - b)_+}$ ($b = J - (m \bmod J)$) of rank
  $\le 1 + \max(0, \min(b, 2 h - 2 - b))$, summing over one period to
  $D = J + (h - 1)^2$. For $(d, \dots, d, e)$, interior masks have
  rank $1$ and edge staircase masks have rank
  $\le \min(b + 1, 2 h - 1 - b)$, summing to $D = J + 2 h(h - 1)$.
- **Cauchy–Binet comparison:** Applying Cauchy–Binet at $2$ (forward)
  and $3$ (backward) against the real upper bound yields the exact
  integer contradiction test

$$8^{4 D^2 + 8 h D + 7 h^2} \;>\; 9^{(2 D + h)^2},$$

verified in [evidence/main.py](evidence/main.py) for every
$1 \le J \le 100$ (equal slopes, $h = 10, D = 181$ at $J = 100$) and
every $1 \le J \le 50$ (single exceptional slope, $h = 5, D = 90$ at
$J = 50$).

---

## Proof of (d): 19 distinct slopes via $\Phi_b(9, 8)$ and $\Theta(L^{1 + 1/j})$ families

### Part (1): 19 distinct slopes $d(1, 2, \dots, 18, 39)$

Scaling by $d$ replaces $\Phi_b(9, 8)$ by $\Phi_b(9^d, 8^d)$,
multiplying all cubic log coefficients by $d$, so take $d = 1$. Here
$J = 19$, $a = 210 = 2 \cdot 3 \cdot 5 \cdot 7$,
$U = \{i(i + 1)/2 : 0 \le i < 19\}$, and the epoch Hankel matrix at
$T = 0$ has normalized $2$-adic, $3$-adic, and real cubic coefficients
$a V_2, a V_3, a A \log\lambda$ where
$V_2 = \frac{1}{3 J} + \frac{1}{6 J^2}$,
$V_3 = \frac{1}{3 J} - \frac{1}{6 J^2}$, $A = 2/3$. Replacing
$\lambda$ by an indeterminate $z$ gives
$Y_{t + 1} = A_0 z^{a t} Y_t - B A_0 \sum_i c_i z^{(a - u_i) t}$. At
a primitive $b$-th root of unity $\zeta$ ($g = \gcd(b, a)$,
$p = b / g$, $m_g = |U \bmod g|$), expanding $z = \zeta(1 + w)$ yields
$\Phi_b$-order $\ge \sum_{e \ge 1}(k - p[e + m_g \lceil e / 2 \rceil])_+$.
Multiplying distinct monic cyclotomic specializations $\Phi_b(9, 8)$
(all coprime to $6$, with log size $\varphi(b)\log 9 + O(1)$)
contributes an extra cubic divisor $L \log 9$ where

$$L \;=\; \sum_{g \mid 210} P_g g^2 \max\!\left\{\frac{1}{6(m_g + 1)^2},\; \frac{1}{3(m_g + 2)^2}\right\}, \qquad P_g := \prod_{p \mid 210} \frac{\mathbf{1}_{p \mid g} + p\,\mathbf{1}_{p \nmid g}}{p + 1}.$$

Exact rational arithmetic confirms $8^{93} > 9^{88}$ and
$(A + V_2)\cdot 88 > (A - V_3 - L / 210)\cdot 93$, contradicting
integrality of the nonzero Hankel determinant.

### Part (2): $\Theta(L^{1 + 1/j})$ morphic families ($j \ge 2$)

Epoch $n$ is $0^{32^n} 1 0^{g(n)} 1$ with
$g(n) = \sum_{i = 0}^j \binom{n}{i} = \Theta(n^j)$. At the start
$t_n = 32^n / 31 + O(n^{j + 1})$ of the zero run,
$8^{32^n} \mid q h_{t_n} > 0$, contradicting
$q h_{t_n} \ll (9/8)^{t_n}$ since $8^{32} > 9$. Past epoch
$\lceil \log_{32} L \rceil$, a length-$L$ window hits at most one
marker pair, yielding $\Theta(L)$ placements for each of
$\Theta(L^{1/j})$ visible gap lengths $g(n) \le L/2$, so the factor
complexity is $\Theta(L^{1 + 1/j})$. $\blacksquare$
