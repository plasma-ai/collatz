---
name: theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_proof
desc: |
  Proof of L13604: full sign-case analysis for L591(A.4) carry-ratio
  floors, L328 monotone zero-sum multiplicative independence up to
  K <= 2^(d/20), Dirichlet same-stride telescoping, and exact periodic
  rational barrier.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_proof

[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_index|..]]

***

Keep $q = 2/3$, $\alpha = \log_2 3$, $\delta = \alpha - 1$, the
certified bracket $\alpha < \alpha_+ = 485/306$, and the candidate
parameters $0 < w \le 1/10$, $d, d', M \ge 100$, $M \le 5 d' \le w d$
(so $d \ge 5000$, $\beta = w d \le d/10$, $P = d M \ge 500{,}000$).

## Setup for Clauses (a) and (b)

Let $(Z, S)$ be any cone-clause candidate without height satisfying
$z = \log_2 Z \le P/2$. Remove terms of weight $\ge P$, index the
remaining columns $1, \dots, r$ ($r \le M + 1 \le d + 1$), and let
$H_0, \dots, H_{r-1} \in \mathbb{Z}_{\ge 1}$ be the positive integer
carries of
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602(a)]].
By `L13602(a)`, for every $0 \le a' < b' < r$,

$$\frac{3^{A_{b'} - A_{a'}} H_{a'}}{2^{W_{b'+1} - W_{a'+1}} H_{b'}} = \prod_{i=a'+1}^{b'} (1 - \varepsilon_i) =: 1 - \varepsilon_{a', b'}, \qquad 0 < \varepsilon_{a', b'} < r \cdot 2^{-9d/10}. \tag{1}$$

Every partial sum satisfies $\Sigma_i < (M + 1) 2^{\beta + 1} Z$, and
since $A_i \le P$, $z \le P/2$, and $\beta + 2 + \log_2(M + 1) < 0.0011 P$,
every carry satisfies

$$\log_2 H_i \le \alpha P + \frac{P}{2} + \beta + 2 + \log_2(M + 1) < 2.2 P < 3 P,$$

whence $v_2(H_i) < 3 P$ and $v_3(H_i) < 2 P$.

## Proof of (a) (Quantitative Carry-Ratio Floor)

Fix $0 \le a' < b' < r$ and write $H_{a'} / H_{b'} = 2^x 3^y (u/v)$
with $x, y \in \mathbb{Z}$, $u, v \ge 1$, $\gcd(u, v) = 1$, and
$\gcd(u v, 6) = 1$. From the valuation bounds above, $|x| < 3 P$ and
$|y| < 2 P$. Put $R := A_{b'} - A_{a'} + y$ and
$S := W_{b'+1} - W_{a'+1} - x$; then $|R| < 3 P < 4 P$ and
$|S| < 4 P$, and (1) becomes

$$\frac{3^R u}{2^S v} = 1 - \varepsilon_{a', b'} \in (1/2, 1), \tag{2}$$

since $r \cdot 2^{-9d/10} \le (d + 1) 2^{-9d/10} < 1/2$ for $d \ge 5000$.

**Step 1 ($u \ne v$).** If $u = v$, then $\gcd(u, v) = 1$ forces
$u = v = 1$, so $0 < 1 - 3^R / 2^S = \varepsilon_{a', b'} < (d + 1) 2^{-9d/10}$.
Clearly $R \ne 0$ (otherwise $2^{-S} \notin (1/2, 1)$), and $R$ and $S$
have the same sign (otherwise $3^R / 2^S$ is either $\ge 3/2$ or
$\le 1/3$). Applying two-sided
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] to
$(|S|, |R|)$ with $1 \le |R| < 4 P \le 4 d^2$ gives
$\lambda := \bigl||S| - \alpha |R|\bigr| > 1/(360 |R|^{13.3})$, so
$1 - 2^{-\lambda} \ge \min(1/2, \lambda/2) \ge 1/(720 (4 d^2)^{13.3})$.
At $d = 5000$, $720 (4 d^2)^{13.3} (d + 1) < 2^{376} \ll 2^{4500}$,
and $\frac{d}{dd}(\frac{9 \ln 2}{10} d - 27.6 \ln d) > 0.61 > 0$ for all
$d \ge 5000$, so $720 (4 d^2)^{13.3} (d + 1) < 2^{9d/10}$ for every
$d \ge 5000$, a contradiction. Hence $u \ne v$, and since $\gcd(u v, 6) = 1$,
$\max(u, v) \ge 5$.

