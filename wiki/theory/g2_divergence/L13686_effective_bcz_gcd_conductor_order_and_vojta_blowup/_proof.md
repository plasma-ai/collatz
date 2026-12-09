---
name: theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/_proof
desc: |
  Proof of L13686: effective BCZ moving-GCD at exponent -1/3 via
  single-call n = 0 L13653 and L328 Rhin elimination, effective
  conductor order growth at exponent 1 - o(1) via unitriangular p = 2
  frame and L13677(b), and L13674 Silverman blowup comparison with
  GF(2)[t] Frobenius fence.
tags: []
sources: []
created: 2026-12-08T05:20:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/_proof

[[theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/_index|..]]

***

This page proves
[[theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/_index|L13686]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]],
together with
[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]
Clause (b) and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
(tier 1). Write $B(r, R, d, n)$ for `singleBound(r, R, d, n)` from
`L13653` and $B_0(r, R, S_0, n) := (1 + \sum_{p \in S_0} \log p) B(r, R, 1, n)$.

## 1. Proof of Clause (a) (effective BCZ moving-GCD at exponent $-1/3$)

Fix $\varepsilon \in (0, 1)$, put
$k := \lceil (4\log 3)/\varepsilon \rceil$,
$h := \lceil ((k + 3)\log 2)/\varepsilon \rceil$, and
$r := (k + 1)(h + 1) - 1$. Let $m > M_0(\varepsilon) := \frac{1 + \log 6}{h \log 3} B(r, r + k, 1, 0)$,
put $g := \gcd(2^m - 1, 3^m - 1) \ge 1$, $x := (3^m - 1)/g \ge 1$, and
$y_i := (2^{i m} - 1)/g \ge 1$ ($1 \le i \le k$). Suppose for
contradiction that $\log g \ge \varepsilon m$.

### 1.1 Step 1: Exact telescoping and primitive vector $X \in \mathbb{Z}^r$

Define the $r = k + k h + h$ integer coordinates of $X \in \mathbb{Z}^r$:

- $Y_i := 3^{m h} y_i$ ($1 \le i \le k$);
- $U_{i, j} := 2^{i m} 3^{m(h - j)} x$ ($1 \le i \le k$, $1 \le j \le h$);
- $V_j := 3^{m(h - j)} x$ ($1 \le j \le h$).

Since $\gcd(x, y_1) = 1$ and $3 \nmid x$, the coordinates $V_h = x$ and
$Y_1 = 3^{m h} y_1$ satisfy $\gcd(X) \mid \gcd(x, 3^{m h} y_1) = 1$.
Thus $X$ is primitive, with $\|X\|_2 = \|X\|_3 = 1$,
$H_{\mathbb{Q}}(X) = \|X\|_\infty$, and
$h_{\mathrm{proj}}(X) = \log \|X\|_\infty$. For each $1 \le i \le k$,
set $L_i(X) := Y_i - \sum_{j=1}^h U_{i, j} + \sum_{j=1}^h V_j$. Using
$\sum_{j=1}^h 3^{m(h - j)} = (3^{m h} - 1)/(3^m - 1)$ and
$(3^m - 1) y_i = (2^{i m} - 1) x$,

$$
L_i(X) = 3^{m h} y_i - (2^{i m} - 1) x \cdot \frac{3^{m h} - 1}{3^m - 1} = 3^{m h} y_i - (3^{m h} - 1) y_i = y_i \qquad (1 \le i \le k). \tag{1}
$$

### 1.2 Step 2: Single-call `L13653` at $S_0 = \{2, 3\}$ and $n = 0$

Take $K = \mathbb{Q}$ ($d = 1$), $T = \{2, 3\}$, and the $R = r + k$
linear forms consisting of the $r$ coordinate forms plus
$L_1, \dots, L_k$ (all coefficients in $\{-1, 0, 1\}$, so $h(L) = 0$).
Choose frames:

- at $p = 2, 3$: the $r$ coordinate forms $\{Y_i, U_{i, j}, V_j\}$;
- at $\infty$: replace $Y_1, \dots, Y_k$ by $L_1, \dots, L_k$ (unitriangular change of basis, $\det = 1$).

Across $\{\infty, 2, 3\}$:

