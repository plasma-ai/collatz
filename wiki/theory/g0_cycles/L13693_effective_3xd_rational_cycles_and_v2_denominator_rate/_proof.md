---
name: theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_proof
desc: |
  Complete proof of L13693: linear-in-(1 + ln rad(S_0)) S_0-unit Effective
  Evertse Theorem 2, effective 3x + d r-run and few-circuit cycle ceilings via
  monotone majorant B_bar_0(Q_den, r), exact (V2) denominator rate ln log_2 3,
  and conditional audit of L13505, L13496, and L13628.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_proof

[[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_index|..]]

***

This page proves [[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_index|L13693]] conditionally on `L13653`, `L13637`, and `L13655`, building on `L13677`, `L13678`, `L13680`, `L328`, `L13496`, `L13499`, `L13505`, `L13578`, `L13581`, and `L13628`. Throughout, $b := \log_2(3/2)$, $\alpha := \log_2 3 = 1.5849625007\dots$, and $Q := 1 + 2 b = 2 \log_2 3 - 1$.

## 1. Proof of Clause (a) (Generalized $S_0$-Unit Effective Evertse Theorem 2)

Repeat the strong induction of `L13677` on $r \ge 1$ verbatim with $T := S_0 \supseteq \{2, 3\}$ replacing $\{2, 3\}$:

- **Base $r = 1$:** $P_{S_0}(x_0) = [x_0]_{S_0} \ge 1 \ge |x_0|^{-\varepsilon}$.
- **Primitive reduction ($r \ge 2$):** Writing $x = g x'$ with $x' \in \mathbb{Z}^r$ primitive gives $P_{S_0}(x) = [g]_{S_0}^r P_{S_0}(x') \ge P_{S_0}(x')$ and $\|x\|_\infty^{-\varepsilon} \le \|x'\|_\infty^{-\varepsilon}$. Assume $x$ primitive, so $\|x\|_v = 1$ for every $v \in S_0$ and $h_{\mathrm{proj}}(x) = \ln \|x\|_\infty$. Pick $m_0$ with $|x_{m_0}|_2 = 1$, put $n := \lceil 1/\varepsilon \rceil \ge 1$, and assume $P_{S_0}(x) \le \|x\|_\infty^{-\varepsilon} \le \|x\|_\infty^{-1/(n+1)}$.
- Apply `L13653` over $\mathbb{Q}$ ($d = 1, \ln|\Delta_\mathbb{Q}| = 0$) with $R = r + 1$ forms $L_0, \dots, L_{r-1}$ (coordinates), $L_r(z) = \sum z_k$ ($h(L) = 0$), and $T = S_0$ ($\sum_{v \in T} \ln N(v) = \ln \operatorname{rad}(S_0)$), using coordinate frames at $v \in \{\infty\} \cup (S_0 \setminus \{2\})$ and $\{L_j : j \ne m_0\} \cup \{L_r\}$ at $v = 2$. Then $\Lambda(x) = \|x\|_\infty^{-r} P_{S_0}(x) \le H_\mathbb{Q}(x)^{-(r + 1/(n+1))}$.
- **Case 1 ($h_{\mathrm{proj}}(x) \le B_0(r, n; S_0)$):** $P_{S_0}(x) \ge (r \|x\|_\infty)^{-1} \ge \frac{1}{r} e^{-B_0(r, n; S_0)}$, and since $\operatorname{rad}(S_0) \ge 6 \implies B_0(r, n; S_0) > 2^{10^{150}} \gg \ln r$, we get $\log_2 r + B_0(r, n; S_0)/\ln 2 < \frac{2}{\ln 2} B_0(r, n; S_0)$.
- **Case 2 ($h_{\mathrm{proj}}(x) > B_0(r, n; S_0)$):** `L13653` returns a primitive hyperplane $a \cdot x = 0$ with $\|a\|_\infty \le A_r := \exp(4^r(r + 1)^2)$, **completely independent of $S_0$**. At $r = 2$ this forces $h_{\mathrm{proj}}(x) = h_{\mathrm{proj}}(a) \le 144 < B_0(2, n; S_0)$, impossible. For $r \ge 3$, Subcases 2a ($m_0 \in I$) and 2b ($m_0 \notin I$) use $[w_k]_{S_0} = [a_{j^*} - a_k]_{S_0} [x_k]_{S_0} \le (2 A_r)[x_k]_{S_0}$ and yield total negative base-$2$ exponent at most $(r + 2)(1 + \log_2 A_r) + \frac{4}{\ln 2} B_0(r - 1, 2n; S_0)$. Because $1 + \ln \operatorname{rad}(S_0)$ cancels identically in $B_0(r, n; S_0)/B_0(r - 1, 2n; S_0) = \operatorname{singleBound}(r, r + 1, 1, n)/\operatorname{singleBound}(r - 1, r, 1, 2n) > 2^{10^{150}}$, the root term dominates and closes the induction.

