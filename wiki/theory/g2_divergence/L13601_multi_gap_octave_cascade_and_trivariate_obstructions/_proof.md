---
name: theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_proof
desc: |
  Proof of L13601: explicit window-to-squared-log cascade, multi-gap
  bad-octave dichotomy, trivariate double-resonance characterization,
  Sylvester resultant uniqueness via L591(A.1), Kronecker-defect kernel,
  and periodic rational barrier.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_proof

[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|..]]

***

Throughout, $\alpha := \log_2 3$, $\delta := \alpha - 1$,
$\alpha_+ := 485/306 > \alpha$, and $\delta_+ := 179/306 > \delta$.

## Proof of clause (a) (window-to-squared-log cascade)

Set $s_j := \lambda^j U$ and $W_j := [s_j, \lambda s_j)$ for
$0 \le j < J$. These $J$ windows are pairwise disjoint inside $[0, t)$
and have lengths $N_j = (\lambda - 1) s_j \ge (\lambda - 1) U \ge N_0$.
By [[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599(a)]],
$b(T^{s_j}(n)) \le b(n) + \delta s_j + 1$. Since
$s_j \ge U \ge 2 C(2 + b(n))$ and $\lambda - 1 > 1 + C\delta_+ > \frac{1}{2} + C\delta$,
$$C\bigl(1 + b(T^{s_j}(n))\bigr) \le C(2 + b(n)) + C\delta s_j \le \left(\frac{1}{2} + C\delta\right) s_j < (\lambda - 1) s_j = N_j.$$

Hence the assumed window gap floor applies to every $W_j$, giving
$\rho(W_j) > c \log_2 N_j = c \log_2((\lambda - 1) U) + c j \log_2 \lambda$.
Every block of even terms in $W_j$ other than possibly its first block
(which may continue a gap from before $s_j$) begins strictly inside
$W_j$; therefore the non-initial blocks across the disjoint windows
$W_0, \dots, W_{J-1}$ belong to pairwise distinct gaps of $[0, t)$.
Summing $\rho(W_j) - 1$ over $0 \le j < J$ yields
$$\rho_t(n) > \frac{c \log_2 \lambda}{2} J(J - 1) + J\bigl(c \log_2((\lambda - 1) U) - 1\bigr).$$

For a positive cycle with $n_{\mathrm{cyc}}$ elements, $K \ge 2$ odd
elements, $m$ circuits, and least element $x_{\min}$, multiplying
$T(x)/x$ around the cycle gives
$2^{n_{\mathrm{cyc}}}/3^K = \prod_{x\text{ odd}}(1 + \frac{1}{3x}) \le (1 + \frac{1}{3 x_{\min}})^K$,
whence $n_{\mathrm{cyc}} \ln 2 - K \ln 3 < K / (3 x_{\min})$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
$n_{\mathrm{cyc}} \ln 2 - K \ln 3 > (\ln 2)/(360 K^{13.3})$, so
$x_{\min} < \frac{120}{\ln 2} K^{14.3} < 2^8 K^{14.3}$ and
$b(x_{\min}) \le 14.3 \log_2 K + 9$, giving
$U = O_{C, N_0}(\log_2 K)$. Taking $n = x_{\min}$ and
$t = n_{\mathrm{cyc}} > K$ (so $\rho_t(n) = m$) and expanding
$J \log_2 \lambda = \log_2(t / U) - O(1)$ retains
$+J c \log_2((\lambda - 1) U)$, cancelling the cross term
$-2(\log_2 K)(\log_2 U)$ and leaving
$m \ge \frac{c}{2 \log_2 \lambda}(\log_2 K)^2 - O_{C, c, N_0}(\log_2 K)$.

## Proof of clause (b) (multi-gap bad-octave dichotomy)

Fix $0 \le k \le 900$ (so $\lambda_k \le 2^{1800}$).

1. **At most two octaves per gap.** Any gap $[p, p + G)$ satisfies
   $2^G \le T^p(n) < 2^{\delta p + b(n)}$, so $p + G < \alpha p + b(n)$.
   If a gap met both $W_j$ and $W_{j+2}$, then
   $p < \lambda_k^{j+1} U_k$ and
   $\lambda_k^{j+2} U_k < p + G < \alpha \lambda_k^{j+1} U_k + b(n)$,
   forcing $(\lambda_k - \alpha) \lambda_k U_k < b(n)$, impossible since
   $\lambda_k \ge 5 > \alpha + 3$ and $U_k > b(n)$.