**Step 2 (all seven non-same-sign cases of $(R, S)$).** Whenever
$R = 0$, $S = 0$, or $R S < 0$, clearing denominators in (2) produces
distinct positive integers whose difference is at least $1$:

- $R = S = 0$: $(v - u)/v = \varepsilon_{a', b'} \implies v \ge 1/\varepsilon_{a', b'}$.

- $R = 0, S > 0$: $u / (2^S v) = 1 - \varepsilon_{a', b'} > 1/2 \implies 2^S v < 2 u$
  and $1/(2^S v) \le \varepsilon_{a', b'} \implies u > 1/(2 \varepsilon_{a', b'})$.

- $R = 0, S < 0$: $2^{|S|} u / v = 1 - \varepsilon_{a', b'} \implies v \ge 1/\varepsilon_{a', b'}$.

- $S = 0, R > 0$: $3^R u / v = 1 - \varepsilon_{a', b'} \implies v \ge 1/\varepsilon_{a', b'}$.

- $S = 0, R < 0$: $u / (3^{|R|} v) = 1 - \varepsilon_{a', b'} > 1/2 \implies u > 1/(2 \varepsilon_{a', b'})$.

- $R > 0, S < 0$: $3^R 2^{|S|} u / v = 1 - \varepsilon_{a', b'} \implies v \ge 1/\varepsilon_{a', b'}$.

- $R < 0, S > 0$: $u / (3^{|R|} 2^S v) = 1 - \varepsilon_{a', b'} > 1/2 \implies u > 1/(2 \varepsilon_{a', b'})$.

In all seven cases,
$\max(u, v) > \frac{1}{2(d + 1)} 2^{9d/10}$, so
$\log_2 \max(u, v) > 0.88 d \gg \frac{d}{2^{43} \log_2(12 P)}$ for all
$d \ge 5000$.

**Step 3 (same-sign cases $R, S > 0$ and $R, S < 0$ via `L591(A.4)`).**
Put $r_0 := |R| \ge 1$, $s_0 := |S| \ge 1$, and set $(u', v') := (u, v)$
if $R, S > 0$, or $(u', v') := (v, u)$ if $R, S < 0$ (inverting (2)).
Define $\Lambda := r_0 \ln 3 - s_0 \ln 2 - \ln(v'/u')$. Since
$\varepsilon_{a', b'} \in (0, 1/2)$, both $-\ln(1 - \varepsilon_{a', b'})$
and $\ln(1/(1 - \varepsilon_{a', b'}))$ lie in $(0, 2 \varepsilon_{a', b'})$,
so

$$0 < |\Lambda| < 2 \varepsilon_{a', b'} < 2(d + 1) 2^{-9d/10}.$$

For all $d \ge 5000$,
$-\ln |\Lambda| > \frac{9 \ln 2}{10} d - \ln(2(d + 1)) > 0.62 d$. Since
$u', v' \ge 1$ are coprime odd integers with $u' \ne v'$ and
$\max(u', v') \ge 5$ (so $\ln \max(u, v) \ge \ln 5 > 1.6 > 0.16$),
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.4)]]
applies literally with $\max(r_0, s_0) < 4 P$ and
$C_A = 24 \cdot \frac{7}{5} \cdot 30^6 \cdot 3^{9/2}$:

$$0.62 d < -\ln |\Lambda| < C_A (\ln 3)(\ln 2) \bigl(\ln \max(u, v)\bigr) \ln(4 e P).$$

Using $4 e < 12$ and writing $\ln \max(u, v) = (\ln 2) \log_2 \max(u, v)$
and $\ln(12 P) = (\ln 2) \log_2(12 P)$ gives

$$\log_2 \max(u, v) > \frac{0.62 \, d}{C_A (\ln 3)(\ln 2)^3 \log_2(12 P)} > \frac{d}{2^{43} \log_2(12 P)},$$

since $C_A (\ln 3)(\ln 2)^3 / 0.62 < 2.028 \times 10^{12} < 2^{41} < 2^{43}$.

## Proof of (b) (Monotone Zero-Sum Multiplicative Independence)

Suppose for contradiction that $\prod_{m=1}^K (H_{a_m} / H_{b_m}) = 2^X 3^Y$
for some $1 \le K \le 2^{d/20}$, pairs $0 \le a_m < b_m < r$, and
integers $X, Y \in \mathbb{Z}$. Multiplying (1) over $m = 1, \dots, K$
gives

