---
name: theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_proof
desc: |
  Complete proof of L13600: root-by-root bivariate lower bound via
  L591(A.1), self-contained (MG_1) and (MG_1^term) at entrance 10, and
  hybrid bisection (MG_k(C_k^hyb)).
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_proof

[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|..]]

***

Use the certified rational brackets
$\alpha_- := 1054/665 < \alpha < 485/306 =: \alpha_+ < 317/200$ and
$\delta_- := 389/665 < \delta < 179/306 =: \delta_+$, from
$2^{1054} < 3^{665}$, $3^{306} < 2^{485}$, and $3^{200} < 2^{317}$.

## Proof of clause (a) (root-by-root bivariate lower bound)

Define the score $s(i, j) := \log_2(x^i y^j) = j G - \delta d i$ and
$S_{\max} := \log_2 W = \max\{s(i, j) : a_{ij} \ne 0\}$. Call a support
point $(i, j)$ **kept** if $S_{\max} - s(i, j) \le d/100$, and
**unkept** otherwise. The unkept terms sum in absolute value to at most
$(D + 1)(J + 1) H W 2^{-d/100}$.

For each $j \in \{0, \dots, J\}$, at most one kept point has second
coordinate $j$, because changing $i$ by at least $1$ changes the score
by at least $\delta d > d/100$. Fix a kept point $(i_0, j_0)$ with
minimal $j_0$. For any two kept points $(i_0 + \Delta i_r, j_0 + \Delta j_r)$
($r = 1, 2$), we have $0 \le \Delta j_r \le J \le 4$ and
$|\Delta j_r(G/d) - \delta \Delta i_r| \le 1/100$. Eliminating $G/d$
gives
$$\delta |\Delta i_1 \Delta j_2 - \Delta i_2 \Delta j_1| \le \frac{\Delta j_1 + \Delta j_2}{100} \le \frac{8}{100} < \delta.$$

Because the determinant is an integer, it vanishes; all kept points lie
on a single line through $(i_0, j_0)$.

If only $(i_0, j_0)$ is kept, the kept sum has absolute value
$|a_{i_0, j_0}| W \ge W > W \cdot 2^{-2^{51}(1 + \log_2 H) L}$.
Otherwise let $(k, t) \in \mathbb{Z}^2$ with $t > 0$ and $\gcd(k, t) = 1$
be the primitive direction along the kept line. We must have $k \ge 0$,
since $k \le -1$ gives score change $t G - \delta d k \ge G + \delta d > d/100$.
The kept points are $(i_0 + s k, j_0 + s t)$ for a subset of
$0 \le s \le v$ with $1 \le v \le J \le 4$. Putting
$\theta := x^k y^t = 2^{t G + d k} / 3^{d k} > 0$, the kept sum equals
$$x^{i_0} y^{j_0} p(\theta), \qquad p(T) := \sum_{s=0}^v c_s T^s \in \mathbb{Z}[T], \quad |c_s| \le H, \quad c_0 c_v \ne 0,$$
with $x^{i_0} y^{j_0} \max(1, \theta^v) = W$. It suffices to establish
$$\frac{|p(\theta)|}{\max(1, \theta^v)} \ge 2^{-2^{51}(1 + \log_2 H) L}.$$

Factor $p(T) = c_v \prod_{r=1}^v (T - \beta_r)$ over $\mathbb{C}$. By
Cauchy's bound on $p(T)$ and $T^v p(1/T)$, every root satisfies
$(H + 1)^{-1} \le |\beta_r| \le H + 1$. Since $|c_v| \ge 1$, bound each
factor $|\theta - \beta_r| / \max(1, \theta)$ from below:

- **Case 1 ($\theta \ge 2(H + 1)$, which includes $k = 0$ since
  $2^G > 2H + 1$ gives $2^{t G} \ge 2H + 2$):**
  $|\theta - \beta_r| \ge \theta/2$, giving $|\theta - \beta_r|/\max(1, \theta) \ge 1/2$.

- **Case 2 ($\beta_r < 0$):**
  $|\theta - \beta_r| = \theta + |\beta_r| \ge \max(\theta, (H + 1)^{-1})$,
  giving $|\theta - \beta_r|/\max(1, \theta) \ge (H + 1)^{-1}$.

