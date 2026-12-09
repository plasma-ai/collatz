---
name: theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_proof
desc: |
  Proof of L13701: strictly positive-summand (rho + 1)-term master inequality
  via L13653/L13677, convex-combination reduction to rate 1/3 (3/10 at C = 3
  and N_0 = 2^(2^(10^4)), sub-2 non-contracting entrance alpha + 2 eps),
  adaptive contracting-height stopping-time partition yielding 0.3521880375...
  > 7/20 for all positive orbits without H1, and optimality plus three-site
  positive-integrality/+1-sign controls.
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_proof

[[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|..]]

***

This page proves
[[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|L13701]],
conditional on the provisional statements-only import
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
(imported through
[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]).
Clause (d) and all algebraic orbit identities hold unconditionally.

## Notation and `L13653`/`L13677` parameters

Let $T(x) = x/2$ ($x$ even) and $T(x) = (3x + 1)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$. Write $\alpha := \log_2 3 = 1.5849625007...$ and
$b(n) := \lfloor \log_2 n \rfloor + 1$, so $b(n) - 1 < \log_2(n + 1) \le b(n)$
for every integer $n \ge 1$. For any $a \ge 1$ and $N \ge 1$, let $O_N(a)$ and
$E_N(a) = N - O_N(a)$ denote the counts of odd and even terms among
$a, T(a), \dots, T^{N-1}(a)$, and let $\rho_N(a)$ denote the number of maximal
consecutive blocks of even terms ("gaps") in $[0, N)$. For $S_0 = \{2, 3\}$,
write $[v]_{\{2,3\}} := |v| \cdot 2^{-v_2(v)} 3^{-v_3(v)}$ for the
$\{2, 3\}$-free part of $v \in \mathbb{Z} \setminus \{0\}$.