$$\frac{3^{R_{\mathrm{tot}}}}{2^{S_{\mathrm{tot}}}} = \prod_{m=1}^K (1 - \varepsilon_{a_m, b_m}) \in (0, 1),$$

where $R_{\mathrm{tot}} := Y + \sum_{m=1}^K (A_{b_m} - A_{a_m})$ and
$S_{\mathrm{tot}} := -X + \sum_{m=1}^K (W_{b_m + 1} - W_{a_m + 1})$.
Because every factor $1 - \varepsilon_{a_m, b_m}$ lies strictly in
$(0, 1)$, the product is strictly less than $1$. By Bernoulli's
inequality,

$$0 < 1 - \frac{3^{R_{\mathrm{tot}}}}{2^{S_{\mathrm{tot}}}} \le \sum_{m=1}^K \varepsilon_{a_m, b_m} < K r \cdot 2^{-9d/10} \le (d + 1) 2^{-17d/20}.$$

Since $|X| < 3 K P$ and $|Y| < 2 K P$, we have
$|R_{\mathrm{tot}}| < 4 K P \le 4 d^2 2^{d/20}$. Because
$1 - (d + 1) 2^{-17d/20} > 1/2$ for $d \ge 5000$, we must have
$R_{\mathrm{tot}} \ne 0$ and $R_{\mathrm{tot}}, S_{\mathrm{tot}}$ of the
same sign. Applying two-sided `L328` to
$(|S_{\mathrm{tot}}|, |R_{\mathrm{tot}}|)$ gives
$\lambda := \bigl||S_{\mathrm{tot}}| - \alpha |R_{\mathrm{tot}}|\bigr| > 1 / (360 |R_{\mathrm{tot}}|^{13.3})$,
whence

$$1 - \frac{3^{R_{\mathrm{tot}}}}{2^{S_{\mathrm{tot}}}} = 1 - 2^{-\lambda} > \min\left(\frac{1}{2},\; \frac{1}{720 |R_{\mathrm{tot}}|^{13.3}}\right) \ge \frac{1}{720 (4 d^2)^{13.3} 2^{13.3 d / 20}}.$$

Comparing exponents, put
$g(d) := \frac{3.7}{20} d - 13.3 \log_2(4 d^2) - \log_2(720(d + 1))$.
At $d = 5000$, $g(5000) > 549 > 0$, and for all $d \ge 5000$,

$$g'(d) = 0.185 - \frac{26.6}{d \ln 2} - \frac{1}{(d + 1) \ln 2} > 0.177 > 0.$$

Thus $g(d) > 0$ for every $d \ge 5000$, giving
$720 (4 d^2)^{13.3} 2^{13.3 d / 20} (d + 1) < 2^{17d/20}$, a
contradiction.

## Proof of (c) (Same-Stride Telescoped Identity and Rational Barrier)