## 2. Proof of Clause (b) (Effective $3x + d$ $r$-Run & Cycle Ceilings)

Starting at odd $y_0 = y \ge 1$ under $T_d$, write $y_i + d = 2^{d_i} a_i$ ($d_i \ge 1$, $a_i \ge 1$ odd) at the heads $y_0, \dots, y_{r-1}$ of the first $r$ maximal odd runs. Since $T_d(z) + d = \frac{3}{2}(z + d)$ for odd $z$, the exit of run $i$ is $3^{d_i} a_i - d > \frac{3}{2}(1 + d) - d > 1$, an even integer $\ge 2$. Letting $G_i = v_2(3^{d_i} a_i - d) \ge 1$ gives $2^{G_i + d_{i+1}} a_{i+1} = 3^{d_i} a_i + d(2^{G_i} - 1)$ ($0 \le i \le r - 2$). Setting $L_i = G_i + d_{i+1}$, $S_i = \sum_{j < i} L_j$, $N = S_{r-1} = \sum_{i=0}^{r-2} G_i + D - d_0$ ($D = D_r^{(d)}(y) = \sum_{i=0}^{r-1} d_i$), and $e_i = \sum_{j=i}^{r-2} d_j$, define
$$Z_0 := 3^{e_0} a_0, \qquad Z_{i+1} := 2^{S_i} 3^{e_{i+1}} d (2^{G_i} - 1) \qquad (0 \le i \le r - 2).$$
Telescoping gives $\sum_{k=0}^{r-1} Z_k = 2^N a_{r-1}$ ($a_{r-1}$ odd), with $Z_0$ odd and all $Z_k > 0$ (no vanishing subsum). Putting $S_d = \{2, 3\} \cup \{p \mid d\}$ ($\operatorname{rad}(S_d) = \operatorname{rad}(6 d)$) cancels $d$ identically from $[Z_{i+1}]_{S_d}$: $[Z_0]_{S_d} \le a_0$ and $[Z_{i+1}]_{S_d} = [2^{G_i} - 1]_{S_d} < 2^{G_i}$.

Since odd steps add $b$ to $h_d$ and even steps decrease $h_d$, we have $h_d(y_i) \le h_d(y) + b(d_0 + \dots + d_{i-1})$, $G_i < b d_i + h_d(y_i) \le h_d(y) + b D$, and $\log_2 \max_k Z_k \le N + \log_2 a_{r-1} < r h_d(y) + (1 + (r + 1)b) D$. Applying Clause (a) to $Z$ at $S_0 = S_d$ and taking $\log_2$ cancels both $\sum G_i$ and $d_0$ identically:
$$(1 - (1 + (r + 1)b)\varepsilon) D < (1 + r\varepsilon) h_d(y) + c_0(r, \varepsilon; S_d).$$
Substituting $\varepsilon = \varepsilon_{r, \lambda} = \frac{\lambda - 1}{r + (1 + (r + 1)b)\lambda}$ yields $\frac{1 + r\varepsilon}{1 - (1 + (r + 1)b)\varepsilon} = \lambda$ identically, proving the $r$-run ceiling $D_r^{(d)}(y) < \lambda h_d(y) + C_d(r, \lambda)$.

For a positive $T_d$-cycle with $K \ge 1$ odd elements, $n \ge 2$ total elements, $m \ge 1$ circuits, and least element $y_{\min} \ge 1$, `L328` gives
$$\frac{\ln 2}{360} K^{-133/10} < n \ln 2 - K \ln 3 = \sum_{y \text{ odd}} \ln\!\left(1 + \frac{d}{3 y}\right) < \frac{d K}{3 y_{\min}} \implies y_{\min} < \frac{120}{\ln 2} d K^{143/10},$$
so $h_d(y_{\min}) < \log_2 d + \frac{143}{10} \log_2 K + 7.45$ (as $\log_2(1 + 120/\ln 2) = 7.44397\dots < 7.45$). Partitioning the $m$ circuits into $q_0 = \lceil m/r \rceil < m/r + 1$ blocks of at most $r$ runs and setting $M_j := h_d(y^{(j)}) + C_d(r, 2)/2$, the $r$-run bound at $\lambda = 2$ gives $D^{(j)} < 2 M_j$ and $M_{j+1} < Q M_j$, hence $K < \frac{Q^{m/r + 1}}{b} M_0$, i.e., $K < A \ln K + B$ with $A = A_0 Q^{m/r}$ and $B = B_0(d, r) Q^{m/r}$. Since $\ln K < 2\sqrt{K}$ and $B > 1$, $\sqrt{K} < 2 A + \sqrt{B}$, yielding $K < 8 A^2 + 2 B = 8 A_0^2 Q^{2m/r} + 2 B_0(d, r) Q^{m/r}$. Because $\operatorname{rad}(6 q) \le 6 q \le 6 Q_{\mathrm{den}}$ for every odd $1 \le q \le Q_{\mathrm{den}}$, $B_0(q, r) \le \overline{B}_0(Q_{\mathrm{den}}, r)$ unconditionally (avoiding non-monotonicity of $\operatorname{rad}$). When $m < c \ln K$ and $r_c = \max(2, \lceil 4 c \ln Q \rceil)$, $Q^{2m/r_c} < K^{1/2}$ and $Q^{m/r_c} < K^{1/4} \le K^{1/2}$, giving $K < (8 A_0^2 + 2 \overline{B}_0(Q_{\mathrm{den}}, r_c))^2$. (Sharpness control: on $d = 2^{2K} - 3^K$, $y_0 = 3^K - 2^K$ is a positive 1-circuit $T_d$-cycle with $K \approx \frac{1}{2}\log_2 d$.)