- **Case 3 ($\beta_r \in \mathbb{C} \setminus \mathbb{R}$ and
  $\theta < 2(H + 1)$):** Let $q(T) \in \mathbb{Z}[T]$ be the primitive
  irreducible factor of $p$ with roots $\beta_r, \overline{\beta_r}$,
  degree $d_q \in \{2, 3, 4\}$, and leading coefficient $a_0 \mid c_v$.
  Since $1 \le |\operatorname{Disc}(q)| \le H^{2 d_q - 2}(2(H + 1))^{2\binom{d_q}{2} - 2}|\beta_r - \overline{\beta_r}|^2$,
  $|\theta - \beta_r| \ge \frac{1}{2}|\beta_r - \overline{\beta_r}|$,
  and $d_q - 1 + \binom{d_q}{2} \le 9$, we obtain
  $$\frac{|\theta - \beta_r|}{\max(1, \theta)} \ge \frac{1}{4(H + 1)} H^{-(d_q - 1)}\bigl(2(H + 1)\bigr)^{-(\binom{d_q}{2} - 1)} \ge \bigl(4(H + 1)\bigr)^{-10}.$$

- **Case 4 ($\beta_r > 0$, $\theta < 2(H + 1)$, and $k \ge 1$):** Here
  $d k \le d D \le N$ and $t G \le 4 N$, so
  $D_0 := \max(t G + d k,\, d k,\, 3) \le 5 N$, and $L = \log_2(2 N) \ge 11$
  gives $1 + \ln D_0 \le 1 + \ln(5/2) + L \ln 2 < L$.
  - *Subcase 4a ($\beta_r = 1$):* $\Delta := \theta - 1 = 2^{t G + d k} 3^{-d k} - 1 \ne 0$.
    Applying [[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]]
    with $l = 2$, $d_L = 1$, $(\eta_1, \eta_2) = (2, 3)$, and integer
    parameters $(A_1, A_2) = (1, 2)$ yields
    $-\log_2 |\Delta| < \frac{1.4 \cdot 30^5 \cdot 2^{4.5} \cdot 2}{\ln 2} L < 2^{32} L$.
  - *Subcase 4b ($\beta_r \ne 1$):* Let $q(T) \in \mathbb{Z}[T]$ be the
    primitive irreducible factor of $p$ with root $\beta_r$; then
    $L_{\mathrm{fld}} = \mathbb{Q}(\beta_r) \subset \mathbb{R}$ has
    degree $d_L \in \{1, 2, 3, 4\}$. Put
    $\Delta := \theta/\beta_r - 1 = 2^{t G + d k} 3^{-d k} \beta_r^{-1} - 1$.
    If $\Delta = 0$, then $\beta_r = 2^{t G + d k}/3^{d k}$ in lowest
    terms forces $3^{d k} \mid c_v$, contradicting
    $3^{d k} \ge 3^d > H \ge |c_v|$. By Mahler's measure inequality,
    $d_L h(\beta_r) = \ln M(q) \le \ln M(p) \le \ln(\sqrt{5} H) < 1 + \ln H$
    and $|\ln \beta_r| \le \ln(H + 1) < 1 + \ln H$. Choosing integer
    parameters $A_1 := 3 > 4\ln 2$, $A_2 := 5 > 4\ln 3$, and
    $A_3 := \lceil 1 + \ln H \rceil \le 2(1 + \log_2 H)$,
    [[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]]
    applies verbatim ($l = 3$, $d_L \le 4$), yielding
    $$-\log_2 |\Delta| < \frac{1.4 \cdot 30^6 \cdot 3^{4.5} \cdot 4^2 (1 + \ln 4) \cdot 3 \cdot 5 \cdot 2}{\ln 2}(1 + \log_2 H) L < 2.3662 \cdot 10^{14}(1 + \log_2 H) L.$$

    Since $|\theta - \beta_r|/\max(1, \theta) \ge |\Delta| / (2(H + 1)^2)$,
    multiplying over all $v \le 4$ roots gives total base-$2$ loss at
    most
    $$4 \cdot 2.3662 \cdot 10^{14}(1 + \log_2 H) L + 40 \log_2(4(H + 1)) < 2^{51}(1 + \log_2 H) L,$$
    completing clause (a).