- Each $Y_i$ contributes $|L_i(X)|_\infty |Y_i|_2 |Y_i|_3 \le y_i \cdot 3^{-m h} \le 2^{i m} 3^{-m h} / g$;
- Each $U_{i, j}$ contributes $|U_{i,j}|_\infty |U_{i,j}|_2 |U_{i,j}|_3 \le x \le 3^m / g$;
- Each $V_j$ contributes $|V_j|_\infty |V_j|_2 |V_j|_3 \le x \le 3^m / g$.

Multiplying all $r = k + k h + h$ factors, $3^{-k m h}$ cancels
identically with $3^{k m h}$, yielding

$$
\prod_{v \in \{\infty, 2, 3\}} \prod_{t=0}^{r-1} |L_{t, v}(X)|_v \le \frac{3^{h m} \cdot 2^{\frac{k(k + 1)}{2} m}}{g^r}. \tag{2}
$$

Meanwhile $\|X\|_\infty \le 2^{k m} 3^{h m}$, so
$\Lambda(X) \le \|X\|_\infty^{-(r + 1)}$ holds at $n = 0$ whenever
$\log g \ge \frac{2 h \log 3 + \frac{1}{2} k(k + 3)\log 2}{r} m$. Our
choice of $k, h$ satisfies
$(2 h \log 3)/r \le (2\log 3)/(k + 1) \le \varepsilon/2$ and
$(k(k + 3)\log 2)/(2 r) \le ((k + 3)\log 2)/(2(h + 1)) \le \varepsilon/2$,
so their sum is $\le \varepsilon \le (\log g)/m$. Furthermore,
$Y_1 = 3^{m h} y_1 \ge 3^{m h}$ gives
$h_{\mathrm{proj}}(X) \ge h m \log 3 > (1 + \log 6) B(r, r + k, 1, 0)$,
verifying both hypotheses of `L13653` at $n = 0$.

### 1.3 Step 3: Hyperplane polynomial nonvanishing and `L328` Rhin kill

`L13653` produces a primitive vector
$c = (\alpha_1, \dots, \alpha_k, (\beta_{i, j}), (\gamma_j)) \in \mathbb{Z}^r \setminus \{0\}$
with $c \cdot X = 0$ and $\|c\|_\infty \le Y_r := \exp(4^r(r + 1)^2)$.
Multiplying $c \cdot X = 0$ by $g$ yields $P(2^m, 3^m) = 0$, where

$$
P(u, v) := \sum_{i=1}^k \alpha_i v^h (u^i - 1) + (v - 1)\!\left(\sum_{i=1}^k \sum_{j=1}^h \beta_{i, j} u^i v^{h - j} + \sum_{j=1}^h \gamma_j v^{h - j}\right) \in \mathbb{Z}[u, v].
$$

We have $P(u, v) \not\equiv 0$: for each $1 \le i \le k$, the
$u^i$-coefficient $P_i(v) = \alpha_i v^h + (v - 1)\sum_{j=1}^h \beta_{i,j} v^{h-j}$
evaluates to $P_i(1) = \alpha_i$, so $P \equiv 0$ forces all
$\alpha_i = 0$, then $(v - 1)\sum_j \beta_{i, j} v^{h-j} \equiv 0 \implies \beta_{i, j} = 0$,
and finally the $u^0$-coefficient $(v - 1)\sum_j \gamma_j v^{h-j} \equiv 0 \implies \gamma_j = 0$,
contradicting $c \neq 0$ (verified by exact rational Gaussian
elimination in `evidence/main.py`).

Every coefficient of $P$ has magnitude $\le (k + 2) Y_r$, and
$\deg_u P \le k$, $\deg_v P \le h$. Let $(i^*, j^*) \in \operatorname{supp}(P)$
maximize $i \log 2 + j \log 3$. Since $h \ge k$, `L328` (Rhin 1987)
gives $(i^* - i)\log 2 + (j^* - j)\log 3 \ge (\log 2)/(360 h^{13.3})$
for every other $(i, j) \in \operatorname{supp}(P)$. The single leading
term strictly dominates the remaining at most $r$ terms whenever

$$
m \cdot \frac{\log 2}{360 h^{13.3}} > 4^r(r + 1)^2 + \log(r(k + 2)),
$$