**Part (1).** Applying simultaneous Dirichlet approximation
([[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
Lemma 2.1 with $m_0 = 100$ and $Q = 2^{20}$) to the $2\rho$ numbers
$100 o_g / N$ and $100 e_g / N$ ($1 \le g \le \rho$, where
$Q^{2\rho} \le 2^{40 (\log_2 N)/200} = N^{1/5}$) produces an integer
$1 \le k \le N^{1/5}$, $m = 100 k$, $d = \lfloor N / m \rfloor$, and
integers $0 \le l_g, u_g \le m$ ($u_0 = 0$) such that
$|m o_g / N - l_g| \le 1/Q$ and $|m e_g / N - u_g| \le 1/Q$. Put
$r_g := o_g - d l_g$ and $s_g := e_g - d u_g$ ($s_0 = 0$). Since
$N - m d < m$, we have $|r_g|, |s_g| \le (d + 1)/Q + m \le R$. For
$N \ge 2^{1000}$, $m \le 100 N^{1/5}$ and $d \ge N^{4/5}/200$, so
$R \le 2^{-19} d$. Since $o_g + e_g \le N$,
$l_g + u_g \le m(o_g + e_g)/N + 2/Q \le m + 2^{-19}$, hence
$l_g + u_g \le m$ by integrality.

Across the first $N$ steps of the accelerated Collatz map $T$, each odd
step satisfies $T(x) + 1 = \frac{3}{2}(x + 1)$ and each gap $g$ of
length $G_g$ from $x$ to $v = x / 2^{G_g}$ contributes a telescoped
additive shift $2^{G_g}(v + 1) - (x + 1) = 2^{G_g} - 1$. Expanding from
$n + 1$ over all $\rho$ gaps gives the exact rational identity

$$n + 1 + \sum_{g=1}^\rho (2^{e_g} - 2^{e_{g-1}}) q^{o_g} = \frac{2^N}{3^{N - e_\rho}}\bigl(T^N(n) + 1\bigr).$$

Multiplying by $B = 12^R = 2^{2R} 3^R$ clears all negative residual
powers and yields

$$Z + \sum_{g=1}^\rho \left(c_g^+ U^{l_g + u_g} V^{l_g} - c_g^- U^{l_g + u_{g-1}} V^{l_g}\right) = \frac{B \cdot 2^N}{3^{N - e_\rho}}\bigl(T^N(n) + 1\bigr) \in 2^{d m} \mathbb{Z}_{(2)},$$

where $(U, V) = (2^d, 3^{-d})$, $Z = B(n + 1)$,
$c_g^+ := 2^{2R + r_g + s_g} 3^{R - r_g}$, and
$c_g^- := 2^{2R + r_g + s_{g-1}} 3^{R - r_g}$. Because $|r_g|, |s_g| \le R$,
both $c_g^+$ and $c_g^-$ are positive integers bounded above by
$2^{4R} 3^{2R} = 144^R < 2^{7.5 R} \le 2^{15 \cdot 2^{-20} d} = 2^{w d}$
(using $\log_2 144 < 7.17 < 7.5$).

For the cone bound, across each gap $i$ of length $G_i$ from $x$ to
$v = x / 2^{G_i} \ge 1$ we have
$2^{G_i}(v + 1) = x + 2^{G_i} \le 2(x + 1)$, while each odd step
multiplies $x + 1$ by $3/2$. Inducting over the first $g$ gaps gives
$2^{e_g} \cdot 2 \le 2^g (3/2)^{o_g} (n + 1)$, so
$e_g \le \delta o_g + b(n) + g$. Substituting $e_g = d u_g + s_g$ and
$o_g = d l_g + r_g$ gives
$d u_g \le \delta d l_g + (1 + \delta) R + b(n) + \rho$. Dividing by
$d m$ and using $b(n) \le N/C$, $d m > N - m$, $R/d \le 2^{-19}$, and
$N \ge 2^{1000}$ yields

$$\frac{u_g - \delta l_g}{m} \le \frac{\alpha_+ 2^{-19}}{100} + \frac{N}{C(N - m)} + \frac{\rho}{d m} < \frac{1}{C} + 10^{-6} \le h,$$

so $u_g \le \delta l_g + h m$.

**Part (2).** Fix $r \ge 2$ and $K \ge 2$ with $G = \lceil \delta K \rceil$,
$p = K + G$, $\Delta = 2^p - 3^K > 0$, and
$Z_{\mathrm{rat}} = 2^K (2^G - 1) / \Delta \in \mathbb{Z}_{(2)}$.
Putting $\gamma := 2^p / 3^K$, the geometric sum telescopes directly:

$$\sum_{g=1}^r 3^{-g K} (2^{g p} - 2^{g p - G}) = (1 - 2^{-G}) \sum_{g=1}^r \gamma^g = \frac{(1 - 2^{-G}) \gamma}{\gamma - 1}(\gamma^r - 1) = Z_{\mathrm{rat}}(\gamma^r - 1),$$

since
$\frac{(1 - 2^{-G}) \gamma}{\gamma - 1} = \frac{2^p - 2^K}{2^p - 3^K} = Z_{\mathrm{rat}}$.
Adding $Z_{\mathrm{rat}}$ gives
$Z_{\mathrm{rat}} + \sum_{g=1}^r 3^{-g K}(2^{g p} - 2^{g p - G}) = Z_{\mathrm{rat}} \gamma^r = 2^{r p + K}(2^G - 1) / (3^{r K} \Delta) \in 2^{r p + K} \mathbb{Z}_{(2)}$.
Both numerator and denominator of $Z_{\mathrm{rat}}$ have bit-length
$p + O(1)$, so its rational height relative to the modulus $r p$ is
$\max(b(\mathrm{num}), b(\mathrm{den})) / (r p) = 1/r + O(1/(r p)) \to 0$
as $r \to \infty$. $\square$
