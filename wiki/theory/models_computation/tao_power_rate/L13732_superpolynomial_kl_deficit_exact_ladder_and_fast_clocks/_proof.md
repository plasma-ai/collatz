---
name: theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_proof
desc: |
  Complete proof of L13732: superpolynomial KL deficit upper bound,
  stationary signed overlap identity and ballot-bridge collective lower
  bound k^(-7/2) e^(-I(sigma) k)/ln k, exact forced-row elimination for
  KL levels 19/21/22, unbanded Gibbs fast-clock pressure gates,
  finite-level obstruction f <= gamma_L, and typical-target / quinary controls.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_proof

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|..]]

***

## Proof of (a): superpolynomial KL deficit and collective stationary lower bound

### Part (a1): superpolynomial upper bound

Combining [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]],
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159]],
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]],
[[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_index|L5441]],
and the Vandehey-free entropy-route sections `s02`, `s04`, `s05`, `s07`,
`s08`, `s14`, multi-stage adaptive entropy transport at ratio $K_*$
produces $L^1$ lifting error decaying faster than any polynomial in $k$,
yielding $1 - \gamma_k \ll_b k^{-1}\exp(-b(\ln k)^2)$ for every fixed
$b < \frac{1}{4\ln K_*} = 0.158979116626...$.

### Part (a2): exact stationary overlap and ballot-bridge lower bound

Writing the first gap as $u + 2 j$ ($u \in \{1, 2\}$, parity weights
$2/3, 1/3$, conditional weight $\frac{3}{4} 4^{-j}$) gives
$\|f_{k+1}\|_1 = \|A f_k\|_1$. Averaging $4 A f = 3 f + A f \circ U$
yields the exact drop identity

$$
\|f_k\|_1 - \|f_{k+1}\|_1
= \frac{2}{3}\operatorname{av}\!\left[\min(3|f_k|, |A f_k \circ U|)\,\mathbf{1}_{f_k(A f_k \circ U) < 0}\right],
$$

and pairing $(2 j, 2 j + 1)$ gives
$\|f_{k+1}\|_1 \le (1 - 2 T_k/5)\|f_k\|_1$.

For the collective lower bound, tilt gaps to mean $\sigma = \log_2 3$
($\lambda = \ln(\sigma/(\sigma - 1)) > \ln 2$). Cyclic rotation after the
minimum of $L_i - i\lceil \sigma k \rceil / k$ produces $\gg k^{-3/2}$
ballot bridges ($L_k = \lceil \sigma k \rceil, X_i \ge 0$). Splitting paths
in thirds with optional stopping on $[0, \sqrt{n}]$ gives the killed-walk
kernel $G_n(x, y) \le K(1 + x)(1 + y)(1 + n)^{-3/2}$ ($K = 2^{17}$),
whence $\mathbb{E}[Y_k \mathbf{1}_{\mathrm{ballot}}] \le 264 K^2 (1 + k)^{-3/2}$
and mass $\gg k^{-3/2}$ satisfies $Y_k \le 10^5 K^2$. Excluding parents
hit by competing prefixes crossing $X_i < -512$ or visiting
$512 + X_i \in [0, m]$ at least $2^{24}(m + 1)^3$ times removes
$< k^{-3/2}/720$ of tilted mass, bounding every compatible word on
surviving parents by $Y_k \le 34\cdot 2^{536}$ and parent density by
$M k$. Tilting the suffix by $Q(g) = 3\cdot 4^{-g}$ and stopping when
$Z_j = 3^j 2^{-L_j} \ge 4 M k$ ($J = O(\ln k)$) achieves success
probability $\ge 1/(12 M k)$ on maximal disjoint cylinders of density
$\ge 2\times$ parent density, giving $\omega(k) \gg k^{-5/2} e^{-I(\sigma) k}$.
Monotonicity across $J = O(\ln k)$ levels yields
$\|\Delta V_k\|_1 \gg k^{-5/2} e^{-I(\sigma) k}/\ln k$, and finite
mixing-time comparison
$1 - \gamma_k \ge \frac{9}{8192 k\ln 4}\|\Delta V_k\|_1$ gives
$1 - \gamma_k \gg k^{-7/2} e^{-I(\sigma) k}/\ln k$.

---

## Proof of (b): live zero-float exact-integer KL ladder ($k = 15..22$)