## Proof of clause (b) (complete `(MG_1)` and `(MG_1^term)` at entrance $10$)

Suppose $\rho := \rho_N(n) \le L / (100 \log_2 L)$ with
$N \ge \max(2^{2^{80}},\, 10(1 + b(n)))$. Put $G_* = [p_1, t_1)$ with
length $G = t_1 - p_1$. If $t_1 \ge N/2$, then $t_1 \ge 5(1 + b(n))$
and $t_1 \ge 2^{1000}$, and $[0, t_1)$ ends in $G_*$ with at most
$E' \le N^{4/5}/10^7$ even terms before $G_*$; applying
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a)]]
contradicts $\rho \le L/(100 \log_2 L)$. Hence $t_1 < N/2$. Since
$2^G \le T^{p_1}(n) < (3/2)^{p_1}(n + 1) \le 2^{\delta p_1 + b(n)}$,
we get $\alpha G < (0.5\delta + 0.1) N$, so $G < 0.2477 N < N/4$.

When $G_{\mathrm{end}} \ge 1$ starting at $p_{\mathrm{end}} > t_1$ is
also excluded, $G_{\mathrm{end}} < \delta p_{\mathrm{end}} + N/10$
implies $N < \alpha p_{\mathrm{end}} + N/10$, hence
$$p_{\mathrm{end}} > \frac{9}{10 \alpha_+} N > 0.5678 N \implies p_{\mathrm{end}} - t_1 > 0.0678 N.$$

**Step 1 (Dirichlet grid).** Set $m_0 := 10^7$ and $Q := \lceil L^2 \rceil$.
Let $o_i \in [0, N]$ ($1 \le i \le \rho$) be the odd count before gap
$i$. Pigeonhole on the $Q^\rho + 1$ points
$(\{j m_0 o_1 / N\}, \dots, \{j m_0 o_\rho / N\})$ in $[0, 1)^\rho$
yields $k \in \{1, \dots, Q^\rho\}$, $m := m_0 k$,
$d := \lfloor N / m \rfloor$, $M := d m$, and nondecreasing integers
$l_i \in [0, m]$ with $|m o_i / N - l_i| \le 1/Q$. Thus
$$|o_i - d l_i| < \frac{N}{m Q} + m \le \left\lceil \frac{d + 1}{Q} \right\rceil + m =: R.$$

For $L \ge 2^{80}$ and $\rho \le L/(100 \log_2 L)$, we have
$m \le N^{1/30}$, $d \ge N^{29/30}/2$, $N - m < M \le N$,
$R \le 3 d / L^2$, and $E' + m + L + 10 \le d / L^2$.

**Step 2 (Exact orbit polynomials).** Iterating $y_{j+1} = 3 y_j / 2$
(odd) and $y_{j+1} = (y_j + 1)/2$ (even) on $y_j = T^j(n) + 1$ up to
any $t \ge 0$ yields
$$n + 1 + \sum_i 2^{e_i}(2^{g_i} - 1) q^{o_i} = 2^t 3^{-(t - E_t(n))}\bigl(T^t(n) + 1\bigr).$$

Let $G_*$ have counts $(o_*, e_*)$ and grid index $l_*$. Set
$B := 6^R$, $Z := B(n + 1)$, $a_i := B q^{o_i - d l_i} \in [1, 9^R] \cap \mathbb{Z}$,
$x := q^d$, $y := 2^G$, and define $S_0, S_1 \in \mathbb{Z}[X]$:

- $S_0(X) := \sum_{p_i < p_*} 2^{e_i}(2^{g_i} - 1) a_i X^{l_i} - 2^{e_*} a_* X^{l_*}$;

- in `(MG_1)` (at $t = N$):
  $S_1(X) := 2^{e_*} a_* X^{l_*} + \sum_{p_i > p_*} 2^{e_i - G}(2^{g_i} - 1) a_i X^{l_i}$;

