---
name: theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone
desc: |
  Zero-import period-5 exclusion (kappa_5 = (2599 - 3236 log_2(27/16))/594 >
  3491/14850 > 1/5) via coprime-to-6 cyclotomic divisor C_(n,r), formal
  ternary history, and period-6 barrier; 15,963-bit floor 49, X_6 - X_5,
  4-cut quadratic forms, rung invariance, mod-11 half-rung counterexample,
  6-col Pade obstruction; arbitrary-jitter c_B d^(3/2) bound, aperiodic pd
  exclusion, periodic affine law, positive-cone threshold, and golden
  phase-0 bounds.
tags: []
sources: []
id: L13752
statement: |
  Use the shortcut map on integer numerator layers with positive odd
  denominator q: bit 1 acts by X -> (3X + q)/2 and bit 0 acts by X -> X/2,
  with source height H = max(|u|, |q|) at starting stage t = 4 (u = X_4).
  For stage depth e >= 1, the excursion word W_e = 10 (110)^e 1^e 0 has
  length 4e + 3, odd count 3e + 1, unshifted law
  2^(4e+3) X_(t+1) = 3^(3e+1) X_t + I_e q with
  I_e = 7 * 3^(3e+1) - 2^(3e+4) 3^e - 2^(4e+2) > 0 coprime to 6 (I_1 = 119),
  and centered law on Y_t = X_t + 7 q:
      Y_(t+1) = h^(-1) b^(e_t) Y_t + (13/2 - 2 c^(e_t)) q,
  where b = 27/16, c = 3/2, h = 8/3, alpha = log_2(27/16),
  beta = log_2 27 = 4 + alpha, and A = 1 + beta/4. Every clause below is
  wholly zero-import.
  (a) PERIOD-5 TWO-SIDED EXCLUSION, CYCLOTOMIC DIVISOR, FINITE CERTIFICATES,
  AND RUNG/PADE OBSTRUCTIONS:
  (a1) Coprime-to-6 cyclotomic divisor: for any integer perturbation eps_t
  of period dividing r >= 1 with e_t = t + eps_t >= 1, any s >= 1,
  t_i = D + r i, and T = det[Y_(t_i + s j)]_(0 <= i, j < n), over
  R = Z[1/6] with x_i = b^(r i) and w_i = c^(r i) every k >= 0 obeys
      Y_(t_i + k) = P_k(x_i) Y_(t_i) + Q_k(x_i) q + U_k(x_i) w_i q
  for polynomials P_k, Q_k, U_k in R[x] (P_k a monomial). Hence on every
  integral lift of the prefix,
      C_(n, r) = prod_(m = 1)^(floor((n - 1)/3)) (27^(r m) - 16^(r m))^(n - 3 m)
  satisfies gcd(C_(n, r), 6) = 1, C_(n, r) | T, and
  log_2 C_(n, r) = (beta r / 54) n^3 + O_r(n^2).
  (a2) Period-5 exclusion, formal ternary history optimum, and period-6
  barrier: let e_t = t + eps_(t mod 5) >= 1 for all t >= t_0 (so I_(e_t) > 0
  throughout, with D chosen past the finite transient where e_t < 4 so stage
  slopes exceed 3). Combining 2-adic/3-adic unit lower-triangular row
  elimination with C_(n, r) and the uniform inverse-Vandermonde real sign
  bound gives log_2 H >= K(r, s, x) n^2 - O(n) for physical common horizons
  (D = x n + O(1), R_0 = r + s, h_2/n = 1/2, h_3/n = min(x, 1/2)):
      K(r, s, x) = A(x + R_0/3) + 1/6 - beta/24 + beta r/54
          - (alpha/2)(x^2 + R_0 x + R_0^2/3)
          - (beta (2 R_0 - 1)/24) (1 - 2 x)_+^3.
  At (r, s, x) = (5, 1, 1/2),
  K(5, 1, 1/2) = 145/27 - (1501/216) alpha = (1160 - 1501 alpha)/216
  = 0.12460120... > 481/5400 = 0.089074... (from 3/4 < alpha < 19/25), with
  unique concave maximizer x_* = (1 - y_*)/2 = 0.41383345...
  (y_* = (sqrt(alpha^2 + 4 B C) - alpha)/B = 0.17233308..., B = 11 beta,
  C = 7 alpha/2 - A, K(5, 1, x_*) = 0.14971144...). Extending e_t backward
  over Q to t < 4 yields stabilized formal ternary history v_3(Y_t) >= -C_eps
  once e_t <= -1; applying remainder-only m = 2 h_3 elimination with
  row-wise horizons m_i = min(i, (2 r i + 2(D + s(n - 1 - i)))/(1 + 2 r))
  raises the cubic margin to
      K_v(r, s, x) = A(x + R_0/3) + 1/6 - beta/24 + beta r/54
          - (alpha/2)(x^2 + R_0 x + R_0^2/3)
          + (beta (1 - 2 x)_+^3)/(24 (1 + 2 r)(1 + 2 s)),
  maximized at fixed D = O(1), r = 5, s = 1 with
      kappa_5 := K_v(5, 1, 0) = (2599 - 3236 alpha)/594
      = 0.26293609... > 3491/14850 = 0.235084... > 1/5,
  excluding every fixed positive odd-denominator rational follower for every
  period-5 perturbation of e_t (including e_t = t + 1_(5 | t)). Conversely,
  for every r >= 5, s >= 1 with R_0 = r + s >= 7 (in particular every period
  p >= 6 on a single-phase grid), both K and K_v are strictly negative on
  all x >= 0 (K_v(6, 1, 0) = -(586 alpha - 399)/78 = -0.55594969... < 0, and
  24(1 + 2 r)(1 + 2 s) >= 936 > 792 keeps the R_0 >= 7 upper bound strictly
  negative), and inserting column gaps on a regular row grid with r >= 5
  cannot improve the displayed leading exponent because 3 alpha > A.
  (a3) Finite positive certificates and four-cut quadratic linear forms: on
  the 15,963-bit prefix of e_t = t + 1_(5 | t) (n = 12, D = 16, r = 5, s = 1,
  h_2 = h_3 = 7, stages 4..88), T > 0, C_(12, 5) | T, v_2(T) >= 6662
  (observed 6662), v_3(T) >= 3245 (observed 3255), real price <= 11927 bits
  before H^12, and floor(log_2(2^6662 3^3245 C_(12, 5) / 2^11927)/12) = 49
  (formal-history test at D = 7, n = 12 attains floor 92). Directly on
  e_4 = 4, e_5 = e_6 = 6, Z = X_6 - X_5 has positive slope and intercept
  with price G < 351, 2^22 3^4 | Z, and M/G > 2^19. Rotating the stage-7
  local CRT lattice v == rho q (mod 2^L 3^B) and encoding b_0 q across four
  native cuts yields strictly positive original-source four-cut integer
  linear forms with log_2(M/G) >= K n^2 - O(n) (for K = K(5, 1, 1/2) and
  K = kappa_5).
  (a4) Rung invariance, mod-11 half-rung counterexample, and shifted 6-col
  Pade obstruction: after the head and k ladder rungs,
  R_k + 5 q = (3/4)(9/8)^k Y_t, and after the ladder and j odd steps,
  O_j + q = c^j[(3/4)(9/8)^(e_t) Y_t - 4 q]; any row-plus-column-separable
  rung index scales T by {2, 3}-units, preserving all gains. On
  e_t = t + 1_(5 | t) with D = 4, n = 4, r = 5, s = 1, q = 1 (and also
  q = 5^(5(T + 1)) == 1 mod 11 in Z[1/5]), Y_4 == 1 (mod 11) through stage
  22, det[Y_(5i+j)] == 0 (mod 11) while the centered half-rung matrix
  (k = floor(e_t/2)) has det == 1 (mod 11) (9 mod 11 before (3/4)^4 == 5),
  destroying C_(4, 5) divisibility. Pairing Y_(t+j+1) with
  h^(-1) b^(e_(t+j)) Y_(t+j) for three consecutive j gives a 6-column matrix
  of rank <= 5 whose determinant vanishes identically on every lift.
  (b) ARBITRARY-JITTER LOCAL BOUND, APERIODIC PD EXCLUSION, GENERAL PERIODIC
  AFFINE THEOREM, EXACT POSITIVE-CONE THRESHOLD, AND GOLDEN PHASE-0 BOUNDS:
  (b1) Arbitrary bounded-jitter local bound and global aperiodic pd
  exclusion: for fixed B >= 0, 0 <= eps_t <= B on a window of m + m/3 stages
  starting at d (m = 3 floor(a_B sqrt(d)/3)), Siegel elimination of the
  first k = m/3 inverse pairs yields a nonzero integer form Z = sum w_i Y_(d+i)
  with 2^(4 k d) | Z, positive on both rays (X_d, q) = (1, 0), (0, 1),
  proving log_2 max(X_d, q) >= (4/3 - alpha) m d - O_B(m^2 + d) >= c_B d^(3/2)
  on every positive integral lift (concrete first-pair filter
  (128, -360, 243) on stages 6, 7, 8 with roots 16/27, 8/9, Z > 0, 2^27 | Z).
  The same bound holds on wide windows e_t in [d - C sqrt(d), d + C sqrt(d)]
  with m = gamma sqrt(d) + O(1), gamma < 3 alpha / (16 beta C) (gamma <= 0.059
  at C = 1), and for any finite alphabet of (s_t, A_t, B_t, d_t) of form (9)
  with fixed shift clearing, Z_d > 0 on both positive rays (X_d, q) = (1, 0),
  (0, 1), and per-step ray growth >= c_0 b^(d - C sqrt(d)). Iterating from
  initial depth sum S_0 >= 100 (d_0 = 39 >= 4) via d = floor(S^(4/5)) and
  emitting ceil(2 sqrt(d)) stages with arbitrary depths in
  [d, d + floor(sqrt(d))] yields an explicit global aperiodic depth-1 pd
  family with prior log price O(d^(5/4)) = o(d^(3/2)) and no fixed positive
  odd-denominator rational follower.
  (b2) General periodic affine theorem, repeated-word / two-cut bounds, and
  exact positive-cone threshold: for actual positive parity blocks obeying
  Z_(t+1) = s_sigma b^(t + eps_sigma) Z_t + (A_sigma + B_sigma c^(t + eps_sigma)) q
  with Z_t = X_t + d_sigma q (sigma = t mod p), s_sigma > 0 a unit of
  Z[1/6], A_sigma, B_sigma, d_sigma in Z[1/6] with fixed common denominator,
  and Z_t = P_t delta + O(q) with delta >= c_0(X_4 + q) (c_0 > 0), choosing
  D past the finite transient where s_sigma b^(t + eps_sigma) <= 3 yields the
  full period-5 exclusion (kappa_5 > 1/5) and period-1..4 exclusions (e.g.,
  appending z_sigma >= 0 zeros to W_e gives s_sigma = 2^(-z_sigma)/h,
  A_sigma = 7 - 2^(-z_sigma)/2, B_sigma = -2^(1 - z_sigma), depth-1 pd).
  After a prefix 2^T X = a u + C q, K copies of a block V with native return
  2^ell X' = b_0 X + I q (b_0 = 3^k > 2^ell, I >= 0) satisfy
  2^(K ell) | F = (b_0 - 2^ell) X + I q with source price
  G = (b_0 - 2^ell)(a + C)/2^T + I, excluding positive fixed-denominator
  followers when sup 2^(K ell)/G = inf; distinct cuts s, t with identical
  L-bit futures and identical past words of weight K obey
  2^L 3^K <= (|P_t - P_s| + |Q_t - Q_s|) H on any non-periodic (in
  particular divergent) fixed-denominator rational orbit (X_j = P_j u + Q_j q).
  On arbitrary physical cuts t_1 < ... < t_m = T with L_0 = sum Z v_i
  (v_i = 2^(T - t_i)(3^(K_i), C_i)) and cylinder length N >= T + A of binary
  residue r_N, the exact certifying lattice for M = 2^A 3^B is
  L = L_0 cap {a, z == 0 mod 3^B} cap {a r_N + z == 0 mod 2^(T + A)}
  (plus 2^(T + A) | 2^N a when T <= N < T + A). In coordinates
  (s, x) = (a + z, a) with Hermite normal form Z(g, v) + Z(0, h)
  (g, h > 0, 0 <= v < h, g h = det L), the exact minimal uniformly positive
  price and maximal gain are
      k_* = min{k >= 1 : (v k mod h) <= g k},
      G_+ = g k_* / 2^T,  R_+ = 2^(T + A) 3^B / (g k_*),
  equivalently k_* is the least denominator of a rational in [(v - g)/h, v/h]
  (certified by sum_(k=1)^K (1 + floor((g - v) k / h) + floor(v k / h)) = 0
  at K = k_* - 1 and >= 1 at K = k_*). On any two fixed rank-two cuts of a
  nontrivial infinite tape, unbounded positive gain <=> sup_N 2^N / g_N = inf
  <=> no fixed positive odd-denominator rational follower (handling both
  v_2(r_N) = 0 and v_2(r_N) >= 1 by dividing out 2^(v_2(q_N)) so reduced
  q'_N is odd).
  (b3) Golden phase-zero exact small minima and moving-anchor signed bound:
  for g(t) = floor(t eta) = (floor(sqrt(5 t^2)) - t) // 2,
  eta = (sqrt(5) - 1)/2, eps_t = g(t + 1) - g(t), algebraic norms give
  ||t eta|| >= 1/(sqrt(5) t + 1/2) and Fibonacci stride defects {7, 8},
  {12, 13}, {20, 21} in [5, 5 + 3 F_k) for F_k = 5, 8, 13. The exact
  Euclidean shortest vectors (up to sign) of the local CRT lattice at
  (d, J) = (4, 1), (4, 2), (4, 3), (5, 1) are (-112, 16),
  (8239456, 1219680), (-19393463883, 221324816029), and (-5115905, 5299639).
  On any bounded-jitter W_e-tape, two future stages at anchor d force
  ||(v, q)|| >= 2^(3 e_d + 4)/sqrt(50) if Y_d != 0 and
  2^(e_d - 1 + 3 e_(d+1) + 4) | q if Y_d = 0 (odd numerator for e_d >= 3),
  giving log_2 lambda_1 >= 3 d - O_B(1) uniformly on the full signed CRT
  lattice.
  [map: shortcut T on positive and signed odd-denominator numerator layers]
status: proved
tier: 0
depends_on: []
created: 2026-12-10T01:25:00Z
updated: 2026-12-10T01:25:00Z
---

# theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_proof|_proof]]: Complete zero-import proof of L13752: three-function coprime-to-6 cyclotomic divisor C_(n,r), period-5 two-sided exclusion with formal ternary history (kappa_5 > 1/5) and period-6 barrier, 15,963-bit floor 49 and 4-cut quadratic forms, rung invariance and mod-11 half-rung counterexample, shifted 6-col Pade obstruction, arbitrary-jitter c_B d^(3/2) bound and aperiodic pd exclusion, periodic affine theorem, exact positive-cone threshold, and golden phase-0 bounds.

[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb and exact integer/Fraction verification for L13752 covering analytic margins (kappa_5, K(5,1,1/2), K(5,1,x_*), period-6 barrier), exact Bareiss determinants on the 15,963-bit lift (floor 49) and D = 7 formal-history lift (floor 92), X_6 - X_5, 4-cut forms, mod-11 half-rung counterexample, 6-col Pade collapse, filter (128,-360,243), positive-cone HNF threshold, golden phase-0 minima, and 5 cycle controls.

***

**Establishes the zero-import period-$5$ two-sided $2$-adic/$3$-adic determinant
exclusion on $W_e$-excursion tapes ($\kappa_5 = (2599 - 3236\log_2(27/16))/594 > 3491/14850 > 1/5$)
via a new coprime-to-$6$ cyclotomic divisor $C_{n, r} \mid T$ and formal
ternary history (together with the period-$6$ pricing barrier, a $15{,}963$-bit
height floor of $49$, four-cut quadratic linear forms, rung invariance, a
mod-$11$ half-rung counterexample, and a shifted $6$-column Padé obstruction),
plus an arbitrary bounded-jitter local lower bound $\log_2 \max(X_d, q) \ge c_B d^{3/2}$
yielding an explicit global aperiodic depth-$1$ present-dominated exclusion, a
general periodic affine excursion theorem, the exact Hermite-normal-form
positive-cone threshold on arbitrary cuts, and golden phase-zero lattice
bounds.**

## Statement

Use the shortcut map on integer numerator layers with positive odd denominator
$q$: bit `1` acts by $X \mapsto (3 X + q)/2$ and bit `0` acts by $X \mapsto X/2$,
with source height $H = \max(|u|, |q|)$ at starting stage $t = 4$ ($u = X_4$).
For stage depth $e \ge 1$, the excursion word $W_e = 10(110)^e 1^e 0$ has
length $4 e + 3$, odd count $3 e + 1$, unshifted law
$2^{4 e + 3} X_{t+1} = 3^{3 e + 1} X_t + I_e q$ with
$I_e = 7 \cdot 3^{3 e + 1} - 2^{3 e + 4} 3^e - 2^{4 e + 2} > 0$ coprime to $6$
($I_1 = 119$), and centered law on $Y_t = X_t + 7 q$:

$$
Y_{t+1} = h^{-1} b^{e_t} Y_t + \left(\frac{13}{2} - 2 c^{e_t}\right) q,
\qquad b = \frac{27}{16},\quad c = \frac{3}{2},\quad h = \frac{8}{3},\quad
\alpha = \log_2 b,\quad \beta = \log_2 27 = 4 + \alpha,\quad A = 1 + \frac{\beta}{4}.
$$

Every clause below is wholly zero-import.

- **(a) Period-$5$ two-sided exclusion, cyclotomic divisor, finite certificates, and rung/Padé obstructions.**
  1. *(Coprime-to-$6$ cyclotomic divisor)* Let $r \ge 1$ be a multiple of the
     period $p$ of $\epsilon_t$ in $e_t = t + \epsilon_t \ge 1$, let $s \ge 1$,
     $t_i = D + r i$, and $T = \det[Y_{t_i + s j}]_{0 \le i, j < n}$. Over
     $R = \mathbb{Z}[1/6]$ with $x_i = b^{r i}$ and $w_i = c^{r i}$, every
     $k \ge 0$ obeys $Y_{t_i + k} = P_k(x_i) Y_{t_i} + Q_k(x_i) q + U_k(x_i) w_i q$
     for polynomials $P_k, Q_k, U_k \in R[x]$ ($P_k$ a monomial). Hence on
     every integral lift of the prefix,
     $C_{n, r} := \prod_{m = 1}^{\lfloor (n - 1)/3 \rfloor} (27^{r m} - 16^{r m})^{n - 3 m}$
     satisfies $\gcd(C_{n, r}, 6) = 1$, $C_{n, r} \mid T$, and
     $\log_2 C_{n, r} = \frac{\beta r}{54} n^3 + O_r(n^2)$.
  2. *(Period-$5$ exclusion, formal ternary history optimum, and period-$6$ barrier)*
     Suppose $e_t = t + \epsilon_{t \bmod 5} \ge 1$ for all $t \ge t_0$ (so
     $I_{e_t} > 0$ throughout, with $D$ chosen past the finite transient where
     $e_t < 4$ so stage slopes exceed $3$). Combining $2$-adic and $3$-adic
     unit lower-triangular row elimination with $C_{n, r}$ and the uniform
     inverse-Vandermonde real sign bound gives $\log_2 H \ge K(r, s, x) n^2 - O(n)$
     for physical common horizons ($D = x n + O(1)$, $R_0 = r + s$,
     $h_2/n = 1/2$, $h_3/n = \min(x, 1/2)$), where
     $K(r, s, x) = A(x + R_0/3) + \frac{1}{6} - \frac{\beta}{24} + \frac{\beta r}{54} - \frac{\alpha}{2}(x^2 + R_0 x + R_0^2/3) - \frac{\beta(2 R_0 - 1)}{24}(1 - 2 x)_+^3$.
     At $(r, s, x) = (5, 1, 1/2)$,
     $K(5, 1, 1/2) = \frac{145}{27} - \frac{1501}{216}\alpha = \frac{1160 - 1501\alpha}{216} = 0.124601200243674... > \frac{481}{5400} = 0.089074074074074...$
     (using $3/4 < \alpha < 19/25$); its unique maximizer on $x \ge 0$ is
     $x_* = (1 - y_*)/2 = 0.413833457483886...$ with
     $y_* = (\sqrt{\alpha^2 + 4 B C} - \alpha)/B = 0.172333085032227...$
     ($B = 11\beta$, $C = 7\alpha/2 - A$), giving
     $K(5, 1, x_*) = 0.149711444515221...$. Extending $e_t$ backward over
     $\mathbb{Q}$ to $t < 4$ stabilizes formal ternary valuations
     $v_3(Y_t) \ge -C_\epsilon$ once $e_t \le -1$; remainder-only $m = 2 h_3$
     elimination with row-wise horizons
     $m_i = \min(i, \frac{2 r i + 2(D + s(n - 1 - i))}{1 + 2 r})$ raises the
     cubic margin to
     $K_{\mathrm{v}}(r, s, x) = A(x + R_0/3) + \frac{1}{6} - \frac{\beta}{24} + \frac{\beta r}{54} - \frac{\alpha}{2}(x^2 + R_0 x + R_0^2/3) + \frac{\beta(1 - 2 x)_+^3}{24(1 + 2 r)(1 + 2 s)}$,
     maximized at fixed $D = O(1), r = 5, s = 1$ with
     $\kappa_5 := K_{\mathrm{v}}(5, 1, 0) = \frac{2599 - 3236\alpha}{594} = 0.262936099324942... > \frac{3491}{14850} = 0.235084175084175... > \frac{1}{5}$,
     excluding every fixed positive odd-denominator rational follower for every
     period-$5$ perturbation of $e_t$ (including $e_t = t + \mathbf{1}_{5 \mid t}$).
     Conversely, for every $r \ge 5, s \ge 1$ with $R_0 = r + s \ge 7$ (every
     period $p \ge 6$ on a single-phase grid), both $K$ and $K_{\mathrm{v}}$
     are strictly negative on $x \ge 0$
     ($K_{\mathrm{v}}(6, 1, 0) = -\frac{586\alpha - 399}{78} = -0.555949695740930... < 0$,
     and $24(1 + 2 r)(1 + 2 s) \ge 936 > 792$ keeps the $R_0 \ge 7$ upper bound
     strictly negative), and inserting column gaps on a regular row grid with
     $r \ge 5$ cannot improve the displayed guaranteed exponent because
     $3\alpha > A$.
  3. *(Finite positive certificates and four-cut quadratic linear forms)* On
     the $15{,}963$-bit prefix of $e_t = t + \mathbf{1}_{5 \mid t}$
     ($n = 12, D = 16, r = 5, s = 1, h_2 = h_3 = 7$, stages $4..88$), exact
     computation gives $T > 0$, $C_{12, 5} \mid T$, $v_2(T) \ge 6662$
     (observed $6662$), $v_3(T) \ge 3245$ (observed $3255$), Archimedean price
     $\le 11{,}927$ bits before $H^{12}$, and certified positive height floor
     $\lfloor \log_2(2^{6662} 3^{3245} C_{12, 5} / 2^{11927})/12 \rfloor = 49$
     (formal-history test at $D = 7, n = 12$ yields floor $92$). Directly on
     $e_4 = 4, e_5 = e_6 = 6$, $Z = X_6 - X_5$ has strictly positive slope and
     intercept with price $G < 351$, $2^{22} 3^4 \mid Z$, and $M/G > 2^{19}$.
     Rotating the stage-$7$ CRT lattice $v \equiv \rho q \pmod{2^L 3^B}$ and
     encoding $b_0 q$ on four native cuts supplies strictly positive
     original-source four-cut integer linear forms with
     $\log_2(M/G) \ge K n^2 - O(n)$ (for $K = K(5, 1, 1/2)$ and $K = \kappa_5$).
  4. *(Rung invariance, mod-$11$ half-rung counterexample, and shifted $6$-column Padé obstruction)*
     After the head and $k$ ladder rungs, $R_k + 5 q = \frac{3}{4}(9/8)^k Y_t$;
     after the ladder and $j$ odd steps,
     $O_j + q = c^j[\frac{3}{4}(9/8)^{e_t} Y_t - 4 q]$. Any row-plus-column
     separable rung index scales $T$ by $\{2, 3\}$-units, preserving all gains.
     On $e_t = t + \mathbf{1}_{5 \mid t}$ with $D = 4, n = 4, r = 5, s = 1$,
     $q = 1$ (and also $q = 5^{5(T+1)} \equiv 1 \pmod{11}$ in
     $\mathbb{Z}[1/5]$), $Y_4 \equiv 1 \pmod{11}$ through stage $22$,
     $\det[Y_{5 i + j}] \equiv 0 \pmod{11}$ while the centered half-rung matrix
     ($k = \lfloor e_t/2 \rfloor$) has $\det \equiv 1 \pmod{11}$ ($9 \pmod{11}$
     before restoring $(3/4)^4 \equiv 5 \pmod{11}$), refuting $C_{4, 5}$
     divisibility on half-rungs. Pairing $Y_{t + j + 1}$ with
     $h^{-1} b^{e_{t + j}} Y_{t + j}$ for three consecutive $j$ produces a
     $6$-column matrix of rank $\le 5$ whose determinant vanishes identically
     on every lift.

- **(b) Arbitrary-jitter local bound, aperiodic pd exclusion, general periodic affine theorem, exact positive-cone threshold, and golden phase-zero bounds.**
  1. *(Arbitrary bounded-jitter local bound and global aperiodic pd exclusion)*
     Fix $B \ge 0$ and suppose $0 \le \epsilon_t \le B$ on $m + m/3$ stages
     starting at $d$ ($m = 3 \lfloor a_B \sqrt{d}/3 \rfloor$). Siegel
     elimination of the first $k = m/3$ inverse pairs yields a nonzero integer
     form $Z = \sum_{i = 0}^m w_i Y_{d + i}$ with $2^{4 k d} \mid Z$ and
     positive last-term dominance on both positive rays
     $(X_d, q) = (1, 0), (0, 1)$, proving
     $\log_2 \max(X_d, q) \ge (4/3 - \alpha) m d - O_B(m^2 + d) \ge c_B d^{3/2}$
     on every positive integral lift (concrete first-pair filter
     $(128, -360, 243)$ on stages $6, 7, 8$ has roots $16/27, 8/9$, $Z > 0$,
     and $2^{27} \mid Z$). The same bound holds on wide windows
     $e_t \in [d - C\sqrt{d}, d + C\sqrt{d}]$ with $m = \gamma \sqrt{d} + O(1)$,
     $\gamma < \frac{3\alpha}{16\beta C}$ ($\gamma \le 0.059$ at $C = 1$), and
     extends to any finite alphabet of $(s_t, A_t, B_t, d_t)$ of form (9) with
     fixed shift clearing, $Z_d > 0$ on both positive rays $(1, 0), (0, 1)$,
     and per-step ray growth $\ge c_0 b^{d - C\sqrt{d}}$. Iterating from
     initial depth sum $S_0 \ge 100$ ($d_0 = 39 \ge 4$) via
     $d = \lfloor S^{4/5} \rfloor$ and emitting $\lceil 2\sqrt{d} \rceil$
     stages of arbitrary depths in $[d, d + \lfloor \sqrt{d} \rfloor]$ yields
     an explicit global aperiodic depth-$1$ present-dominated family with prior
     log price $O(d^{5/4}) = o(d^{3/2})$ and no fixed positive odd-denominator
     rational follower.
  2. *(General periodic affine excursion theorem, repeated-word / two-cut bounds, and exact positive-cone threshold)*
     For actual positive parity blocks obeying
     $Z_{t+1} = s_\sigma b^{t + \epsilon_\sigma} Z_t + (A_\sigma + B_\sigma c^{t + \epsilon_\sigma}) q$
     with $Z_t = X_t + d_\sigma q$ ($\sigma = t \bmod p$), $s_\sigma > 0$ a
     unit of $\mathbb{Z}[1/6]$, $A_\sigma, B_\sigma, d_\sigma \in \mathbb{Z}[1/6]$
     with fixed common denominator, and $Z_t = P_t \delta + O(q)$ with
     $\delta \ge c_0(X_4 + q)$ ($c_0 > 0$), choosing $D$ past the finite
     transient where $s_\sigma b^{t + \epsilon_\sigma} \le 3$ gives the full
     period-$5$ exclusion ($\kappa_5 > 1/5$) and period-$1..4$ exclusions (for
     example, appending $z_\sigma \ge 0$ zeros to $W_e$ gives
     $s_\sigma = 2^{-z_\sigma}/h$, $A_\sigma = 7 - 2^{-z_\sigma}/2$,
     $B_\sigma = -2^{1 - z_\sigma}$, preserving depth-$1$ pd). After a prefix
     $2^T X = a u + C q$, $K$ copies of a block $V$ with native return
     $2^\ell X' = b_0 X + I q$ ($b_0 = 3^k > 2^\ell, I \ge 0$) satisfy
     $2^{K \ell} \mid F = (b_0 - 2^\ell) X + I q$ with price
     $G = (b_0 - 2^\ell)(a + C)/2^T + I$, excluding fixed-denominator positive
     followers whenever $\sup 2^{K \ell}/G = \infty$; distinct cuts $s, t$ with
     identical $L$-bit futures and identical past words of weight $K$ satisfy
     $2^L 3^K \le (|P_t - P_s| + |Q_t - Q_s|) H$ on any non-periodic (in
     particular divergent) fixed-denominator rational orbit
     ($X_j = P_j u + Q_j q$). On arbitrary cuts $t_1 < \dots < t_m = T$ with
     $L_0 = \sum \mathbb{Z} v_i$ ($v_i = 2^{T - t_i}(3^{K_i}, C_i)$) and
     cylinder length $N \ge T + A$ of binary residue $r_N$, the exact
     certifying lattice for $M = 2^A 3^B$ is
     $L = L_0 \cap \{a, z \equiv 0 \pmod{3^B}\} \cap \{a r_N + z \equiv 0 \pmod{2^{T + A}}\}$
     (plus $2^{T + A} \mid 2^N a$ when $T \le N < T + A$). In coordinates
     $(s, x) = (a + z, a)$ with Hermite normal form
     $\mathbb{Z}(g, v) + \mathbb{Z}(0, h)$ ($g, h > 0, 0 \le v < h, g h = \det L$),
     the exact minimal uniformly positive price and maximal gain are
     $k_* = \min\{k \ge 1 : (v k \bmod h) \le g k\}$, $G_+ = g k_*/2^T$, and
     $\mathcal{R}_+ = 2^{T + A} 3^B / (g k_*)$, equivalently $k_*$ is the least
     denominator of a rational in $[(v - g)/h, v/h]$, certified by
     $\sum_{k=1}^K (1 + \lfloor (g - v) k / h \rfloor + \lfloor v k / h \rfloor)$
     vanishing at $K = k_* - 1$ and being $\ge 1$ at $K = k_*$. On any two
     fixed rank-$2$ cuts of a nontrivial infinite tape, unbounded positive gain
     is equivalent to $\sup_N 2^N / g_N = \infty$ and equivalent to having no
     fixed positive odd-denominator rational follower (handling both
     $v_2(r_N) = 0$ and $v_2(r_N) \ge 1$ by dividing out $2^{v_2(q_N)}$ so
     reduced $q'_N$ is odd).
  3. *(Golden phase-zero exact small minima and moving-anchor signed bound)*
     For $g(t) = \lfloor t\eta \rfloor = (\lfloor \sqrt{5 t^2} \rfloor - t)//2$,
     $\eta = (\sqrt{5} - 1)/2$, $\epsilon_t = g(t + 1) - g(t)$, algebraic norms
     give $\|t\eta\| \ge 1/(\sqrt{5} t + 1/2)$ and Fibonacci stride defects
     $\{7, 8\}, \{12, 13\}, \{20, 21\}$ in $[5, 5 + 3 F_k)$ for
     $F_k = 5, 8, 13$. The exact Euclidean shortest vectors (up to sign) of the
     local CRT lattice at $(d, J) = (4, 1), (4, 2), (4, 3), (5, 1)$ are
     $(-112, 16)$, $(8{,}239{,}456, 1{,}219{,}680)$,
     $(-19{,}393{,}463{,}883, 221{,}324{,}816{,}029)$, and
     $(-5{,}115{,}905, 5{,}299{,}639)$. On any bounded-jitter $W_e$-tape, two
     future stages at anchor $d$ force $\|(v, q)\| \ge 2^{3 e_d + 4}/\sqrt{50}$
     if $Y_d \neq 0$ and $2^{e_d - 1 + 3 e_{d+1} + 4} \mid q$ if $Y_d = 0$,
     proving $\log_2 \lambda_1 \ge 3 d - O_B(1)$ uniformly on the full signed
     CRT lattice.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) breaks the period-$5$ determinant barrier on $W_e$-excursion tapes
by uncovering a third integral divisor $C_{n, r}$ coprime to $6$ inside the
same $n \times n$ determinant $T$ via three-function polynomial alternation over
$\mathbb{Z}[1/6]$. Adding its $\frac{5\beta}{54} n^3$ bits of credit turns the
previous negative period-$5$ margin into $+0.12460120...$ (physical common
horizons at $x = 1/2$), $+0.14971144...$ (optimal physical common horizon), and
$\kappa_5 = 0.26293609... > 1/5$ (formal ternary history with row-wise horizons
at fixed $D = O(1)$), raising the $15{,}963$-bit certified floor from $-11$ to
$49$ and delivering four-cut positive linear forms with quadratic log gain. At
the same time, the exact pricing formula identifies a period-$6$ barrier
($K_{\mathrm{v}}(6, 1, 0) = -0.55594969... < 0$) and refutes naive rung
transplants (mod-$11$ half-rung counterexample) and shifted $6$-column Padé
extensions (rank $\le 5$).

Clause (b) removes periodicity altogether at the local scale: Siegel elimination
on $m + m/3$ stages with $m \asymp \sqrt{d}$ yields a period-free local lower
bound $\log_2 \max(X_d, q) \ge c_B d^{3/2}$, which excludes an explicit global
aperiodic depth-$1$ present-dominated tape family whose past affine price is
$O(d^{5/4})$. It further generalizes the period-$5$ theorem to periodic affine
excursion laws, characterizes optimal uniformly positive linear forms on
arbitrary cuts via an exact Hermite-normal-form rational-interval minimum
(proving the rank-$2$ equivalence with nonexistence of fixed-denominator
positive followers), and establishes exact small minima and linear-in-$d$
moving-anchor signed lattice growth at golden phase zero.

## What it does not give

- **No exclusion for period $\ge 6$, arbitrary bounded jitter on $e_t = t + O(1)$, individual golden phase zero, or full `L528`.**
  On $e_t = t + O(1)$, the past-to-window affine log price is
  $\frac{\alpha}{2} d^2 + O_B(d)$, which exceeds both the $c_B d^{3/2}$ local
  Siegel bound of Clause (b1) and the $3 d - O_B(1)$ moving-anchor signed bound
  of Clause (b3). General `L528` / `L13595` divergent orbits need not follow
  periodic affine excursion laws (9) or long repeated-block words.
- **No optimality over irregular row sets or arbitrary auxiliary spaces.**
  The period-$6$ barrier and column-gap optimality in Clause (a2) apply to the
  displayed shifted monic pricing model on regular row grids; irregular row
  indexing or auxiliary constructions beyond $C_{n, r}$ are not ruled out.

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Wholly zero-import
(`depends_on: []`, `sources: []`); `L528` and `L13595` are mentioned for
research context only and are not consumed.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/evidence/main.py
```

Default mode completes in about fifteen seconds; pass `--quick` for a reduced
run completing in under two seconds.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Beat the period-$6$ deficit $(586\alpha - 399)/78$ per $n^3$ using
      irregular row selection or a stronger arithmetic divisor beyond $C_{n, r}$.
- [ ] Close the $d^{3/2}$ vs. $\frac{\alpha}{2} d^2$ gap for arbitrary bounded
      jitter on $e_t = t + O(1)$ and golden phase zero toward `L528`.
