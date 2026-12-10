---
name: theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp
desc: |
  Zero-import two-prime determinant irrationality for paired increasing-depth
  orientations of periods 1..8 (F_8(1/4) > 1/40, F_9 < 0) and periodic depth
  perturbations on the expanding ramp through period 17 (binary p <= 8, x = 1/2);
  direct VW periods 1-2, 5^k-flipped nonperiodic exclusions, and affine-block
  iff balance; G_Q obstructions and Hankels, 512-word 9-pair gcd, 4-hop 129-130
  bit filter, metric/Sturmian bounds, and plateaus.
tags: []
sources:
  - "K. Väänänen and R. Wallisser, Zu einem Satz von Skolem über lineare Unabhängigkeit von Werten gewisser Thetareihen, Manuscripta Math. 65 (1989), no. 2, 199-212, SATZ, pp. 200-201 (library/vaananen_wallisser_1989_tschakaloff_independence/satz)."
id: L13754
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on odd-denominator
  rationals Z_(2), with alpha := log_2 3 = 1.5849625007..., sigma := 2 alpha - 3
  = 0.1699250014..., and ordinary hop bridge 2^(g + d') m' = 3^d m + 2^g - 1
  (L379 Theorem U). Write T_Q(z) := sum_(j >= 0) Q^(-binom(j, 2)) z^j.
  (a) PAIRED INCREASING-DEPTH BANK IRRATIONALITY, 5^k-FLIPS, G_Q OBSTRUCTIONS,
  AND AFFINE-BLOCK PROJECTION:
  For pair index j >= 0 with orientation b_j in {0, 1}, pair depths (d, d + 1)
  where d = 20 + 2j, pair gaps (a + b_j, a + 1 - b_j) where a = 10 + j, clocks
  K_j = 3 j^2 + 61 j, P_j = 2 j^2 + 39 j, base Q = 81/64, toll
  F_b = 2^(2a + d + 2) - 3^(d + 1) + 2^(a + b) (3^(d + 1) - 2^(d + 1)),
  u_j(b) = 2^(K_j) F_b / 3^(P_(j + 1)), and compatible 2-adic bank
  xi_b = -sum_(j >= 0) u_j(b_j) in Z_2:
  (a1) Complementary-pair projection (conditional on Vaananen-Wallisser 1989 SATZ,
  library/vaananen_wallisser_1989_tschakaloff_independence/satz):
  Phi := -xi_b - xi_(bar b) = sum_(ell=1)^4 c_ell T_Q(z_ell) is independent of b,
  with (c_ell, z_ell) = (3*2^10/3^20, 2^65/3^43), (-2/3^20, 2^64/3^43),
  (2^43/3^41, 2^68/3^45), (-3*2^31/3^41, 2^67/3^45), gamma = 1 - 6/(4 alpha)
  = 0.0536053696... < 1/18 < Gamma_4 = (9 - sqrt(65))/8, and
  1 + theta(4, 0, gamma) + 1/4 = 15.127515... < 16. Hence 1, T_Q(z_1), ..., T_Q(z_4)
  are Q-linearly independent, at most one of xi_b, xi_(bar b) is rational, and any
  positive odd integer followers M, M' through pair n obey
  max(log_2 M, log_2 M') >= K_n / 16 - O(1) uniformly in b. For the difference toll
  D_j = u_j(1) - u_j(0) and dyadic shift h = 2^k, v_2(D_(h+j)/R_h / D_j) = h(6j + 1)
  (obstructing scalar self-pairing) while log_2 M_h = sigma h^2 + (39 alpha - 61) h + O_M(1).
  (a2) Direct VW periods 1-2 and 6-point alternating (conditional on VW 1989 SATZ):
  Splitting j = p m + a yields 4p points y_(ell, a) = z_ell^p Q^(-p a - binom(p, 2))
  at base Q^(p^2), pairwise inequivalent mod Q^(p^2 Z) for all p >= 1 with unchanged
  gamma; admissible arities are exactly 1 <= m <= 9, reaching precisely p in {1, 2}.
  Alternating tapes also admit a 6-point proof at base Q via T_Q(z_1..z_4, -z_1, -z_4).
  (a3) Zero-import two-prime determinant for pair periods 1 <= p <= 8 and one-cut
  obstruction: For any orientation b of pair period 1 <= p <= 8 and positive odd
  rational entrance u/v (u, v > 0 coprime, v odd, H = max(u, v)) with numerator states
  X_(j+1) = A Q^j X_j + v B_j (A = 3^41/2^64 > 1, B_j = F_(b_j)/2^(64 + 6j)),
  forming D = det[X_(D + p i + j)]_(0 <= i, j < n) with D = h = ceil(n/4) + 2 yields,
  for every follower of D + (p + 1)(n - 1) + h pairs,
      log_2 H >= F_p(1/4) n^2 - O_p(n),
  with F_p(x) = 3x/4 + 5/16 + p/4 + alpha(x/2 + 1/8 + p/6) - sigma(x^2 + (p+1)x + (p+1)^2/3),
  satisfying F_8(1/4) = 0.02859735... > 127/4800 = 0.0264583... > 1/40 and F_p(1/4) > 1/40
  for all 1 <= p <= 8, while F_9(1/4) = -0.575915... < 0 and F'_9(1/4) = -0.241731... < 0.
  Allowing either sign of u and shifting finite prefixes, every eventually periodic
  orientation of pair period 1 <= p <= 8 has irrational compatible bank xi_b in Z_2 \ Q.
  At a single cut, N_n = 3^(P_n)(M + sum_(j<n) u_j(b_j)) has v_2(N_n) = K_n,
  log_2 N_n = alpha P_n + O_M(1), and exact v_3(N_n) = 0 (last gap g odd) or
  1 + v_3(g/2) (g even).
  (a4) Zero-import signed series G_Q obstructions and exact Hankels: For t_j = s_2(j) mod 2,
  sigma_j = 2 t_j - 1, and G_Q(z) = sum_(j >= 0) sigma_j Q^(-binom(j, 2)) z^j:
  for every h = 2^k, G_Q(z) = sum_(a < h) (-1)^(s_2(a)) Q^(-binom(a, 2)) z^a
  G_(Q^(h^2))(z^h Q^(-binom(h, 2) - h a)) with h arguments inequivalent mod Q^(h^2 Z);
  G_Q satisfies no nontrivial scalar binary Mahler equation over Q(z) with A_0 != 0,
  no nontrivial scalar linear Q-difference equation over Q(z), and is transcendental
  over C(z). For arbitrary signs sigma_m in {+1, -1} and a_m = sigma_m Q^(-binom(m, 2)),
  every r x r coefficient Hankel H = det[a_(e + i + j)] (e >= 0, r >= 1) is nonzero
  with exact valuations v_2(H) = 6 r binom(e + r - 1, 2) and
  v_3(H) = -4 sum_(i=0)^(r-1) binom(e + 2i, 2).
  (a5) 5^k-flipped nonperiodic exclusions (conditional on VW 1989 SATZ) and zero-import
  Z_2 injection: Flipping a constant reference bit ref in {0, 1} solely at j = 5^k (k >= 0),
  every odd-denominator rational follower u/v (either sign of u, v > 0 odd, H = max(|u|, v))
  of prefix n = 5^k (k >= 1) obeys log_2 H >= (3/16 - 2 alpha / 25) n^2 - O(n), where
  3/16 - 2 alpha / 25 = 0.0607029999... > 0; hence both 5^k-flipped nonperiodic banks
  are irrational. Unconditionally, for distinct b, b' first disagreeing at j,
  v_2(xi_b - xi_(b')) = K_j + 10 + j, injecting {0, 1}^N into Z_2.
  (a6) General affine-block projection and iff exponential-moment balance: For affine depths
  d_i = d_0 + c i (d_0, c >= 1), block length r >= 1, positive gaps
  g_(r j + s) = u_s + k_s j + e_s^(a) (k_s >= 0, common block sum sum_(s<r) e_s^(a) = E),
  and positive integer weights omega_a, the weighted bank sum collapses to a selection-invariant
  finite Q-linear combination of Tschakaloff series at base q = 3^V / 2^U
  (V = c r^2, U = c r^2 + sum_(s<r) k_s) across free block choices iff every prefix
  exponential moment W_s = sum_a omega_a 2^(sum_(i<s) e_i^(a)) (0 <= s <= r) is constant
  across allowed tuples. Under this balance, exact arity is m = r + #{s : k_s > 0} with
  nonzero coefficients and arguments pairwise inequivalent mod q^Z; conditional on VW 1989
  SATZ, whenever gamma = 1 - U / max(alpha V, U) < Gamma_m, positive integer followers satisfy
  max_a log_2(M_a + 1) >= K*_n / (1 + theta(m, 0, gamma) + eps) - O(1) and at least one
  bank per tuple is irrational.
  (b) PERTURBED EXPANDING RAMP CERTIFICATES (PERIOD <= 17, 512-WORD 9-PAIR GCD,
  4-HOP FILTER, METRIC/STURMIAN BOUNDS, AND NEAR-CRITICAL PLATEAUS):
  On blocks 1^(d_i) 0^(24 + i) 010 with d_i = 64 + 2i + eps_i (eps_i in {0, 1}),
  L_i = 91 + 3i + eps_i, s_i = 65 + 2i + eps_i, shifted state Y_i = n_(c_i) + q obeying
  Y_(i+1) = S_i Y_i + q tau_i (S_i = a b^i c^(eps_i), a = 3^65/2^91 > 4096, b = 9/8,
  c = 3/2, tau_i = 5/4 - 3 * 2^(-27 - i)), and opposite-sign-cone dual floor S_N = 2^N / H_-
  (L13717, with H_+/2 <= S_N <= H_+):
  (b1) Direct stride-p polynomial (zero-import): For period p,
  P(X) = prod_(k=1)^m prod_(e in {0, 1}) (3^(2 k p) X - 2^(p (3k - e))) yields
  log_2 S_N >= D_p(x) m^2 - O_p(m) (J = x m + O(1), x > 0, N = c_(J + 2pm + m)) with
  D_p(x) = 3x + 3/2 - p sigma - (sigma/2)(x + 2p)^2; D_4(10) = 3.292449... > 3 while
  max_x D_5(x) = -2.867353... < 0, and exact representative valuation E_* cannot rescue
  this unmodified raw filter at p >= 5.
  (b2) Two-prime determinant for periodic jitter p <= 17 (binary p <= 8; zero-import):
  Pinning the uniform witness x = 1/2 (D = h = ceil(n/2)) on Delta = det[Y_(D + p i + j)]
  at N = c_(D + (p + 1)(n - 1) + h), for every nonzero nonnegative compatible pair (n_0, q)
  with H = max(n_0, q) (where E = 0 identically on the axis q = 0 and delta > q on q > 0,
  ensuring nonsingularity for n >= n_0(p) with n < n_0(p) absorbed into -O_p(n)),
      log_2 H >= (B_p(1/2) + z alpha C_p(1/2) - W_p(1/2)) n^2 - O_p(n),
  with B_p(x) = 3x/4 + p/4 + 3/8, C_p(x) = x/2 + (2p + 1)/12,
  W_p(x) = (sigma/2)(x^2 + (p + 1)x + (p + 1)^2/3), and identical quadratic lower bound for
  log_2 S_N (via S_N >= H_+/2 or Gauss rounding about (R, R)). At z = 0 (binary-only):
  M_8(1/2) = 0.0524406... > 0 (all 1 <= p <= 8 positive at x = 1/2) and M_9(0) = -0.207083... < 0;
  at z = 1 (two-prime): M_17(1/2) = 0.0571947... > 1/20 (all 1 <= p <= 17 positive at x = 1/2)
  and M_18(1/2) = -0.518996... < 0. Hence every periodic jitter of period p <= 17 excludes
  every fixed positive rational entrance. At n = 2, D = h = 1, eps_i = 1_(p | i), exact
  certified floors (p, N, v_2, v_3, g) are (2, 488, 165, 1, 49), (3, 593, 166, 1, 43),
  and (4, 702, 168, 1, 38).
  (b3) Complementary balanced pairs (w_m = eps_(2m) = 1 - eps_(2m+1), K_j = 6j^2 + 180j):
  Zero-import direct degree-4m filter gives log_2(H H') >= (18 - 58 sigma) m^2 - O(m) at
  6m pairs (18 - 58 sigma = 8.1443499... > 8). Conditional on VW 1989 SATZ at Q = 3^8/2^12,
  uniformly log_2(H H') >= K_j/16 - O(1) and max(log_2 H, log_2 H') >= K_j/32 - O(1),
  so at most one of eta_w, eta_(1-w) is rational.
  (b4) 5-pair Thue-Morse Bezout and 512-word 9-pair gcd (zero-import): The odd pair-toll
  parts U_m(w) satisfy gcd(U_m(0), U_m(1)) = 1 for all m; on Thue-Morse (and complement)
  gcd(U_0, U_3, U_6, U_9, U_21) = 1, representing 2^(d_*)(A n + B q) at identical discount
  from even checkpoints through hop 44. Across all 512 balanced 9-pair words,
  gcd_(0 <= m < 9) U_m(w_m) = 1 for 511 words and = 5 solely for 010101010, so integer
  pair-checkpoint weights realize every target row up to a power of 2 and odd factor <= 5.
  (b5) 3-hop exact representation and uniform 4-hop filter (zero-import): Because
  u_1 - 2 u_0 = 3 and 3 nmid u_0, integer combinations of Y_0, Y_1, Y_2 realize
  2^(b_*)(A n + B q) with zero discount loss on every jitter word. The 3-term filter
  F = 32 c^(eps_0) Y_0 - 108 c^(eps_1) Y_1 + 81 c^(eps_2) Y_2 certifies exact floor
  [130, 129, 130, 130, 129, 129, 130, 129] bits over all 8 initial triples (with
  ceil(log_2 F(1, 1)) in {32, 33, 33, 34}), and at hop 0 exactly S_N = 2^(d_0 - 1).
  (b6) Metric, Kolmogorov, a.e. Sturmian, and Konig criterion (zero-import): For independent
  fair jitter (or fair pair orientations), log_2 S_N = N/2 + O(sqrt(N) log(N + 2)) a.s.;
  if liminf K(eps_(<r))/r >= delta in (0, 1], then liminf N^(-1) log_2 S_N >= delta^2 / 2;
  for Golden Sturmian jitter at phase phi, Lebesgue-a.e. phi obeys
  log_2 S_N >>_(phi, eta) N / (log(N + 2))^(2 + eta) for all eta > 0; and universal
  positive-rational exclusion across {0, 1}^N holds iff the computable binary tree of cap-H
  surviving prefixes empties at finite rank for every H >= 1.
  (b7) Fractional-power and logarithmic near-critical plateaus (zero-import): On formal H1
  tapes (L577) with d_i = 64 + floor(i^theta) (0 < theta < 1) or d_i = 64 + floor(log_2(i + 1)),
  L(d) = floor(alpha(d + 1)), g(d) = L(d) - d - 3, blocks 1^d 0^(g(d)) 010, one has
  A_(c_i) asymp i (A_(c_i)/d_i -> infinity, A_(c_i) = o(i^2)), and the repeated-expanding-block
  certificate F = (P - 2^L) Y + I q gives gains (alpha/theta - 1 - o(1)) r and
  (alpha - o(1)) r log_2 r, excluding every positive rational entrance (finite witnesses:
  sqrt d = 70 ranks 36..48, N = 5341, gain 1320 bits; log d = 69 ranks 31..62, N = 6855,
  gain 3393 bits).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L379
  - L577
  - L13717
created: 2026-12-10T01:21:08Z
updated: 2026-12-10T01:21:08Z
---

# theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_proof|_proof]]: Complete proof of L13754: complementary-pair and direct VW period 1-2/6-point
alternating projections, zero-import two-prime determinants for periods 1..8
and perturbed-ramp periods 1..17 (x = 1/2), G_Q decimation/Mahler/Q-difference
obstructions and Hankels, 5^k-flipped exclusions, affine-block iff balance,
direct stride p <= 4 cutoff, 5-pair/9-pair gcd, 3-hop/4-hop filters, metric
and Sturmian bounds, and near-critical plateaus.

[[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
L13754: VW windows, period 1..8 and 1..17 determinant margins and finite
cylinders, G_Q Hankels, 5^k-flip margin, affine-block balance, direct stride
p <= 5 filters, 126 oriented pairs, 512 nine-pair gcds, 36,096-bit 3/5/9-pair
traces, 8-triple 4-hop filter, plateaus, and six hostile cycle controls.

***

**Proves zero-import two-prime determinant irrationality and quadratic height
floors for every individual paired increasing-depth orientation of pair period
$1 \le p \le 8$ and every periodic depth perturbation of period $1 \le p \le 17$
on the mixed-gap expanding ramp (uniform witness $x = 1/2$), alongside
Väänänen–Wallisser complementary-pair, $5^k$-flipped nonperiodic, and
affine-block iff balance theorems, $G_Q$ functional-equation obstructions and
exact Hankels, the 512-word 9-pair gcd classification, a uniform 4-hop
$129$–$130$ bit filter, metric/Kolmogorov/a.e.-Sturmian/König bounds, and
near-critical plateau exclusions.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on
odd-denominator rationals $\mathbb{Z}_{(2)}$, with
$\alpha := \log_2 3 = 1.5849625007...$,
$\sigma := 2\alpha - 3 = 0.1699250014...$, the ordinary hop bridge
$2^{g + d'} m' = 3^d m + 2^g - 1$ of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (Theorem U),
and the Tschakaloff series
$T_Q(z) := \sum_{j \ge 0} Q^{-\binom{j}{2}} z^j$.

- **(a) Paired increasing-depth bank irrationality, $5^k$-flips, $G_Q$
  obstructions, and affine-block projection.** On paired depths $(20+2j, 21+2j)$
  and paired gaps $(10+j+b_j, 10+j+1-b_j)$ ($b_j \in \{0, 1\}$,
  $K_j = 3j^2 + 61j$, $P_j = 2j^2 + 39j$, $Q = 81/64$, compatible bank
  $\xi_b = -\sum_{j \ge 0} u_j(b_j) \in \mathbb{Z}_2$):
  1. *Complementary-pair projection (conditional on
     [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989) SATZ]]).*
     $\Phi := -\xi_b - \xi_{\bar b} = \sum_{\ell=1}^4 c_\ell T_Q(z_\ell)$
     has $\gamma = 1 - 6/(4\alpha) = 0.0536053696... < 1/18 < \Gamma_4 = (9 - \sqrt{65})/8$
     and $1 + \theta(4, 0, \gamma) + 1/4 = 15.127515... < 16$, so
     $1, T_Q(z_1), \dots, T_Q(z_4)$ are $\mathbb{Q}$-linearly independent, at
     most one of $\xi_b, \xi_{\bar b}$ is rational, and positive odd integer
     followers $M, \widetilde{M}$ through pair $n$ obey
     $\max(\log_2 M, \log_2 \widetilde{M}) \ge K_n / 16 - O(1)$ uniformly in $b$.
     Under a dyadic shift $h = 2^k$, $v_2(D_{h+j}/(R_h D_j)) = h(6j + 1)$
     (obstructing scalar self-pairing) while
     $\log_2 M_h = \sigma h^2 + (39\alpha - 61) h + O_M(1)$.
  2. *Direct VW periods $1$–$2$ and $6$-point alternating (conditional on
     Väänänen–Wallisser 1989 SATZ).* Splitting $j = pm + a$ yields $4p$
     pairwise inequivalent points at base $Q^{p^2}$ with unchanged $\gamma$;
     the exact admissible arities are $1 \le m \le 9$, reaching precisely
     $p \in \{1, 2\}$. Alternating orientations also admit a direct $6$-point
     proof at base $Q$ using $T_Q(z_1), \dots, T_Q(z_4), T_Q(-z_1), T_Q(-z_4)$.
  3. *Zero-import two-prime determinant for pair periods $1 \le p \le 8$ and
     one-cut obstruction.* For any period-$p$ orientation ($1 \le p \le 8$) and
     positive odd-denominator rational entrance $u/v$ ($H = \max(u, v)$)
     following $D + (p+1)(n-1) + h$ pairs ($D = h = \lceil n/4 \rceil + 2$),
     $\log_2 H \ge F_p(1/4) n^2 - O_p(n)$ with
     $F_8(1/4) = 0.02859735... > 127/4800 = 0.0264583... > 1/40$ and
     $F_p(1/4) > 1/40$ for all $1 \le p \le 8$, while
     $F_9(1/4) = -0.575915... < 0$ and $F'_9(1/4) = -0.241731... < 0$.
     Allowing either sign of $u$ and finite initial changes, every eventually
     periodic orientation of pair period $1 \le p \le 8$ has irrational
     $\xi_b \in \mathbb{Z}_2 \setminus \mathbb{Q}$. At a single cut,
     $N_n = 3^{P_n}(M + \sum_{j<n} u_j(b_j))$ has $v_2(N_n) = K_n$,
     $\log_2 N_n = \alpha P_n + O_M(1)$, and exact $v_3(N_n) = 0$ ($g$ odd) or
     $1 + v_3(g/2)$ ($g$ even).
  4. *Zero-import $G_Q$ decimation, obstructions, transcendence, and Hankels.*
     For $\sigma_j = 2 t_j - 1$ ($t_j = s_2(j) \bmod 2$) and
     $G_Q(z) = \sum_{j \ge 0} \sigma_j Q^{-\binom{j}{2}} z^j$: $2^k$-decimation
     holds exactly with $h = 2^k$ arguments inequivalent mod $Q^{h^2\mathbb{Z}}$;
     $G_Q$ satisfies no nontrivial scalar binary Mahler equation over
     $\mathbb{Q}(z)$ with $A_0 \ne 0$, no nontrivial scalar linear
     $Q$-difference equation over $\mathbb{Q}(z)$, and is transcendental over
     $\mathbb{C}(z)$. For any sign sequence $\sigma_m \in \{\pm 1\}$, every
     $r \times r$ coefficient Hankel $\det[\sigma_{e+i+j} Q^{-\binom{e+i+j}{2}}]$
     is nonzero with exact valuations $v_2(H) = 6 r \binom{e + r - 1}{2}$ and
     $v_3(H) = -4 \sum_{i=0}^{r-1} \binom{e + 2i}{2}$.
  5. *$5^k$-flipped nonperiodic exclusions (conditional on Väänänen–Wallisser
     1989 SATZ) and zero-import $\mathbb{Z}_2$ injection.* Flipping either
     constant reference bit solely at $j = 5^k$ ($k \ge 0$), every
     odd-denominator rational follower $u/v$ (either sign of $u$) of prefix
     $n = 5^k$ ($k \ge 1$) satisfies
     $\log_2 H \ge (3/16 - 2\alpha/25) n^2 - O(n)$ with
     $3/16 - 2\alpha/25 = 0.0607029999... > 0$; both banks are irrational.
     Unconditionally, $v_2(\xi_b - \xi_{b'}) = K_j + 10 + j$ at the first
     disagreement $j$, injecting $\{0, 1\}^{\mathbb{N}} \hookrightarrow \mathbb{Z}_2$.
  6. *General affine-block projection and iff exponential-moment balance.* On
     $d_i = d_0 + c i$, block length $r$, positive gaps
     $g_{r j + s} = u_s + k_s j + e_s^{(a)}$ with common block sum $E$ and
     positive integer weights $\omega_a$, selection-invariant collapse onto
     base $q = 3^V / 2^U$ ($V = c r^2$, $U = c r^2 + \sum k_s$) holds iff
     every prefix exponential moment
     $W_s = \sum_a \omega_a 2^{\sum_{i<s} e_i^{(a)}}$ ($0 \le s \le r$) is
     constant across allowed tuples. When balanced, the exact arity is
     $m = r + \#\{s : k_s > 0\}$ with nonzero coefficients and pairwise
     inequivalent arguments mod $q^{\mathbb{Z}}$; conditional on
     Väänänen–Wallisser (1989) SATZ, $\gamma = 1 - U/\max(\alpha V, U) < \Gamma_m$
     yields $\max_a \log_2(M_a + 1) \ge K_n^*/(1 + \theta(m, 0, \gamma) + \varepsilon) - O(1)$
     and irrationality of at least one bank per tuple.

- **(b) Perturbed expanding ramp certificates.** On blocks
  $1^{d_i} 0^{24+i} 010$ ($d_i = 64 + 2i + \epsilon_i$, $\epsilon_i \in \{0, 1\}$,
  $L_i = 91 + 3i + \epsilon_i$, $s_i = 65 + 2i + \epsilon_i$,
  $Y_{i+1} = a b^i c^{\epsilon_i} Y_i + q(5/4 - 3 \cdot 2^{-27-i})$) with
  opposite-sign-cone dual floor $S_N = 2^N / H_-$ of
  [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]]
  ($H_+/2 \le S_N \le H_+$):
  1. *Direct stride-$p$ polynomial ($p \le 4$, exact-$E_*$ cutoff $p = 5$,
     zero-import).* $P(X) = \prod_{k=1}^m \prod_{e=0,1}(3^{2kp} X - 2^{p(3k-e)})$
     gives $\log_2 S_N \ge D_p(x) m^2 - O_p(m)$ with
     $D_4(10) = 3.292449... > 3$ and $\max_x D_5(x) = -2.867353... < 0$; exact
     valuation $E_*$ cannot rescue this raw filter at $p \ge 5$.
  2. *Two-prime determinant for periodic depth perturbations $p \le 17$
     (binary $p \le 8$, uniform witness $x = 1/2$, zero-import).* With
     $D = h = \lceil n/2 \rceil$ on $\Delta = \det[Y_{D+pi+j}]$ ($E = 0$ on
     $q = 0$, $\delta > q$ on $q > 0$, small $n < n_0(p)$ absorbed into
     $-O_p(n)$), every nonzero nonnegative compatible pair satisfies
     $\log_2 H \ge (B_p(1/2) + z\alpha C_p(1/2) - W_p(1/2)) n^2 - O_p(n)$,
     with $M_8(1/2) = 0.0524406... > 0 > M_9(0) = -0.207083...$ at $z = 0$ and
     $M_{17}(1/2) = 0.0571947... > 1/20 > 0 > M_{18}(1/2) = -0.518996...$ at
     $z = 1$, transferring to $\log_2 S_N$ via $S_N \ge H_+/2$ and via Gauss
     rounding about $(R, R)$. Exact small-$n$ certified floors at
     $n = 2, D = h = 1$ are $(p, N, v_2, v_3, g) = (2, 488, 165, 1, 49)$,
     $(3, 593, 166, 1, 43)$, and $(4, 702, 168, 1, 38)$.
  3. *Complementary balanced pairs ($w_m = \epsilon_{2m} = 1 - \epsilon_{2m+1}$).*
     Zero-import direct degree-$4m$ filter gives
     $\log_2(H H') \ge (18 - 58\sigma) m^2 - O(m)$ ($18 - 58\sigma = 8.1443499... > 8$);
     conditional on Väänänen–Wallisser (1989) SATZ, uniformly
     $\log_2(H H') \ge K_j/16 - O(1)$ and
     $\max(\log_2 H, \log_2 H') \ge K_j/32 - O(1)$.
  4. *5-pair Thue–Morse Bézout and 512-word 9-pair gcd (zero-import).*
     $\gcd(U_m(0), U_m(1)) = 1$ for all $m$; on Thue–Morse and complement,
     $\gcd(U_0, U_3, U_6, U_9, U_{21}) = 1$ (zero-loss realization from even
     checkpoints through hop $44$); across all $512$ balanced 9-pair words,
     $\gcd_{0 \le m < 9} U_m(w_m) = 1$ for $511$ words and $= 5$ uniquely at
     $010101010$ (surcharge $\le \log_2 5$ bits).
  5. *3-hop exact representation and uniform 4-hop filter (zero-import).*
     $Y_0, Y_1, Y_2$ realize $2^{b_*}(An + Bq)$ with zero discount loss on every
     jitter word; $F = 32 c^{\epsilon_0} Y_0 - 108 c^{\epsilon_1} Y_1 + 81 c^{\epsilon_2} Y_2$
     certifies exact floor $[130, 129, 130, 130, 129, 129, 130, 129]$ bits over
     all $8$ initial triples, and $S_N = 2^{d_0 - 1}$ at hop $0$.
  6. *Metric, Kolmogorov, a.e. Sturmian, and König criterion (zero-import).*
     Independent fair jitter (or fair pair orientations) gives
     $\log_2 S_N = N/2 + O(\sqrt{N}\log(N + 2))$ a.s.;
     $\liminf K(\epsilon_{<r})/r \ge \delta \implies \liminf N^{-1}\log_2 S_N \ge \delta^2/2$;
     Lebesgue-a.e. Golden Sturmian phase obeys
     $\log_2 S_N \gg_{\varphi, \eta} N/(\log(N + 2))^{2+\eta}$; and universal
     exclusion over $\{0, 1\}^{\mathbb{N}}$ holds iff every cap-$H$ surviving
     prefix tree is finite.
  7. *Fractional-power and logarithmic near-critical plateaus (zero-import).*
     On formal `H1` tapes ([[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]])
     with $d_i = 64 + \lfloor i^\theta \rfloor$ ($0 < \theta < 1$) or
     $d_i = 64 + \lfloor \log_2(i + 1) \rfloor$ and blocks
     $1^d 0^{\lfloor\alpha(d+1)\rfloor - d - 3} 010$, $A_{c_i} \asymp i$ and
     $F = (P - 2^L) Y + I q$ yields gains $(\alpha/\theta - 1 - o(1)) r$ and
     $(\alpha - o(1)) r \log_2 r$, excluding every positive rational entrance
     (finite witnesses: `sqrt` $N = 5341$, $1320$ bits; `log` $N = 6855$,
     $3393$ bits).

The complete proof is on [the proof page](_proof.md).

## What it says

Two-prime determinantal row elimination simultaneously extracts cubic $2$-adic
and $3$-adic divisibilities from a single nonzero bank determinant, breaking
past the direct four-point Väänänen–Wallisser arity wall ($p \le 2$) to
establish **unconditional, zero-import** individual irrationality and quadratic
entrance-height floors through pair period $p \le 8$ on the paired
increasing-depth family and through period $p \le 17$ (binary-only $p \le 8$)
on the perturbed expanding ramp. Complementary-pair Väänänen–Wallisser
projections extend to nonperiodic $5^k$-flipped orientations and classify
general affine-block collapse by an exact iff condition on prefix exponential
moments $W_s$. On the perturbed ramp, checkpoint representation obstructions
are resolved completely (exact $3$-hop representation, $5$-pair Thue–Morse
Bézout, and the complete $512$-word $9$-pair gcd classification), while metric,
Kolmogorov, almost-everywhere Sturmian, and near-critical plateau results
certify escape across broad nonperiodic families.

## What it does not give

- **No individual irrationality of the specific Thue–Morse tape or its
  complement.** Clauses (a1) and (b3) exclude simultaneous rationality of a
  complementary pair, while Clause (a4) rules out scalar binary Mahler and
  linear $Q$-difference equations for $G_Q$. Individual irrationality of the
  specific Thue–Morse orientation $t$ and of $\bar t$ remains open.
- **No exclusion at period $p = 9$ (paired family) or $p = 18$ (perturbed
  ramp) from these determinant estimates.** Both thresholds are exact cutoffs
  of the proved cubic margins ($F_9(1/4) < 0$ and $M_{18}(1/2) < 0$).
- **No unconditional exclusion of arbitrary bounded adversarial jitter or
  specific unanalyzed Sturmian/PRNG phases.** Metric and a.e. Sturmian results
  hold off measure-zero exceptional sets, and the uniform $4$-hop filter
  supplies a finite constant ($129$–$130$ bits).
- **Literature standing on VW-conditional clauses.** Clauses (a1), (a2), (a5),
  (a6), and the VW part of (b3) rely on the published SATZ of
  [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989)]],
  whose corpus read status is **claims checked** (statement read clause by
  clause on printed pages 200–201; proof not read). All other clauses —
  including the period $1 \le p \le 8$ and $1 \le p \le 17$ determinant
  theorems, $G_Q$ obstructions, $512$-word gcd, $3$-hop/$4$-hop filters,
  metric/Kolmogorov/Sturmian/König bounds, and plateau exclusions — are
  100% zero-import.

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Clauses (a3), (a4), the
$\mathbb{Z}_2$ injection in (a5), the algebraic projection and iff balance
criterion in (a6), and Clauses (b1), (b2), the direct filter in (b3), (b4),
(b5), (b6), and (b7) are completely zero-import. Clauses (a1), (a2), the
$5^k$-flip bound in (a5), the Diophantine measure in (a6), and the VW measure
in (b3) consume the published SATZ of Väänänen–Wallisser (1989) at its
claims-checked library standing.

**Dependency roles.**

- [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]: supplies the
  unified ordinary hop bridge $2^{g + d'} m' = 3^d m + 2^g - 1$ (Theorem U,
  re-derived inline in two lines) governing all pair and affine-block lifts in
  Clause (a).
- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]: supplies
  the anchor-clearance characterization of formal `H1` tapes consumed by the
  near-critical plateau exclusions in Clause (b7) and the `H1` certification of
  the expanding ramp in Clause (b).
- [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]]:
  supplies the opposite-sign-cone dual height floor $S_N = 2^N / H_-$ and
  transference $H_+/2 \le S_N \le H_+$ (re-derived inline) used across Clause (b).
- [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989) SATZ]]:
  supplies the $2$-adic linear independence measure for Tschakaloff values
  $T_Q(z_\ell)$ (claims checked; proof not read) consumed in Clauses (a1),
  (a2), (a5), (a6), and (b3).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/evidence/main.py
```

Default (full) mode runs all exact integer, `Fraction`, and 256-bit `flint.arb`
checks across Clauses (a) and (b) — including all period $1 \le p \le 9$ and
$1 \le p \le 18$ margins and cylinders, the $512$-word $9$-pair gcd sweep,
exact $36{,}096$-bit popcount cone reduction and $3$/$5$/$9$-pair traces, the
$8$-triple $4$-hop filter, plateau witnesses, and all six hostile cycle
controls (`-5`, `-17`, `23/5`, `187/5`, `3811/29`, and `L13737`) — in under
ten seconds. Pass `--quick` for a reduced-range check in under two seconds.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Extend two-prime bank determinant exclusions past period $8$ (paired
      family) and period $17$ (perturbed ramp), and resolve individual
      irrationality of the Thue–Morse orientation $t$ and its complement
      $\bar t$ toward [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
- [ ] Verify the proof of the imported Väänänen–Wallisser (1989) SATZ in
      `library/vaananen_wallisser_1989_tschakaloff_independence/` to raise its
      read status from claims checked to proof verified.