- in `(MG_1^term)` (at $t = p_{\mathrm{end}}$, moving
  $2^{p_{\mathrm{end}}} 3^{-o_{\mathrm{end}}}$ from $T^{p_{\mathrm{end}}}(n) + 1$
  to the left):
  $$S_1(X) := 2^{e_*} a_* X^{l_*} + \sum_{p_* < p_i < p_{\mathrm{end}}} 2^{e_i - G}(2^{g_i} - 1) a_i X^{l_i} - 2^{e_{\mathrm{end}} - G} a_{\mathrm{end}} X^{l_{\mathrm{end}}}.$$

In both cases: (1) $Z + S_0(x) + y S_1(x) \in 2^M \mathbb{Z}_{(2)}$ and
$Z + S_0(x) + y S_1(x) \ge \frac{2}{3} Z$; (2) $\deg S_0 \le l_*$,
$X^{l_*} \mid S_1$, $\deg S_1 \le m$, and all integer coefficients of
$S_0, S_1$ have magnitude at most $C := (\rho + 1) 9^R 2^{E'}$;
(3) $Z + S_0(x) = B 2^{e_*} q^{o_*} T^{p_*}(n) \ge \frac{2}{3} Z$ and
$y x^{l_*} \le Z$; and (4) setting $F(X) := S_1(X)/X^{l_*}$, we have
$F(0) \ge 2^{e_*} a_* \ge 1$ (in `(MG_1^term)`,
$o_{\mathrm{end}} - o_* \ge (p_{\mathrm{end}} - t_1) - E' > 0.066 N \gg 2 R$
forces $l_{\mathrm{end}} > l_*$ strictly).

Put $s := l_*/m$, $g := G/M$, $D_* := 283/500 = 0.566$. Then
$s + g \le 50005/100000$, $g < 251/1000$, and
$\log_2 Z \le N/10 + R \log_2 6$.

**Case A ($s \le 2 D_* - 1 + g = 33/250 + g$).** Set
$m_1 := m - \lfloor G/d \rfloor$, $b := m_1 - l_* > 0.49 m$, and
$k := \lceil b/2 + m/10000 \rceil < b$. Requiring
$X^b \mid (Q_1 - F A_1)$ for $Q_1, A_1 \in \mathbb{Z}[X]$ of degree
$\le k$ imposes $b \le m$ homogeneous equations in
$2(k + 1) \ge b + m/5000$ unknowns. Siegel's Lemma gives a nonzero pair
$(Q_1, A_1)$ of height $H_1$ with $\log_2 H_1 \ll d / L$. Put
$\Phi := (Z + S_0(x)) A_1(x) + y x^{l_*} Q_1(x)$. Then
$\Phi \in 2^M \mathbb{Z}_{(2)}$. At the least index $r \le k < b$ with
$(a_r, q_r) \ne (0, 0)$, we have $q_r = F(0) a_r$, so $a_r$ and $q_r$
are nonzero of the same sign, forcing $\Phi \ne 0$ since
$H_1 x / (1 - x) < 1/2$. Yet $l_* + k \le 0.5665 m$, so the positive
integer $3^{d(l_* + k)} |\Phi|$ is divisible by $2^M$ while
$\log_2(3^{d(l_* + k)} |\Phi|) < (0.5665 \cdot \frac{317}{200} + 0.10002) M = 0.9979225 M < M$,
contradiction.

**Case B ($s > 33/250 + g$).** Here $g < 36805/200000 < 1841/10000$,
$g - \delta s \le (1 - \delta_-)(1841/10000) - \delta_-(33/250) < -1/5000$
(so $y x^{l_*} \le 2^{-M/5000}$), and setting $a := \frac{12}{7} g$ gives
$\frac{12}{7}\delta_- > 1$ (so every allowed monomial has $x^i y^j \le 1$)
and $s - a > \frac{33}{250} - \frac{5}{7} g \ge \frac{1}{2000}$,
ensuring $\lceil j a m \rceil \le l_* + \lceil (j - 1) a m \rceil$ for
all $j \ge 1$. Put $D := \lfloor D_* m \rfloor$ and choose
$J \in \{4, 3, 2, 1\}$ according as $g$ lies in $(0, 3/40]$,
$(3/40, 1/10]$, $(1/10, 41/250]$, or $(41/250, 1841/10000]$. On each
interval, the homogeneous system zeroing all coefficients of
$P - (S_0 + Y S_1) A$ at $d i + j G < M$ on
$0 \le j \le J$, $\lceil j a m \rceil \le i \le D$ has asymptotic
unknown count $(2(J + 1) D_* - J(J + 1) a) m$ and equation count
$E(s, g) m$ summing $\min(1, D_* + s)$ ($j = 0$), $1 - j(g + a)$
($1 \le j \le J$), and $\max(0, 1 - (J + 1) g - s - J a)$ ($j = J + 1$).
Exact rational evaluation over all vertices of the piecewise-linear
subdivision gives minimum surplus $47/500 = 0.094$,
$18673/140000 = 0.133378...$, $19953/140000 = 0.142521...$, and
$19/100 = 0.19$ on the four intervals. Siegel's Lemma therefore
produces $(P, A)$ with $A \ne 0$ and $\log_2 H \le 13000 d / L^2$.

- **If $y \le 2 H + 1$:** $S := S_0 + y S_1 \in \mathbb{Z}[X]$ has
  degree $\le m$, coefficient height $\le 2^{14000 d / L^2}$,
  $Z + S(x) \in 2^{d m} \mathbb{Z}_{(2)}$, and $Z + S(x) \ge \frac{2}{3} Z$,
  contradicting
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(a)]].