2. **Bad-octave $(k + 1)$-gap structure.** As in clause (a), every
   window $W_j$ has $N_j \ge 10 C_k \cdot 2^{1000}$ and
   $N_j > C_k(1 + b(T^{s_j}(n)))$. Apply
   [[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599(b)]]
   to $W_j$ with its $k$ longest gaps marked (or all gaps if fewer than
   $k$ exist). Because $W_j$ is bad, the first alternative fails, so
   $2^{-20 \rho(W_j)} \ge (N_j / (10 C_k))^{-1/5}$ and the even terms
   $E'_j$ outside those $k$ gaps satisfy
   $$E'_j > 2.25 \cdot 10^{-8} \cdot 10^{1/5} C_k^{-4/5} N_j^{4/5} > 3.5 \cdot 10^{-8} C_k^{-4/5} N_j^{4/5}.$$

   In particular $E'_j > 0$, so $W_j$ has at least $k + 1$ gaps, and
   the remaining at most $\rho(W_j) \le (\log_2 N_j)/100$ gaps hold all
   $E'_j$ even terms; hence the $(k + 1)$-st longest block (and thus
   each of the $k + 1$ longest blocks) has length strictly exceeding
   $E'_j / ((\log_2 N_j)/100) = 3.5 \cdot 10^{-6} C_k^{-4/5} N_j^{4/5} / \log_2 N_j$.

3. **Global dichotomy.** If at most $J/2$ windows are bad, then
   $M := \lceil J/2 \rceil \ge J/2$ windows are good. Since
   $N_j / (10 C_k) \ge \lambda_k^j \cdot 2^{1000}$, the $i$-th good
   window ($0 \le i < M$) contributes at least
   $\rho(W_{j_i}) - 1 > (1000 + i \log_2 \lambda_k)/100 - 1 = 9 + \frac{\log_2 \lambda_k}{100} i$
   distinct gaps. Summing over $0 \le i < M$ yields
   $$\rho_t(n) > 9 M + \frac{\log_2 \lambda_k}{200} M(M - 1) \ge \frac{\log_2 \lambda_k}{800} J^2 + \left(\frac{9}{2} - \frac{\log_2 \lambda_k}{400}\right) J \ge \frac{\log_2 \lambda_k}{800} J^2,$$
   because $\lambda_k \le 2^{1800}$ implies
   $\log_2 \lambda_k / 400 \le 9/2$. Taking $n = x_{\min}$ and
   $t = n_{\mathrm{cyc}} > K$ gives the cycle dichotomy immediately.

## Proof of clause (c) (trivariate `(MG_2)` obstructions and resultant uniqueness)

1. **Double-resonance characterization.** For any three difference
   vectors $(\Delta i_r, \Delta j_{1,r}, \Delta j_{2,r})$ from a fixed
   kept point,
   $|\delta \Delta i_r - \frac{G_1}{d}\Delta j_{1,r} - \frac{G_1 + G_2}{d}\Delta j_{2,r}| \le 1/\Lambda$.
   Expanding the $3 \times 3$ determinant along
   $\delta \operatorname{col}_1 - \frac{G_1}{d}\operatorname{col}_2 - \frac{G_1 + G_2}{d}\operatorname{col}_3$
   gives $\delta |\det| \le \frac{3}{\Lambda}(2 J^2) < \delta$ for
   $\Lambda \ge 100 J^3$, so $\det = 0$ and the kept support has affine
   dimension $\le 2$. If the affine dimension equals $2$, two primitive
   kept differences have nonzero $2 \times 2$ $(j_1, j_2)$-minor
   $1 \le q_0 \le 2 J^2$; Cramer's rule in $(j_1, j_2)$ expresses
   $(q_0, 0)$ and $(0, q_0)$ as integer combinations with coefficients
   of magnitude $\le 2 J$, forcing
   $\|q_0 G_1 / (\delta d)\| \le 4 J / \Lambda$ and
   $\|q_0(G_1 + G_2) / (\delta d)\| \le 4 J / \Lambda$.

   When affine dimension is $\le 1$ with primitive direction
   $(k, t_1, t_2)$, differences in the simplex $0 \le j_1 + j_2 \le J$
   satisfy $\max(|t_1|, |t_2|, |t_1 + t_2|) \le J$. If $k = 0$, the
   kept-band condition reads $|t_1 G_1 + t_2(G_1 + G_2)| \le d/\Lambda$;
   hence ruling out that inequality for nonzero $(t_1, t_2)$ in the
   simplex forces $k \ne 0$. When $k \ne 0$, the kept sum reduces to a
   univariate polynomial in
   $\theta = 2^{d k + t_1 G_1 + t_2(G_1 + G_2)} / 3^{d k}$ with
   $3^{d |k|} \ge 3^d > H$, so
   [[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600(a)]]
   applies directly.