## 3. Proof of Clause (c) (Exact `(V2)` Double-Exponential Denominator Rate)

Scaling a reduced `(V2)` rational cycle $C_m$ of odd denominator $q_m$ by $q_m$ yields a positive integer $T_{q_m}$-cycle with the same $(K_m, n_m, m)$. Since $C_{q_m}(r, 2) \le C_*(r)(1 + \ln 6 + (\ln 2)\log_2 q_m)$, Clause (b) gives $2 B_0(q_m, r) Q^{m/r} > K_m - 8 A_0^2 Q^{2m/r}$. If $K_m \ge c_0 \theta^m$ ($\theta > 1$), fixing any $r > \frac{2 \ln Q}{\ln \theta}$ (at $\theta = \alpha$, already $r = 4$ gives $Q^{1/2} = 1.47306\dots < 1.58496\dots = \alpha$) ensures $8 A_0^2 Q^{2m/r} \le \frac{1}{2} K_m$ for all large $m$, whence $\log_2 q_m > c_1(r) c_0 (\theta Q^{-1/r})^m$. Taking $\ln$, dividing by $m$, and letting $m \to \infty$ then $r \to \infty$ gives $\liminf_{m \to \infty} (\ln \log_2 q_m)/m \ge \ln \theta$. At $\theta = \alpha$, `L13581(1)` gives $q_m < 2^{273 m \alpha^m}$, whence $\limsup_{m \to \infty} (\ln \log_2 q_m)/m \le \ln \alpha$, pinning $\lim_{m \to \infty} (\ln \log_2 q_m)/m = \ln \log_2 3 = 0.4605607\dots$.

## 4. Proof of Clause (d) (Conditional Audit of `L13505`, `L13496`, & `L13628`)

- **`L13505`:** On $3^K + \Delta = 2^n$, `L13637` and `L13653` ($r = 2$) yield only exponentially decaying lower bounds $2^{-\varepsilon n}$, which lose by $> 1000$ bits at $K = 10^6$ to `L13505(b)`'s polynomial Salikhov–Wu–Wang bound $2^{-53} K^{-25/6}$ (and cannot touch `L13505(a)`'s finite tree below $2^{8192}$). In `L13505(b)` Lemma 4.1, prime distribution enters only via Dusart's Proposition 5.1 ($\theta(x) - x < x/36260$) weakened to Schoenfeld's unconditional $1.000081 x$ ($x \ge 2^{18}$); at $h = 2^{18}$, Schoenfeld's RH bound $\frac{1}{8\pi}\sqrt{h}(\ln h)^2 \approx 0.0121 h$ is weaker than $1.000081 h$, and even deleting the entire $8.1 \times 10^{-5}$ PNT constant shifts $25/6$ by $< 10^{-3}$, leaving the $5/2$ spread barrier unchanged.
- **`L13496` / `L13628`:** Via `L13678`, `L13653` upgrades the asymptotic exponents from $F(V) \le 10 V^{19/20}$ to $C_1^{\mathrm{eff}} V^{9219/10000}$, $\sum \eta_C$ from $Z^{-1/20}$ to $Z^{-781/10000}$, and flat cycles from $K^{-1/380}$ to $K^{-609961/92190000}$ ($> 1/152$). Because $C_1^{\mathrm{eff}} \gg 2^{2^{500}} \gg 2^{68}$, `L13496(b)`'s finite `(H68)` bound $\sum \eta_C < 1/4$ remains strictly owned by elementary `L13496(a)`. $\square$