which holds automatically for $m > M_0(\varepsilon)$ (margin $> 2^{500}$
in `evidence/main.py`), contradicting $P(2^m, 3^m) = 0$ and proving
Clause (a1).

### 1.4 Step 4: Uniform $r < 27/\varepsilon^3$ and optimal $-1/3$ rate

For every $\varepsilon \in (0, 1/2]$, $k + 1 < (4\log 3 + 1)/\varepsilon$
and $h + 1 < ((4\log 3 + 2)\log 2 + 1/2)/\varepsilon^2$, giving the
uniform analytic bound

$$
r = (k + 1)(h + 1) - 1 < \frac{(4\log 3 + 1)\bigl((4\log 3 + 2)\log 2 + 1/2\bigr)}{\varepsilon^3} < \frac{27}{\varepsilon^3}
$$

(verified across $(0, 1/2]$ in `evidence/main.py`; asymptotically
$r \sim 16(\log 3)^2(\log 2)/\varepsilon^3 = 13.3853.../\varepsilon^3$).
Setting $\varepsilon(m) := 5\bigl(\frac{\log_2\log_2\log_2 m}{\log_2\log_2 m}\bigr)^{1/3}$
gives $r < \frac{27}{125}\frac{\log_2\log_2 m}{\log_2\log_2\log_2 m}$,
whence $\log_2\log_2 B(r, r + k, 1, 0) < \frac{81}{125}(1 + o(1))\log_2\log_2 m < \log_2\log_2 m$
for all $m \ge m_0$ ($\log_2\log_2 m_0 \le 10^5$), proving Clause (a2).

## 2. Proof of Clause (b) (effective conductor order growth at exponent $1 - o(1)$)

