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
updated: 2026-12-08T05:20:00Z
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

In $\operatorname{Pic}(\widetilde{V}) = \mathbb{Z} H_1 \oplus \mathbb{Z} H_2 \oplus \mathbb{Z} E$
($H_1^2 = H_2^2 = 0$, $H_1 \cdot H_2 = 1$, $H_i \cdot E = 0$,
$E^2 = -1$): $K_{\widetilde{V}} = -2 H_1 - 2 H_2 + E$,
$D = 2 H_1 + 2 H_2$, so $K_{\widetilde{V}} + D = E$; $(1, 1) \notin D_0$
gives reduced normal crossings; and $A = H_1 + H_2$ has $A^2 = 2 > 0$
(big). For $\{2, 3\}$-units $u, v$, $P = (u, v)$ misses $D$ at every
prime $p \notin \{2, 3\}$, so $N_S^{(1)}(D, P) = 0$, while
$h_E(P) = \sum_{p \notin \{2,3\}} \min(v_p(u - 1), v_p(v - 1))\log p + O(\log N) = \log\gcd_{\{2,3\}\text{-free}}(u - 1, v - 1) + O(\log N)$.

Applying `L13674` (`vojtaExplicit` and `vojtaBothDegrees`) with
standard blowup charts whose intersection is
$\bigcap_i U_i = \{u, v \notin \{0, 1, \infty\}\}$, transcendence basis
$\tau = (u, v)$, and $\sigma_0 = 1$ keeps $P = (2^m, 3^m)$ ($m \ge 1$)
out of every chart-complement and support locus in `Delta.exceptional`,
while `L328` forces escape from the bounded-height hypersurface locus
of `Delta.exceptional(max(G(g_0), B))` once
$m > 360\max(G(g_0), B)^{14.3}$, proving Clause (c1).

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