Using directed lower/upper rational coefficients together with
subhomogeneity $F_{p\theta}(v^p) \le (F_\theta v)^p$ ($p \ge 1$) converts
exact integer inequalities on $W - D v$ into strict two-sided brackets on
$\gamma_k$. For levels $21$ and $22$, eliminating forced rows
$i \equiv 1 \pmod 3$ via $v_i = 4^{-\theta} v_{4i + 2}$ leaves two
retained types $3 j, 3 j + 2$ on $2\cdot 3^{k - 2}$ entries with an exact
6-case transition table; strict inequalities on retained rows plus
equality on forced rows yield strict inequalities on all $3^{k - 1}$ rows
after two iterates. Physical-slot frame rotation certifies
$0.909437631 < \gamma_{19} < 0.909437632$,
$0.92032 < \gamma_{21} < 0.92033$ (`3,486,784,401` rows), and
$\gamma_{22} > 0.92465$ (`10,460,353,203` rows) in unrounded `__int128`
arithmetic. Moreover, $3^{12} > 2^{19}$ and
$7535^{12}\cdot 2^{19}\cdot 12^{12}\cdot 7^7 < 7967^{12}\cdot 19^{19}$
certify $\delta_{22}/\delta_{21} < 7535/7967 < e^{-I(\sigma)}$.

---

## Proof of (c): uniform fast clocks, clock-2 `< 4/5`, and finite-level obstruction

- *Parts (c1)–(c2):* For the three low clocks ($2, 9/4, 5/2$), exact
  unbanded pressure rows paired with rational convex-secant-ray gates
  certify $P_x(t) \ge h + c t$ on $\mathbb{R}$, yielding uniform boxed
  exponent $\tau h$ via the $O(1/n)$ stopped second-moment martingale
  bound (`0.79701`, `0.84759`, `0.8814`). At clock $2$, the averaged
  entropy ceiling is
  $\theta_{\max}(2) = 2 H_2(1/(2\sigma)) - 1 = 0.7987626528... < 4/5$,
  proving uniform exponent $4/5$ impossible. For the three high clocks
  ($3, 7/2, 4$), certifying $P_x(t) \ge (f/\tau + 10^{-6}) + c_\tau t$ on
  $[0, 158497 f / 100000]$ (adding the fair line $20751/100000 + t/2$ for
  the entropy-route `(C)` floors) drives a deterministic 2-coordinate
  payoff-tracking tree ($\|D'\|^2 \le \|D\|^2 - 2\eta_0\|D\|_1 + 8$)
  yielding `0.89468` `(Z)` and `0.90851, 0.93365, 0.95878` `(C)`. The
  direct band $71/26$ floor $2^{-63} R^{7/8}$ follows from the live
  zero-float band $|j| \le 13$ DP.
- *Part (c3):* Evaluating any level-$L$ pressure certificate at
  $t = f\sigma$, normalizing by $2^{-f}$, and eliminating forced
  $x \equiv 1 \pmod 3$ rows $v(x) = 2^{-f} v(2 x)$ recovers $F_f$
  identically; summing $P$ normalized iterates yields a one-step
  subsolution and forces $f \le \gamma_L$. For typical high clocks at
  $\tau \in \{3, 7/2\}$, the ternary simplex inequality
  $D(q \| U) \ge \frac{4\ln 2}{3}\cdot\frac{3\sum q_i^2 - 1}{2} > \frac{9}{10}|\hat q(1)|^2$
  closes the induction $J_h = O(h^{-3/2})$, whence Pinsker gives $L^1$
  lifting error $O((\ln\ln R)^{-1/4})$ and biased-gap Chernoff yields
  $R^f$ off exceptional density $O_f((\ln\ln R)^{-1/4})$. For $5x + 1$,
  $H(Y_k) - H(Y_{k-1}) \le 2\ln 2$ gives mean divergence $\ge \ln(5/4)$
  while convex secants on $[0, 1/5]$ and $[1/5, 1]$ bound
  $D(q \| U_5) \le \frac{5\ln 5}{8}\|\Delta\rho_k^{(5)}\|_1$, proving
  $\|\Delta\rho_k^{(5)}\|_1 \ge \frac{8\ln(5/4)}{5\ln 5}$ for all $k \ge 1$.
  $\blacksquare$