Let $m' := \operatorname{ord}_M(2) \ge 1$, so $M \mid (2^{m'} - 1)$ and
$M \mid (3^\Delta - 2^S)$. From $2^{m'} - 1 \ge M \ge e^{c L}$ and
$3^\Delta > 3^\Delta - 2^S \ge M \ge e^{c L}$, we have
$\min(2^{m'}, 3^\Delta) \ge e^{c L}$. Put
$x_0 := (3^\Delta - 2^S)/M$, $y_{1, 0} := (2^{m'} - 1)/M$,
$g_0 := \gcd(x_0, y_{1, 0})$, $M' := M g_0 \ge M$,
$x' := (3^\Delta - 2^S)/M'$, and $y'_i := (2^{i m'} - 1)/M'$
($1 \le i \le k$). Then $\gcd(x', y'_1) = 1$ and $\gcd(x', 6) = 1$.

Fix $h \ge 1$, put $r := (k + 1)(h + 1) - 1$, and form
$X \in \mathbb{Z}^r$ with coordinates $Y_i := 3^{h \Delta} y'_i$
($1 \le i \le k$),
$U_{i, j} := 2^{i m' + (j - 1)S} 3^{(h - j)\Delta} x'$
($1 \le i \le k, 1 \le j \le h$), and
$V_j := 2^{(j - 1)S} 3^{(h - j)\Delta} x'$ ($1 \le j \le h$).

- **Primitivity and generalized telescoping:** Since $V_1 = 3^{(h-1)\Delta} x'$
  is odd, $V_h = 2^{(h-1)S} x'$ is prime to $3$, and
  $\gcd(V_h, Y_1) \mid 2^{(h-1)S} 3^{h \Delta} \gcd(x', y'_1)$, we have
  $\gcd(X) = 1$. Putting
  $L_i(X) := Y_i - \sum_{j=1}^h U_{i, j} + \sum_{j=1}^h V_j$, the
  identity $(3^\Delta - 2^S)\sum_{j=1}^h 2^{(j-1)S} 3^{(h-j)\Delta} = 3^{h\Delta} - 2^{hS}$
  yields

  $$
  L_i(X) = 3^{h \Delta} y'_i - (3^{h \Delta} - 2^{h S}) y'_i = 2^{h S} y'_i \qquad (1 \le i \le k). \tag{3}
  $$

- **Unitriangular $p = 2$ frame:** Apply `L13653` at $K = \mathbb{Q}$,
  $T = \{2, 3\}$, $R = r + k$, $h(L) = 0$, $n = 0$, using the
  unitriangular basis $\{L_1, \dots, L_k, U_{i, j}, V_j\}$ at both
  $\infty$ and $p = 2$, and the coordinate basis at $p = 3$. Then
  $2^{h S}$ cancels identically between $\infty$ and $p = 2$, and
  $3^{k h \Delta}$ cancels identically across the $r$ coordinates,
  giving

  $$
  \prod_{v \in \{\infty, 2, 3\}} \prod_{t=0}^{r-1} |L_{t, v}(X)|_v \le \frac{3^{h \Delta} \cdot 2^{\frac{k(k + 1)}{2} m'}}{(M')^r}. \tag{4}
  $$

  Since $2^S < 3^\Delta$, $\|X\|_\infty < 2^{k m'} 3^{2 h \Delta}$.
  Assuming for contradiction that
  $m' < \frac{c}{(k + 3)\log 2}(h + 1) L$, our choice
  $k = \lceil (6\log 3)/c \rceil$ gives
  $(3 h \Delta \log 3)/r \le \frac{c}{2} L$ and
  $(k(k + 3) m' \log 2)/(2 r) < \frac{c}{2} L$, so
  $\Lambda(X) \le \|X\|_\infty^{-(r + 1)}$ at $n = 0$. Also
  $h_{\mathrm{proj}}(X) \ge h \Delta \log 3 \ge c h L > B_0(r, r + k, \{2, 3\}, 0)$
  for large $L$.

- **Minimal-subsum kill via `L13677(b)`:** `L13653` returns
  $c_{\mathrm{hyp}} \in \mathbb{Z}^r \setminus \{0\}$ with
  $\|c_{\mathrm{hyp}}\|_\infty \le Y_r$ and
  $P(2^{m'}, 3^\Delta 2^{-S}) = 0$ for the same nonzero polynomial
  $P(u, v)$ as in Clause (a) (coefficients bounded by $(k + 2) Y_r$).
  Take a minimal nonempty vanishing subsum $I \subseteq \operatorname{supp}(P)$
  ($2 \le |I| \le r + 1$) and divide by its gcd to obtain a primitive
  nondegenerate zero-sum tuple $w$ with $[w_t]_{\{2,3\}} \le (k + 2) Y_r$.
  Any two distinct pairs $(i_1, j_1) \neq (i_2, j_2)$ in $I$ differ in
  $v_3$ by at least $\Delta - \log_3((k + 2) Y_r)$ (if $j_1 \neq j_2$)
  or in $v_2$ by at least $m' - \log_2((k + 2) Y_r)$ (if $j_1 = j_2$,
  where $(h - j)S$ cancels identically). Hence
  $\|w\|_\infty \ge \min(3^\Delta, 2^{m'}) / ((k + 2) Y_r) \ge e^{c L}/((k + 2) Y_r)$.
  Applying `L13677` Clause (b) (Effective Evertse Corollary 1 at
  $S_0 = \{2, 3\}, \varepsilon = 1/2, t' = 1$) gives a contradiction
  once $c L > 2 L_{\mathrm{eff}}(r - 1, \{2, 3\}, 1/2) + (2 r + 3)\log((k + 2) Y_r)$.

- **Linear-$r$ optimization:** Since $k = \lceil (6\log 3)/c \rceil$ is
  fixed, $r = (k + 1)(h + 1) - 1 = O_c(h)$. Taking
  $h := \lfloor \frac{\log_2\log_2 L}{4(k + 1)\log_2\log_2\log_2 L} \rfloor$
  satisfies both thresholds for all $L \ge L_0(c)$ (`evidence/main.py`),
  giving the bound on $\operatorname{ord}_M(2)$, and
  $\operatorname{ord}_M(2^S) = \operatorname{ord}_M(2)/\gcd(S, \operatorname{ord}_M(2)) \ge \operatorname{ord}_M(2)/(3 L)$
  gives the second inequality.

## 3. Proof of Clause (c) (effective Silverman blowup via `L13674` and unbroken walls)

On $\widetilde{V} = \operatorname{Bl}_{(1, 1)}(\mathbb{P}^1_{\mathbb{Q}} \times \mathbb{P}^1_{\mathbb{Q}})$ with affine coordinates $(u, v)$ on $\mathbb{A}^2 \subset \mathbb{P}^1 \times \mathbb{P}^1$, take the canonical divisor $K_{\widetilde{V}} = \operatorname{div}\bigl(\pi^*(\frac{du}{u} \wedge \frac{dv}{v})\bigr) = -\pi^*(\{u = 0\} + \{u = \infty\} + \{v = 0\} + \{v = \infty\}) + E = -D + E$, toric boundary pullback $D = \pi^*(\{u \in \{0, \infty\}\} \cup \{v \in \{0, \infty\}\})$, and big divisor $A = \pi^*(\{u = \infty\} + \{v = \infty\})$. Because $\frac{du}{u} \wedge \frac{dv}{v}$ has simple poles along all four boundary components and $(1, 1) \notin D_0$ (while in chart $U_1$, $u = 1 + t_1, v = 1 + t_1 s_1$ gives $\pi^*(\frac{du}{u}\wedge\frac{dv}{v}) = \frac{t_1}{(1 + t_1)(1 + t_1 s_1)}\, dt_1 \wedge ds_1$ with exact order $+1$ along $E = \{t_1 = 0\}$), we have $K_{\widetilde{V}} + D = E$ **identically as divisors** (with class $-2 H_1 - 2 H_2 + E$ in $\operatorname{Pic}(\widetilde{V}) = \mathbb{Z} H_1 \oplus \mathbb{Z} H_2 \oplus \mathbb{Z} E$, where $H_1^2 = H_2^2 = 0$, $H_1 \cdot H_2 = 1$, $H_i \cdot E = 0$, $E^2 = -1$). Moreover $D$ has reduced normal crossings since $(1, 1) \notin D_0$, and $A^2 = 2 > 0$ with global sections $(\sigma_0, \sigma_1, \sigma_2) = (1, u, v) \in H^0(\widetilde{V}, \mathcal{O}(A))$ defining a birational map $\widetilde{V} \dashrightarrow \mathbb{P}^2$.

- **Explicit 5-chart affine blowup atlas:** Cover $\widetilde{V}$ by five $\mathbb{A}^2$-charts:
  1. $U_1$: coordinates $(t_1, s_1) = \bigl(u - 1,\; \frac{v - 1}{u - 1}\bigr)$ on $\pi^{-1}(\{u, v \neq \infty\}) \setminus \widetilde{\{u = 1\}}$;
  2. $U_2$: coordinates $(t_2, s_2) = \bigl(\frac{u - 1}{v - 1},\; v - 1\bigr)$ on $\pi^{-1}(\{u, v \neq \infty\}) \setminus \widetilde{\{v = 1\}}$;
  3. $U_3$: coordinates $\bigl(\frac{1}{u - 1},\; v\bigr)$ on $\{u \neq 1,\, v \neq \infty\}$ (missing $(1, 1)$, covering $\{u = \infty,\, v \neq \infty\}$);
  4. $U_4$: coordinates $\bigl(u,\; \frac{1}{v - 1}\bigr)$ on $\{u \neq \infty,\, v \neq 1\}$ (missing $(1, 1)$, covering $\{u \neq \infty,\, v = \infty\}$);
  5. $U_5$: coordinates $\bigl(\frac{1}{u - 1},\; \frac{1}{v - 1}\bigr)$ on $\{u \neq 1,\, v \neq 1\}$ (missing $(1, 1)$, covering $(\infty, \infty)$).

  Then $U_1 \cup U_2 = \pi^{-1}(\mathbb{A}^2)$ covers $E$ and all finite points, $U_3 \cup U_4 \cup U_5$ covers all strata at infinity, so $\bigcup_{i=1}^5 U_i = \widetilde{V}$, while $\bigcap_{i=1}^5 U_i = \{u \neq 1, \infty,\; v \neq 1, \infty\}$ (disjoint from $E$). With transcendence basis $\tau = (u, v)$ and $\sigma_0 = 1$, this defines a valid `Data K D A g_0` of fixed complexity $g_0$.

- **One-sided height estimate and both Vojta field branches:** Fix $\varepsilon > 0$, $S = \{\infty, 2, 3\}$ over $k = \mathbb{Q}$, and admissible Weil functions $(l_K, l_D, l_A)$ for $(K_{\widetilde{V}}, D, A)$. `L13674` (`VojtaExplicitWith fiveExponentials threeFold`) asserts the existence of a modulus $N \in \mathbb{N}^+$ satisfying $\Delta.\mathrm{IsModulus}(G(g_0), \varepsilon, l_K, l_D, l_A, N)$ (any numerical bound requires supplying an explicit $N$, which controls the $O_N(1)$ Weil normalization constants as $O(\log N)$). For any number field $F / \mathbb{Q}$ and any $S$-unit point $P = (u, v) \in (\mathcal{O}_{F, S}^\times)^2 \setminus \{(1, 1)\}$, at every finite place $w \nmid S$ we have $|u|_w = |v|_w = 1$, so $P$ lies in the unit-bounded locus of either chart $U_1$ (if $|v - 1|_w \le |u - 1|_w$) or $U_2$ (if $|u - 1|_w \le |v - 1|_w$), where the local equation $h_i = uv$ of $D$ satisfies $|h_i(P)|_w = 1$. If we fix the standard integral-model Weil function $l_D^{\mathrm{std}}(F, P, w) = |\log |u|_w| + |\log |v|_w|$ at finite places $w$, then $l_D^{\mathrm{std}}(F, P, w) = 0$ at every $w \nmid S$, giving the exact zero count $N_S^{(1)}(D, P) = 0$. For an arbitrary admissible Weil function $l_D$ of modulus $N$, `HasModulus` forces $l_D(F, P, w) = 0$ at every finite $w \nmid S$ with $w \nmid N$ (since $\mathrm{bound}_w(N) = 1$), while at places $w \mid N$ ($w \nmid S$) each summand in `truncatedCount` is bounded by $\log N(w)$; summing over $w \mid p$ for each $p \mid N$ yields the uniform bounded normalization error
  $$N_S^{(1)}(D, P) \;\le\; \frac{1}{[F : \mathbb{Q}]} \sum_{\substack{w \mid N \\ w \nmid S}} \log N(w) \;\le\; \sum_{\substack{p \mid N \\ p \notin S}} \log p \;\le\; \log N \;=\; O_N(1),$$
  which is absorbed into the $O_N(1)$ error below. Because $E = K_{\widetilde{V}} + D$ is effective, its local Weil function $\lambda_E(P, w)$ is bounded below by $-O_N(1)$ uniformly at every place $w \mid S$ (note that $\lambda_E(P, w)$ is NOT bounded above at $w \mid S$: e.g., over $\mathbb{Q}$, $P = (3^{2^j}, 3^{2^{j+1}})$ or $u = v = 3^{2^j}$ has $v_2(u - 1) = j + 2$, giving $\lambda_E(P, 2) = (j + 2)\log 2 \to +\infty$ for fixed $N$). Summing over all places therefore yields the **one-sided** estimate
  $$h_E^{\mathrm{fin}, \notin S}(P) := \frac{1}{[F : \mathbb{Q}]} \sum_{w \nmid S} \min\bigl(v_w(u - 1), v_w(v - 1)\bigr)\log N(w) \;\le\; h_E(P) + O_N(1) = h_{K_{\widetilde{V}}}(P) + h_D(P) + O_N(1),$$
  specializing over $F = \mathbb{Q}$ to $\log\gcd_{\{2, 3\}\text{-free}}(u - 1, v - 1) \le h_E(P) + O_N(1)$. Substituting $h_A(P) = h(u) + h(v) + O_N(1)$ and $N_S^{(1)}(D, P) \le \log N$ (or $= 0$ for $l_D^{\mathrm{std}}$) into `L13674` yields, for every $P \notin \Delta.\mathrm{exceptional}(\max(G(g_0), B))$:
  1. *Bounded-degree branch ($[F : \mathbb{Q}] \le r$, $B = \mathrm{threeFold}(g_0 + r, \lfloor \varepsilon^{-1} \rfloor)$):*
     $$h_E^{\mathrm{fin}, \notin S}(P) \;\le\; \varepsilon\bigl(h(u) + h(v)\bigr) + \log\operatorname{rd}(F) + B + \mathrm{weilTerm}(S, \varepsilon, N) + O_N(1),$$
     which at $F = \mathbb{Q}$ ($r = 1$, $\log\operatorname{rd}(\mathbb{Q}) = 0$) uses $B = \mathrm{threeFold}(g_0 + 1, \lfloor \varepsilon^{-1} \rfloor)$.
  2. *Unrestricted all-degree branch (all $F / \mathbb{Q}$, $B = \mathrm{threeFold}(g_0, \lfloor \varepsilon^{-1} \rfloor)$):*
     $$h_E^{\mathrm{fin}, \notin S}(P) \;\le\; \varepsilon\bigl(h(u) + h(v)\bigr) + 2^B\bigl(B + \mathrm{weilTerm}(S, \varepsilon, N)\bigr)\bigl(\log(2[F : \mathbb{Q}])\bigr)^B\bigl(1 + \log\operatorname{rd}(F)\bigr) + O_N(1).$$

- **Escape from `Delta.exceptional(e)` for $P = (2^m, 3^m)$ ($m \ge 1$):** Every $P = (2^m, 3^m)$ ($m \ge 1$) has $u = 2^m, v = 3^m \notin \{0, 1, \infty\}$, so $P \in \bigcap_{i=1}^5 U_i$, $P \notin (K_{\widetilde{V}} \cup D \cup A).\mathrm{support}$, and $\sigma_0(P) = 1 \neq 0$. Thus $P \in \Delta.\mathrm{exceptional}(e)$ ($e := \max(G(g_0), B) \ge 1$) implies the existence of a nonzero $H \in \mathbb{Z}[u, v]$ satisfying `L13674`'s predicate `Bounded e H` ($\deg H \le e$ and $\ell^1$-norm $\sum_a |c_a| \le 2^e$) with $H(2^m, 3^m) = 0$. Choosing $(i^*, j^*) \in \operatorname{supp}(H)$ maximizing $i\log 2 + j\log 3$, positivity of $2^m, 3^m$ forces $|\operatorname{supp}(H)| \ge 2$, while $|c_{i^*, j^*}| \ge 1$ and $\sum_{(i, j) \ne (i^*, j^*)} |c_{i, j}| \le 2^e - 1$. For every other $(i, j) \in \operatorname{supp}(H)$, we have $|i^* - i|, |j^* - j| \le \deg H \le e$, so `L328` ($|\log_2 3 - p/q| > 1/(360 q^{14.3})$ for all $p \in \mathbb{Z}, q \ge 1$) gives $(i^* - i)\log 2 + (j^* - j)\log 3 \ge (\log 2)/(360 e^{13.3})$. Hence
  $$\sum_{(i, j) \ne (i^*, j^*)} |c_{i, j}|\, 2^{m i} 3^{m j} \;\le\; (2^e - 1)\, 2^{-m/(360 e^{13.3})}\, 2^{m i^*} 3^{m j^*} \;<\; |c_{i^*, j^*}|\, 2^{m i^*} 3^{m j^*}$$
  whenever $2^e - 1 < 2^{m/(360 e^{13.3})}$, which holds identically for every $m \ge 360 e^{14.3}$ (as $2^{m/(360 e^{13.3})} \ge 2^e > 2^e - 1$), contradicting $H(2^m, 3^m) = 0$ and proving Clause (c1).

For Clause (c2), putting $C_0 := 2^{2 \cdot 10^{15}(g_0 + 2)^5}$,
`L13674` has $B = \operatorname{tower}(3, (\lfloor \varepsilon^{-1} \rfloor + 2)^{C_0})$,
so optimizing $\varepsilon(m)$ yields only
$\varepsilon_{\mathrm{Vojta}}(m) \asymp (\log\log\log m)^{-1/C_0}$,
exponentially slower than Clause (a2)'s
$(\log\log\log m / \log\log m)^{1/3}$ by one full exponential tower
level. For Clause (c3), fixed-dimension blowups cannot track unbounded
cycle rank, and exact bitmask arithmetic over $\mathbb{F}_2[t]$
(`evidence/main.py`) confirms that $w = (6, 2, 1, 1, 1, 1, 2)$ at
$(K, A) = (7, 14)$ has $\deg\gcd(\rho_t(w), \Delta_t) = 8 \ge A/2 = 7$. $\square$