Respecting the `L13653` conventions (`relativeLogHeight` $= H_K(x)$
multiplicative, `affineHeight` $= h_{\mathrm{proj}}(x) = \frac{1}{d}\ln H_K(x)$
projective, and `singleBound(r, R, d, t')` with dimension $r$ first and
precision index $t'$ last), define for $r \ge 2$, $R \ge r$, $d \ge 1$,
$t' \ge 0$:

$$
E(r, R, d, t') := \bigl(16(r + R + 1)\bigr)^{3r + 70} (d + 1)^7 (t' + 1)^6 \bigl(\lfloor \log_2((d + 1)(t' + 1)) \rfloor + 1\bigr)^7, \qquad B(r, R, d, t') := 2^{E(r, R, d, t')}.
$$

By `L13677`, for $S_0 = \{2, 3\}$ ($|S| = 3$, $P_{\{2,3\}} = \ln 6$), $n \ge 1$,
and $\delta \in (0, 1]$ with $t' := \max(0, \lceil 1/\delta \rceil - 1)$, set

$$
L_{\mathrm{eff}}(n, \{2, 3\}, \delta) := 6 n (1 + \ln 6) \cdot B(n + 1, n + 2, 1, t').
$$

Every tuple $X = (X_0, \dots, X_n) \in (\mathbb{Z} \setminus \{0\})^{n+1}$ with
no nonempty vanishing subsum satisfies at $T = \{2\}$:

$$
\frac{\bigl(\prod_{j=0}^n [X_j]_{\{2,3\}}\bigr) \cdot \bigl|\sum_{j=0}^n X_j\bigr|_2}{\|X\|_2} \;\ge\; \exp\!\bigl(-L_{\mathrm{eff}}(n, \{2, 3\}, \delta)\bigr) \cdot \|X\|_\infty^{-\delta}. \tag{E0}
$$

## 1. Proof of Clauses (a) and (b) (positive-summand $(\rho + 1)$-term engine)

### Step 1: Strictly positive $(\rho + 1)$-term identity

Let $x_t := T^t(a)$, $o(t) := O_t(a)$, $O_N := o(N)$, $E_N := N - O_N$, and
let $[s_1, s_1 + g_1), \dots, [s_\rho, s_\rho + g_\rho) \subset [0, N)$ be
the $\rho := \rho_N(a)$ maximal gaps in $[0, N)$, so $g_j \ge 1$ and
$\sum_{j=1}^\rho g_j = E_N$. By the exact shortcut-orbit expansion (`L13685`),

$$
2^N (x_N + 1) = 3^{O_N}(a + 1) + \sum_{j=1}^\rho 2^{s_j} 3^{O_N - o(s_j)} (2^{g_j} - 1).
$$

Define the $\rho + 1$ strictly positive integers

$$
X_0 := 3^{O_N}(a + 1) \ge 2, \qquad X_j := 2^{s_j} 3^{O_N - o(s_j)} (2^{g_j} - 1) \ge 1 \quad (1 \le j \le \rho).
$$

Because every $X_j > 0$, every nonempty subsum $\sum_{j \in I} X_j$ is strictly
positive. There is no vanishing subsum, eliminating `L13685`'s small-gap cut
completely and halving the ambient dimension in `L13653` from $2\rho + 1$ to
$\rho + 1$.

### Step 2: Positive-integer bounds on $E_N$ and $\|X\|_\infty$

Set $B_t := 2^t 3^{-o(t)}(x_t + 1)$. Each odd step satisfies
$x_{t+1} + 1 = \frac{3}{2}(x_t + 1)$ and preserves $B_t$. Across each gap
$[s_j, s_j + g_j)$ of a positive integer orbit, $2^{g_j} \mid x_{s_j}$ and
$x_{s_j} \ge 1$ force $x_{s_j} \ge 2^{g_j}$, hence

$$
\frac{B_{s_j + g_j}}{B_{s_j}} = \frac{2^{g_j}(x_{s_j} 2^{-g_j} + 1)}{x_{s_j} + 1} = 1 + \frac{2^{g_j} - 1}{x_{s_j} + 1} < 2.
$$

Inducting over the $\rho$ gaps gives $2^N 3^{-O_N}(x_N + 1) = B_N \le 2^\rho(a + 1)$.
Taking $\log_2$ and substituting $O_N = N - E_N$ yields

$$
N - \alpha(N - E_N) + \log_2(x_N + 1) \le \rho + \log_2(a + 1) \implies E_N \le \left(1 - \frac{1}{\alpha}\right) N + \frac{\log_2(a + 1) - \log_2(x_N + 1) + \rho}{\alpha}. \tag{E1}
$$

Moreover, every step of $T$ on $\mathbb{Z}_{\ge 1}$ obeys
$x_{t+1} + 1 \le \frac{3}{2}(x_t + 1)$ (exact equality on odd steps;
$x_t/2 + 1 \le x_t + 1 < \frac{3}{2}(x_t + 1)$ on even steps $x_t \ge 2$).
Therefore $x_N + 1 \le (3/2)^N(a + 1)$, and since every $X_j > 0$,

$$
\|X\|_\infty \;\le\; \sum_{j=0}^\rho X_j \;=\; 2^N(x_N + 1) \;\le\; 3^N(a + 1) \;=\; 2^{\alpha N + \log_2(a + 1)}. \tag{H1}
$$

### Step 3: Direct $(\rho + 1)$-term application of `L13677`

Assume $\rho \ge 1$ and fix $\delta \in (0, 1]$. Evaluate each factor of `(E0)`
at $n = \rho$, $S_0 = \{2, 3\}$, $T = \{2\}$:

- $[X_0]_{\{2,3\}} \le (a + 1) 2^{-v_2(a + 1)} = (a + 1)|X_0|_2 \le (a + 1)\|X\|_2$;
- For every $1 \le j \le \rho$, $[X_j]_{\{2,3\}} = [2^{g_j} - 1]_{\{2,3\}} \le 2^{g_j} - 1 < 2^{g_j}$, so $\prod_{j=1}^\rho [X_j]_{\{2,3\}} < 2^{\sum g_j} = 2^{E_N}$;
- $|X_0 + \dots + X_\rho|_2 = |2^N(x_N + 1)|_2 \le 2^{-N}$.

Substituting into `(E0)`, cancelling $\|X\|_2 > 0$, applying `(H1)`, and taking
$\log_2$ gives

$$
\log_2(a + 1) + E_N - N \;>\; -(\log_2 e) L_{\mathrm{eff}}(\rho, \{2, 3\}, \delta) - \delta\bigl(\alpha N + \log_2(a + 1)\bigr).
$$

Inserting `(E1)` for $E_N$:

$$
-\frac{1}{\alpha} N + \left(1 + \frac{1}{\alpha}\right)\log_2(a + 1) - \frac{1}{\alpha}\log_2(x_N + 1) + \frac{\rho}{\alpha} \;>\; -(\log_2 e) L_{\mathrm{eff}}(\rho, \{2, 3\}, \delta) - \delta \alpha N - \delta\log_2(a + 1).
$$

Rearranging and multiplying by $\alpha > 0$ yields the master inequality

$$
(1 - \alpha^2 \delta) N + \log_2(x_N + 1) - (1 + \alpha + \alpha\delta)\log_2(a + 1) \;\le\; \rho + \alpha(\log_2 e) L_{\mathrm{eff}}(\rho, \{2, 3\}, \delta). \tag{W3.1}
$$

Substituting $b(x_N) - 1 < \log_2(x_N + 1)$ and $\log_2(a + 1) \le b(a)$ gives
the bit-length form

$$
(1 - \alpha^2 \delta) N + b(x_N) - 1 - (1 + \alpha + \alpha\delta) b(a) \;<\; \rho + \alpha(\log_2 e) L_{\mathrm{eff}}(\rho, \{2, 3\}, \delta). \tag{W3.2}
$$

### Step 4: Convex-combination reduction and Clause (b) specializations

Assume $N + b(x_N) \ge (1 + \alpha + \varepsilon) b(a)$ with
$\varepsilon \in (0, 1)$ and $\eta \in (0, 1/3)$.

1. *Eliminating $\rho = 0$:* If $\rho = 0$, all $N$ steps are odd, so
   $2^N \mid (a + 1) \implies N \le \log_2(a + 1) \le b(a)$ and
   $x_N + 1 = (3/2)^N(a + 1) \implies b(x_N) < (\alpha - 1) N + b(a) + 1 \le \alpha b(a) + 1$.
   Thus $N + b(x_N) < (1 + \alpha) b(a) + 1$, contradicting the hypothesis
   unless $\varepsilon b(a) < 1$, which implies $N \le b(a) < 1/\varepsilon$.
   Hence $N_0(\varepsilon, \eta) > 1/\varepsilon$ forces $\rho \ge 1$.
2. *Cancelling $b(a)$:* From $x_N + 1 \le (3/2)^N(a + 1)$,
   $b(x_N) < (\alpha - 1) N + b(a) + 1$, so
   $(1 + \alpha + \varepsilon) b(a) \le N + b(x_N) < \alpha N + b(a) + 1$,
   giving $b(a) < \frac{\alpha N + 1}{\alpha + \varepsilon} < N + 1$ for
   $N \ge 1/\varepsilon$. Taking the convex combination of
   $N + b(x_N) - (1 + \alpha) b(a) \ge \varepsilon b(a)$ (weight
   $\frac{1 + \alpha}{1 + \alpha + \varepsilon}$) and
   $N + b(x_N) - (1 + \alpha) b(a) \ge N - (1 + \alpha) b(a) + 1$ (weight
   $\frac{\varepsilon}{1 + \alpha + \varepsilon}$) cancels $b(a)$ identically:

   $$
   N + b(x_N) - (1 + \alpha) b(a) \;\ge\; \frac{\varepsilon}{1 + \alpha + \varepsilon}(N + 1).
   $$

   Set $\delta_\varepsilon := \frac{\varepsilon}{2\alpha(\alpha + 1)(1 + \alpha + \varepsilon)} \in (0, 1/8)$
   and $t'_\varepsilon := \lceil 1/\delta_\varepsilon \rceil - 1$. Then
   $\alpha^2 \delta_\varepsilon N + \alpha\delta_\varepsilon b(a) + 1 < \alpha(\alpha + 1)\delta_\varepsilon N + (\alpha\delta_\varepsilon + 1) < \frac{\varepsilon}{2(1 + \alpha + \varepsilon)} N + 2$,
   so `(W3.2)` implies for every $N \ge \frac{8(1 + \alpha + \varepsilon)}{\varepsilon}$:

   $$
   \frac{\varepsilon}{4(1 + \alpha + \varepsilon)} N \;<\; \frac{\varepsilon}{2(1 + \alpha + \varepsilon)} N - 2 \;<\; \rho + 6\alpha(\log_2 e)(1 + \ln 6)\,\rho\, B(\rho + 1, \rho + 2, 1, t'_\varepsilon). \tag{W3.8}
   $$

   Because
   $\log_2\log_2 B(\rho + 1, \rho + 2, 1, t'_\varepsilon) = (3\rho + 73)\log_2(32\rho + 64) + 7 + 6\log_2(t'_\varepsilon + 1) + 7\log_2(\lfloor\log_2(2(t'_\varepsilon + 1))\rfloor + 1)$,
   at $\rho = \lfloor(\frac{1}{3} - \eta)\frac{\log_2\log_2 N}{\log_2\log_2\log_2 N}\rfloor$
   the double logarithm of the right-hand side is
   $(1 - 3\eta + o(1))\log_2\log_2 N$ while that of the left-hand side is
   $\log_2\log_2 N - o(1)$. Choosing $N_0(\varepsilon, \eta)$ explicitly so the
   former is strictly below the latter for all $N \ge N_0(\varepsilon, \eta)$
   contradicts `(W3.8)` and proves Clause (a).
3. *Clause (b1) ($C = 3$ at $N_0 = 2^{2^{10^4}}$):* If $N \ge 3 b(a)$ and
   $N \ge 2^{2^{10^4}}$, then $\rho \ge 1$ (since $\rho = 0 \implies N \le b(a) \le N/3$,
   impossible). Substituting $b(a) \le N/3$, $b(x_N) \ge 1$, and $\delta = 1/40$
   ($t' = 39$) into `(W3.2)` yields

   $$
   \left(\frac{2 - \alpha}{3} - \frac{\alpha^2 + \alpha/3}{40}\right) N \;<\; \rho + 6\alpha(\log_2 e)(1 + \ln 6)\,\rho\, B(\rho + 1, \rho + 2, 1, 39),
   $$

   with exact downward-truncated coefficient
   $\frac{2 - \alpha}{3} - \frac{\alpha^2 + \alpha/3}{40} = 0.0623351... > \frac{1}{17}$.
   Put $s := \log_2 \log_2 N \ge 10^4$, and suppose
   $\rho < \frac{3}{10} \frac{s}{\log_2 s}$. Replacing the integer $\rho$ by
   its continuous upper envelope $\rho_*(s) := \frac{3}{10} \frac{s}{\log_2 s}$
   avoids floor-jump discontinuities: for every real $s \ge 10^4$,
   $32\rho + 64 \le 32\rho_*(s) + 64 = (\frac{9.6}{\log_2 s} + \frac{64}{s}) s \le (\frac{9.6}{\log_2 10^4} + \frac{64}{10^4}) s = 0.72887\dots s < 0.73 s$,
   so $\log_2(32\rho + 64) < \log_2 s + \log_2(0.73) < \log_2 s - 0.454$.
   Using $K_{39} := 7 + 6\log_2(40) + 7\log_2 7 = 58.583\dots < 59$ and
   $\operatorname{RHS} < 41\rho\, 2^E < 2^{2E}$ (so $\log_2\log_2(\operatorname{RHS}) < \log_2 E + 1$),
   we obtain uniformly for all $s \ge 10^4$:
   $\log_2\log_2(\operatorname{RHS}) < (0.9 \frac{s}{\log_2 s} + 73)(\log_2 s - 0.454) + 60 < 0.9 s + 73\log_2 s + 27$,
   whereas $\log_2\log_2(N/17) = \log_2(2^s - \log_2 17) > s - 1$. The smooth
   margin $h(s) := (s - 1) - (0.9 s + 73\log_2 s + 27) = 0.1 s - 73\log_2 s - 28$
   satisfies $h(10^4) = 1.996\dots > 0$ and
   $h'(s) = 0.1 - \frac{73}{s\ln 2} > 0.089 > 0$ for all $s \ge 10^4$, proving
   $\log_2\log_2(\operatorname{RHS}) < \log_2\log_2(N/17)$ across the entire
   half-line $N \ge 2^{2^{10^4}}$.
4. *Clause (b2) (sub-$2$ non-contracting entrance):* Whenever
   $N \ge (\alpha + 2\varepsilon) b(a)$ and $b(x_N) \ge (1 - \varepsilon) b(a)$,
   $N + b(x_N) \ge (\alpha + 2\varepsilon + 1 - \varepsilon) b(a) = (1 + \alpha + \varepsilon) b(a)$,
   triggering Clause (a) immediately.

## 2. Proof of Clause (c) (adaptive contracting-height all-orbit partition)

Fix arbitrary $\varepsilon, \delta_0, \eta \in (0, 1/10)$ and any positive
integer $n \ge 1$. Set

$$
c := \alpha + 2\varepsilon, \qquad \gamma_c := 1 + (\alpha - 1) c, \qquad \gamma'_c := \gamma_c + \varepsilon.
$$

For large $t$, set

$$
L_{\min} := \lfloor t^{\delta_0} \rfloor, \qquad B_{\mathrm{fl}} := \frac{L_{\min}}{1 + \alpha + \varepsilon},
$$

and assume $t$ is large enough that
$L_{\min} \ge \max\bigl(b(n),\, 2 N_0(\varepsilon, \eta),\, \frac{\alpha(1 + \alpha + \varepsilon)}{\varepsilon},\, 40\bigr)$.
Starting from $t_0 := 0$ with $b_j := b(T^{t_j}(n))$, recursively define
$N_j$ and $t_{j+1} := t_j + N_j$ by:

- **Case F ($b_j \le B_{\mathrm{fl}}$):** $N_j := L_{\min}$.
- **Case A ($b_j > B_{\mathrm{fl}}$):** $N_j := \lceil c b_j \rceil$.

Let $M \ge 0$ be the largest index with $t_M \le t$ (so $t_M \le t < t_M + N_M$).

1. *Universal window-length floor:* For every $0 \le j \le M$,
   $N_j > \frac{1}{2} L_{\min} \ge N_0(\varepsilon, \eta)$ (in Case F,
   $N_j = L_{\min}$; in Case A,
   $N_j > \frac{\alpha + 2\varepsilon}{1 + \alpha + \varepsilon} L_{\min} > \frac{1}{2} L_{\min}$
   because $\frac{\alpha}{1 + \alpha} = 0.613147... > 1/2$).
2. *Height-growth and firing classification on completed windows $W_j = [t_j, t_{j+1})$ ($0 \le j < M$):*
   Since $b(T^{N_j}(x)) < b(x) + (\alpha - 1) N_j + 1$ unconditionally:
   - *Case F ($b_j \le B_{\mathrm{fl}}$, $N_j = L_{\min}$):*
     $N_j + b_{j+1} > L_{\min} = (1 + \alpha + \varepsilon) B_{\mathrm{fl}} \ge (1 + \alpha + \varepsilon) b_j$,
     so $W_j$ fires Clause (a), and
     $b_{j+1} < (\alpha - 1) L_{\min} + B_{\mathrm{fl}} + 1 < 0.97182\, L_{\min} + 1 < L_{\min}$
     (for $L_{\min} \ge 40$).
   - *Subcase A-fire ($b_j > B_{\mathrm{fl}}$, $b_{j+1} \ge (1 - \varepsilon) b_j$):*
     $N_j + b_{j+1} \ge (\alpha + 2\varepsilon) b_j + (1 - \varepsilon) b_j = (1 + \alpha + \varepsilon) b_j$,
     so $W_j$ fires Clause (a), and
     $b_{j+1} < b_j + (\alpha - 1)(c b_j + 1) + 1 = \gamma_c b_j + \alpha \le (\gamma_c + \alpha/B_{\mathrm{fl}}) b_j \le \gamma'_c b_j$
     (since $B_{\mathrm{fl}} \ge \alpha/\varepsilon$).
   - *Subcase A-drop ($b_j > B_{\mathrm{fl}}$, $b_{j+1} < (1 - \varepsilon) b_j$):*
     need not fire, but strictly contracts height by $b_{j+1} < (1 - \varepsilon) b_j$.
3. *Telescoping the total time budget $t < \sum_{j=0}^M N_j$:*
   Let $0 \le f_1 < \dots < f_K \le M - 1$ be the $K \ge 0$ firing windows, and
   set $f_0 := -1$, $f_{K+1} := M$, and $H_r := b_{f_r + 1}$ ($0 \le r \le K$,
   so $H_0 = b(n)$).
   - For each $0 \le r \le K$, every $j \in (f_r, f_{r+1})$ is Subcase A-drop,
     so $b_{f_r + 1 + s} \le (1 - \varepsilon)^s H_r$ for
     $0 \le s \le f_{r+1} - f_r - 1$. Every $j \in [f_r + 1, f_{r+1}]$ has
     either $N_j \le c b_j + 1 \le (c + 1) b_j$ (Case A) or $j = f_{r+1}$ with
     $N_j = L_{\min}$ (Case F), giving

     $$
     \sum_{j = f_r + 1}^{f_{r+1}} N_j \;\le\; \frac{c + 1}{\varepsilon} H_r + L_{\min} \qquad (0 \le r \le K).
     $$

   - For each $1 \le r \le K$, every step in $(f_{r-1}, f_r)$ strictly decreases
     $b$, so $b_{f_r} \le H_{r-1}$. Crossing $f_r$ yields
     $H_r = b_{f_r + 1} \le L_{\min}$ (Case F) or
     $H_r \le \gamma'_c b_{f_r} \le \gamma'_c H_{r-1}$ (Subcase A-fire).
     Inducting from $H_0 = b(n) \le L_{\min}$ yields
     $H_r \le (\gamma'_c)^r L_{\min}$ for all $0 \le r \le K$.
   - Summing over $r = 0, \dots, K$ and using
     $K + 1 \le \frac{\gamma'_c}{\ln \gamma'_c}(\gamma'_c)^K$ gives

     $$
     t \;<\; \sum_{j=0}^M N_j \;\le\; \left(K + 1 + \frac{c + 1}{\varepsilon}\frac{(\gamma'_c)^{K+1} - 1}{\gamma'_c - 1}\right) L_{\min} \;\le\; C(\varepsilon)(\gamma'_c)^K t^{\delta_0},
     $$

     with $C(\varepsilon) := \frac{\gamma'_c}{\ln \gamma'_c} + \frac{(c + 1)\gamma'_c}{\varepsilon(\gamma'_c - 1)}$.
     Taking $\log_2$ yields

     $$
     K \;>\; \frac{1 - \delta_0}{\log_2 \gamma'_c}\log_2 t - \frac{\log_2 C(\varepsilon)}{\log_2 \gamma'_c}.
     $$

4. *Disjoint-starts gap accumulation:* Each of the $K$ pairwise disjoint
   firing windows $W_{f_r} \subset [0, t)$ has length
   $N_{f_r} > \frac{1}{2} L_{\min} \ge N_0(\varepsilon, \eta)$, so
   $\rho(W_{f_r}) \ge (\frac{1}{3} - \eta)\frac{\log_2\log_2 N_{f_r}}{\log_2\log_2\log_2 N_{f_r}}$
   by Clause (a). Every maximal gap of $W_{f_r}$ after its first begins
   strictly inside $(t_{f_r}, t_{f_r + 1})$ and hence lies in a distinct
   maximal gap of $[0, t)$. Since $\log_2 N_{f_r} \ge \delta_0 \log_2 t - 2$,
   we have $\log_2\log_2 N_{f_r} = (1 - o(1))\log_2\log_2 t$ and
   $\log_2\log_2\log_2 N_{f_r} \le \log_2\log_2\log_2 t$, so

   $$
   \rho_t(n) \;\ge\; \sum_{r=1}^K \bigl(\rho(W_{f_r}) - 1\bigr) \;\ge\; \left(\frac{(1 - \delta_0)(\frac{1}{3} - \eta)}{\log_2 \gamma'_c} - o(1)\right)\frac{(\log_2 t)(\log_2\log_2 t)}{\log_2\log_2\log_2 t}.
   $$

   Letting $\varepsilon, \delta_0, \eta \to 0^+$ sends
   $\gamma'_c \to \gamma_\alpha = 1 + \alpha^2 - \alpha = 1.9271436279...$,
   giving
   $\frac{1}{3\log_2 \gamma_\alpha} = 0.3521880375... > \frac{7}{20}$.
   At $\varepsilon_0 = \delta_0 = \eta_0 = 10^{-4}$ and every
   $t \ge T_0(n) = \max(b(n)^{10^4}, 2^{2^{10^7}})$, put
   $s_t := \log_2\log_2 t \ge 10^7$. Because $t^{\delta_0} \ge b(n)$ is at
   least an integer, $L_{\min} = \lfloor t^{\delta_0} \rfloor \ge b(n)$ and
   $L_{\min} \gg \max(\frac{\alpha(1 + \alpha + \varepsilon_0)}{\varepsilon_0}, 40)$.
   Every firing window $W_{f_r}$ has $N_{f_r} > \frac{1}{2} L_{\min} > \frac{1}{4} t^{\delta_0}$,
   so $s_{\mathrm{win}} := \log_2\log_2 N_{f_r} > s_t - 13.29 \ge 9{,}999{,}986.71$.
   With $t'_{\varepsilon_0} = 211{,}823$ and $K_{t'_{\varepsilon_0}} = 142.89\dots < 143$,
   the continuous upper envelope $\rho \le (\frac{1}{3} - \eta_0)\frac{s_{\mathrm{win}}}{\log_2 s_{\mathrm{win}}}$
   gives $32\rho + 64 < 0.46\, s_{\mathrm{win}} < \frac{1}{2} s_{\mathrm{win}}$,
   hence $\log_2\log_2(\operatorname{RHS}(\mathrm{W3.8})) < (1 - 3\eta_0) s_{\mathrm{win}} + 73\log_2 s_{\mathrm{win}} + 71$,
   while $\log_2\log_2(\operatorname{LHS}(\mathrm{W3.8})) > s_{\mathrm{win}} - 1$.
   The smooth margin $h_c(s_{\mathrm{win}}) := 3\eta_0 s_{\mathrm{win}} - 73\log_2 s_{\mathrm{win}} - 72$
   satisfies $h_c(9{,}999{,}986) > 1230 > 0$ and
   $h'_c(s_{\mathrm{win}}) = 3 \times 10^{-4} - \frac{73}{s_{\mathrm{win}}\ln 2} > 2.8 \times 10^{-4} > 0$,
   so Clause (a) holds uniformly across all $s_t \ge 10^7$. Finally,
   $C(\varepsilon_0) = 53{,}731.12\dots < 2^{16}$ gives
   $K > \frac{1 - \delta_0 - 16/\log_2 t}{\log_2 \gamma'_c}\log_2 t > \frac{1 - \delta_0 - 10^{-10}}{\log_2 \gamma'_c}\log_2 t$,
   and since $\log_2 s_{\mathrm{win}} \le \log_2 s_t$,
   $\rho(W_{f_r}) - 1 \ge \bigl[(\frac{1}{3} - \eta_0)(1 - \frac{13.29}{s_t}) - \frac{\log_2 s_t}{s_t}\bigr]\frac{s_t}{\log_2 s_t}$.
   Both factors are strictly increasing on $s_t \ge 10^7$, taking their minimum
   at $s_t = 10^7$ with product $> 0.35195 > 0.35 = 7/20$ uniformly for every
   $t \ge T_0(n)$.

## 3. Proof of Clause (d) (optimality and negative controls)

- *Sharpness of $c \to \alpha^+$:* Any contracting-height adaptive rule
  $N_j = c b_j$ firing when $b_{j+1} \ge \lambda b_j$ requires
  $c + \lambda \ge 1 + \alpha$ (to trigger Clause (a)) and $\lambda < 1$ (so
  non-firing windows contract geometrically). Thus $c > \alpha$ is necessary,
  and $\gamma_c = 1 + (\alpha - 1) c$ is minimized strictly as $c \to \alpha^+$.
- *Three-site positive-integrality and $+1$-sign controls:*
  1. On the rational gap $4/7 \to 2/7 \to 1/7$ ($g = 2$), $B_0 = 4/7 + 1 = 11/7$
     and $B_2 = 4(1/7 + 1) = 32/7$, so $B_2/B_0 = 32/11 > 2$, breaking the
     integer inequality $B_{s+g}/B_s < 2$.
  2. On the period-65 rational cycle $1^{41} 0^{24}$ with
     $x_0 = (3^{41} - 2^{41})/Q$ and $Q = 2^{65} - 3^{41} > 1$, clearing
     denominators inserts $Q$ into every $[X_j]_{\{2,3\}}$, breaking
     $[X_j]_{\{2,3\}} < 2^{g_j}$ even though the gap multiplier is $< 2$.
  3. On the `3x - 1` sign-twin cycle $\{5, 7, 10\}$ ($5 \mapsto 7 \mapsto 10 \mapsto 5$),
     the gap summands carry a minus sign in $2^N(x_N - 1)$, allowing subsum
     cancellation and breaking strict positivity $X_j > 0$.

This contrasts cleanly with `L13697`, which preserves all-rational generality
at dimension $2\rho + 1$ and rate $1/7$ by absorbing $Q$ via linear forms. $\square$