2. **Resultant uniqueness.** Suppose $g_1, g_2 \in \mathbb{Z}[u, v]$
   are non-associate irreducible polynomials of total degree
   $\le J \le 4$ and height $\le H_g$ both satisfying
   $|g_m(\theta_1, \theta_2)| \le 2^{-d/(1000 J^2 \Lambda)}$. Neither
   can be univariate in $u$ or $v$ alone, since $b_1, b_2 \ge d$ gives
   $3^{b_r} > H_g$ and the root-by-root
   [[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]]
   bound of `L13600(a)` immediately contradicts
   $|g_m| \le 2^{-d/(1000 J^2 \Lambda)}$. Therefore the $v$-resultant
   $r(u) := \operatorname{Res}_v(g_1, g_2) \in \mathbb{Z}[u]$ is
   nonzero, of degree $\le J^2 \le 16$ and coefficient height
   $H_r \le (2J)!(J + 1)^{2J} H_g^{2J} < 2^{34} H_g^8$. Because
   $3^{b_1} \ge 3^d > H_r$, $\theta_1$ is not a root of $r$. Applying
   the root-by-root `L591(A.1)` bound to $r(\theta_1)$ with $d_L \le 16$,
   $A_1 := 12 > 16\ln 2$, $A_2 := 18 > 16\ln 3$, and
   $A_3 := \lceil 1.5 + \ln H_r \rceil \le 2(1 + \log_2 H_r)$ gives
   $|r(\theta_1)| \ge 2^{-2^{64}(1 + \log_2 H_r) L}$. Conversely, the
   Sylvester identity
   $r(\theta_1) = U_1(\theta_1, \theta_2) g_1(\theta_1, \theta_2) + U_2(\theta_1, \theta_2) g_2(\theta_1, \theta_2)$
   with $2 J^2 \sigma \le d/(2000 J^2 \Lambda)$ gives
   $$|r(\theta_1)| \le 2^{36} H_g^8 \cdot 2^{2 J^2 \sigma} \cdot 2^{-d/(1000 J^2 \Lambda)} \le 2^{36} H_g^8 \cdot 2^{-d/(2000 J^2 \Lambda)}.$$

   Since $d / L^2 \ge 35$, we have $1 + \log_2 H_r \le 9 d/L^2$ and
   $\log_2(2^{36} H_g^8) < 10 d/L^2$; with $L \ge 2^{80} J^2 \Lambda$,
   $$2^{64}(1 + \log_2 H_r) L + \log_2(2^{36} H_g^8) < \frac{9 \cdot 2^{64} + 10}{2^{80} J^2 \Lambda} d < \frac{d}{4000 J^2 \Lambda} < \frac{d}{2000 J^2 \Lambda},$$
   contradicting the lower bound on $|r(\theta_1)|$.

3. **Kronecker-defect counterexample.** At
   $(m, D, J, l_1, l_2, d, G_1, G_2) = (16, 9, 2, 3, 14, 100, 10, 10)$
   ($M = 1600$) with $S_0 = -X^3$, $S_1 = X^3 + X^{14}$, $S_2 = X^{14}$,
   the weight of $X^{14} Y_1^1 Y_2^0$ is $1410 < 1600$. Since
   $\deg P_{1,0} \le D = 9 < 14$, $\deg(S_0 A_{1,0}) \le 3 + 9 = 12 < 14$,
   and $A_{0,0}$ has no $X^{11}$ term ($D = 9 < 11$), the coefficient
   equation at $X^{14} Y_1^1 Y_2^0$ reads literally $-A_{0,0,0} = 0$,
   forcing $A_{0,0,0} = 0$ on the entire $15$-dimensional Padé kernel.

4. **Periodic rational barrier.** For $K \ge 2$,
   $G := \lceil \delta K \rceil$, $p := K + G$, and
   $\Delta := 2^p - 3^K > 0$, the positive odd-denominator rational
   $Z_{\mathrm{rat}} := 2^K(2^G - 1)/\Delta$ repeated $k$ times
   satisfies the telescoping identity
   $$Z_{\mathrm{rat}} + \sum_{g=1}^k 3^{-g K}\bigl(2^{g p} - 2^{g p - G}\bigr) = Z_{\mathrm{rat}} \left(\frac{2^p}{3^K}\right)^k \in 2^{k p + K}\mathbb{Z}_{(2)},$$
   producing $k$ gaps, $E' = 0$, window length $N = k p$, and rational
   bit height $\max(b(\text{num}), b(\text{den})) = p + O(1) \sim N/k$.
   Thus any rational-blind proof of `(MG_k(C_k))` requires $C_k > k$.
   $\square$