- **If $y > 2 H + 1$:** Clause (a) applies since $3^d > H$ and
  $d D \le N$. Because $L \ge 2^{80}$,
  $2^{51}(1 + \log_2 H) L < 2^{65} d / L < d/10000$, giving
  $|A(x, y)| > \frac{1}{2} W 2^{-d/10000}$. Splitting each monomial of
  $P - S_0 A$ at $d i + j G < M$ (where it equals $Y S_1 A$, bounded by
  $2 J (D + 1) C H W \cdot 2^{-M/5000}$) versus $d i + j G \ge M$
  (where $P$ vanishes because $D_* + J g \le 0.894 < 1$, so only
  $-S_0 A$ with $i_0 \ge 0.09 m$ contributes, bounded by
  $2(J + 1)(D + 1) C H W x^{0.09 m}$) yields
  $|(P - S_0 A)(x, y)| < W \cdot 2^{-M/10000} \ll \frac{2}{3} Z |A(x, y)|$.
  Hence $I := 3^{d D}(P(x, y) + Z A(x, y))$ is a nonzero integer
  divisible by $2^M$, yet
  $\log_2 |I| \le \alpha d D + \log_2 Z + O(d / L^2) < M$
  (since $D_* \alpha_+ + 1/10 < 0.9972 < 1$), contradiction.

## Proof of clause (c) (hybrid bisection `(MG_k(C_k^hyb))`)

For $k \ge 2$, peel the marked gaps two at a time at the endpoints
$t_2, t_4, \dots, t_{2r}$ ($r = \lfloor k/2 \rfloor$): each two-gap
sub-window $[t_{2j-2}, t_{2j})$ contains one interior marked gap
$G_{2j-1}$ and ends in the terminal marked gap $G_{2j}$, so clause (b)'s
`(MG_1^term)` applies at entrance $10$ whenever
$L_j \ge \max(10 B_{2j-2},\, L_{\min})$ with
$L_{\min} := \lceil N / (10 C_k^{\mathrm{hyb}}) \rceil \ge 2^{2^{80}}$,
while the tail $[t_{2r}, N)$ uses
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a)]]
at entrance $5$ when $k = 2r$ (and clause (b)'s `(MG_1)` at entrance
$10$ when $k = 2r + 1$). Solving the exact recurrence
$U_j = (1 + 10\delta) U_{j-1} + 1$ exactly as in the proof of
[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_proof|L13599]]
gives total ratio $((1 + 10\delta)^r(1 + 5\delta) - 1)/\delta$ for
$k = 2r$ and $((1 + 10\delta)^{r+1} - 1)/\delta$ for $k = 2r + 1$.
Substituting $\delta < \delta_+ = 179/306$ certifies $C_2^{\mathrm{hyb}} = 45$,
$C_3^{\mathrm{hyb}} = 79$, and forces at least one block to satisfy the
threshold and entrance of clause (b) (or `L13564(a)`), yielding the
stated gap floor. $\square$
