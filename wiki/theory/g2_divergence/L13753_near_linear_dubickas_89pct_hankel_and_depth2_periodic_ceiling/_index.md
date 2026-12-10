---
name: theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling
desc: |
  Master Hankel certificate, 89.27%... free-digit fixed-suffix exclusion
  (9/8 and 3^k/2^ell), near-linear 9/8 window [N, N exp(O(log* log N))]
  with improved margin, bounded-bank regular cycles with
  q > 2^37(J_prim - 1)/246 (L13737: q > 2^98) and L611 ESS bound; depth-2
  periodic-stretch ceiling (2 - 3 log_3 2 + o(1)) N via Evertse Thm 2,
  70.95%... macro floor, Subspace H^(-2) wall, aligned L10265 exhaustion,
  and VW moving-window quadratic defect exclusion.
tags: []
sources:
  - "J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Mathematica 53 (1984), no. 2, 225-244, Theorem 2 (p. 228; read with C > 0); carded on library/evertse_1984_sums_of_s_units/theorem_2"
  - "J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Annals of Mathematics 155 (2002), 807-836, Theorem 1.1; carded on library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1"
  - "K. Väänänen and R. Wallisser, Zu einem Satz von Skolem über lineare Unabhängigkeit von Werten gewisser Thetareihen, Manuscripta Mathematica 65 (1989), no. 2, 199-212, SATZ (pp. 200-201); carded on library/vaananen_wallisser_1989_tschakaloff_independence/satz"
id: L13753
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on positive
  odd-denominator rationals q^(-1) N (odd q >= 1, numerators u_t = q x_t).
  Put lam = 9/8, r = 8/9, P(x) = prod_(j >= 0) (1 - x^(2^j)),
  B_D = (9 - P(r))/144 = 0.062469253571215..., and for shortcut odd-run
  depth cap D >= 2 write p_D = D/(D + 1), U_D = p_D log_2 3, g_D = U_D - 1,
  p_* = log_3 2, U_inf = log_2 3, g_inf = log_2(3/2), and (F) for the
  reciprocal-mass condition sum_(j >= 0, w_j = 1) 1/x_j < inf.
  (a) MASTER HANKEL CERTIFICATE, 89.27%... FIXED-SUFFIX EXCLUSION,
  NEAR-LINEAR 9/8 EXCEEDANCE WINDOW, AND BOUNDED-BANK REGULAR CYCLES:
  (a1) Master finite Hankel determinant exclusion certificate (zero-import):
  let Q, L in Z_(>0) with gcd(Q, L) = 1, L > Q >= 2, alpha = L/Q,
  C in Z \ {0} with gcd(C, Q) = 1, B >= 1, E >= 0, and 2 <= D <= T. Suppose
  integers H_0, ..., H_(2 T) (H_0 != 0) satisfy Q H_(i+1) = L H_i + C b_i
  (|b_i| <= B) and H_i = Z alpha^i + E_i (1 <= Z <= X, |E_i| <= E). Applying
  either the identity (kappa = 1) or lag-p column differencing x_j -> x_j - x_(j-p)
  for j >= p (kappa = 2), let W >= 1 bound the Euclidean norm of every
  resulting row of width <= T in A_d = det(H_(i+j))_(0 <= i, j < d) and
  U = (b_(i+j))_(0 <= i <= T - 2, 0 <= j <= d), and set R = kappa D W^(D-1)
  (for kappa = 1, W_d = B sqrt(d) in gate (i) and R = D (B sqrt(D))^(D-1)
  also suffice). No such sequence exists if all four strict inequalities hold:
      (i)   kappa sqrt(d) (X + E) (alpha W / Q)^(d - 1) < 1   (D <= d <= T),
      (ii)  B R < Q^(T - 1),
      (iii) (X + E) alpha^(D - 1) R < Q^(T - 1),
      (iv)  alpha^(T - 1) > E R Q^(D - 1).
  (a2) Fixed-suffix Hankel exclusion and 89.27%... free-digit threshold
  (zero-import): let P = 3^k > q_0 = 2^ell, L = P^M, Q = q_0^M, for a fixed
  alphabet of literal shortcut macros of length ell and odd count k with
  q_0 y' = P y + c(e) (0 <= c(e) <= c_max; for {110, 101}, y = (X + 5)/2
  with c(e) in {0, 1}). For length-M blocks sharing a fixed suffix v of
  length a (or any cyclic contiguous interval after shifting by <= 1 block),
  the lift c_(u v) = P^a c_u + t (t = q_0^(M - a) c_v), H = (L - Q) y + t,
  C = (L - Q) P^a (odd), b = c_u (scaled by fixed odd denominator q_*) has
  per-row factor alpha B / Q asymp P^(2 M - a) / q_0^(2 M), giving fixed
  threshold tau_H(k, ell) = 2(1 - ell/(k log_2 3)) and free-digit ceiling
  1 - tau_H(k, ell) = 2 ell/(k log_2 3) - 1: for (2, 3) (9/8),
  tau_H = 0.107210739285627..., 1 - tau_H = 0.892789260714372...; for (3, 4),
  1 - tau_H = 0.682479342857219...; for (5, 7),
  1 - tau_H = 0.766603310000080.... Whenever a/M >= tau_H + eta (eta > 0),
  0 < gamma < eta log_2 P, K log_2 N <= M = O(log N) (K > 2/gamma),
  D = 4 + ceil(8(s + 1)/(gamma M)), and T = A D <= 2^(gamma M / 2)
  (A >= 6, (P/q_0)^(A - 1) > q_0^4), (a1) excludes every fixed odd-denominator
  positive follower across 2 T M = O_(eta, P, q_0)(N) macro digits. The same
  test extends to any odd divisor g | (c_w - t), whereas last-bit flips and
  alternating fixed/free masks refute deducing a divisor from fixed-digit
  count alone.
  (a3) Near-linear 9/8 exceedance window, improved margin, and symbolic
  fixed-radius obstruction (zero-import): on 2 T aligned m-blocks built from
  <= h + 1 pieces each periodic of period dividing p, lag-p differencing
  obeys W^2 <= p + 4 h p, and (a1) excludes the window for m >= 16, s >= 4 m,
  D = ceil(s/m) + 3, T = 64 D whenever (1 + 4 h) p <= 2^(2 m) (eliminating
  the T <= 2^(2 m) cutoff). For fixed theta > 0: (1) taking M the least
  power of 2 with 2^M >= 1024 N and g = g(N) = O(log* log N) counting
  milestone jumps m -> min(2^m, M) from 16, under N >= 2^16,
  16 theta lam^N >= 4, 16 theta <= lam^N, 4 M <= N, and
  64(ceil(3 N * 300^g / M) + 2) <= 2^(2 M), some integer
  i in [N, 1000 * 300^g (3 N + 100 M)] = [N, N exp(O(log* log N))] obeys
  ||theta lam^i|| > B_D + (P(r)/288) r^(3 M) (giving >>_theta
  log X / (1 + log* log X) exceedances in [1, X]); (2) taking N > 2^36 and M
  the least power of 2 with 2^(9 M) >= N^2 (forcing both M >= 16 and the
  strict inequality M < (4/9) log_2 N), under 16 theta lam^N >= 4,
  16 theta <= lam^N, 4 M <= N, and log_2 T <= 5 M
  (s <= 3 N * 300^g, D = 4 + ceil(8(s + 1)/M), T = 64 D), some integer
  i in [N, 3000 * 300^g (3 N + 100 M)] obeys
      ||theta lam^i|| > B_D + (P(r)/288) N^(-(4/3) log_2(9/8)).
  Conversely, for infinite sign tapes a in {+1, -1}^N with
  F_i(x) = a_i sum_(j >= 0) a_(i+j) x^j and e_i = a_i(9 - F_i(r))/144, every
  concatenation in {+-, -+}^inf has F_(2 i)(r) >= -47/153,
  F_(2 i + 1)(r) >= 9/17, and |e_i| <= 89/1377 = 0.064633260711692... < 7/100
  < 1/8 < 1/2 (so 9 e_i - 8 e_(i+1) = d_(i+1) - d_i with d_i = 1_(a_i = -1)
  holds even when F_i(r) < 0 and |e_i| > 1/16); for every B > B_D, some
  dyadic m admits all arbitrary sign choices on Thue-Morse m-blocks within
  symbolic radius B, and +---, +--+--, +--+-+- occur in finite power windows
  at each radius 7/100, 8/100, 9/100, 10/100.
  (a4) Bounded-bank regular finite-prime counterexamples, denominator bound,
  and variable-depth ESS bound: (1) (zero-import) for every m_* > 1 coprime
  to 6, there exist arbitrarily long primitive positive rational T-cycles
  with every anchor of depth 64, every anchor bank m_i in (10, 256) with
  3^64 m_i == 1 (mod 2^37) (hence m_i == 1 mod 256), every exit clearance
  192 - 2 g_i in {116, 118} (all anchors pd), every p^a || m_* dividing the
  primitive conductor 2^n - 3^K to at least valuation a, and every p | m_*
  not dividing the reduced denominator q; (2) (zero-import) every primitive
  positive rational T-cycle of reduced odd denominator q with J_prim anchors
  all of depth 64, all anchor banks m_i in (10, 256), and all exit gaps
  g_i >= 37 (clearance <= 118) satisfies q > 2^37 (J_prim - 1)/246;
  (3) (consumes L13737) on the L13737(a1) cycle (J = 2^70,
  S = ceil(64 log_2(3/2) * 2^70) + 1 == 2 mod 8), gcd(J, S) = 2 gives
  J_prim = 2^69 exactly and hence q > 2^98; (4) (consumes L611 / Evertse-
  Schlickewei-Schmidt 2002 Theorem 1.1) for any primitive positive rational
  T-cycle of odd denominator q in which every maximal odd-run anchor (depths
  d_i >= 1, gaps g_i >= 1) has bank m_i in (10, 256),
  J_prim <= exp(4 * 18^9)(246 q - 1)^2 < exp(4 * 18^9)(246 q)^2.
  (b) DEPTH-2 GLOBAL PERIODIC-STRETCH CEILING, DENSITY CENSUS, MOVING-WINDOW
  QUADRATIC DEFECT EXCLUSION, AND ALIGNED L10265 / TWO-PLACE BOUNDS:
  (b1) Fixed-q bounded-depth (F), unbounded formal tail, and direct Subspace
  H^(-2) wall (zero-import): every divergent positive fixed odd-denominator
  orbit of odd-run depth <= D obeys (F). The formal depth-2 word
  prod_(j >= 1) (110)^(12 j) 0^j has expansion rate
  rho = log_2((9/8)^12 / 2)/37 = 0.028083784251560... > 0 yet scaled real
  tail R_t = P_t(theta - A_t) >= 5/9 + (8/9) 2^j -> inf at the last 110 of
  stage j. For an ordinary orbit X = 2^t x_t, Y = 3^(k_t), the 6-place
  product of X - theta Y, Y at infinity and coordinate forms at 2, 3 equals
  2^(-v_2(x_t)) R_t = R_(t + v_2(x_t)) >= 1, giving normalized product
  >= H(X, Y)^(-2) against the H^(-2 - eps) threshold of Evertse-Ferretti
  (2013) Theorem 3.1.
  (b2) Evertse window theorem and global periodic-stretch ceiling (uses
  Evertse 1984 Theorem 2 at S = {inf, 2, 3}, T = {2}, read with constant
  c_(eps, h) > 0, claims checked / proof not verified / ineffective; clauses
  (1) and (3) are L683-free; clause (2) consumes L683): (1) Fix C > 1,
  M_pieces >= 1, a positive odd-denominator orbit x_t = u_t/q with
  x_t -> inf satisfying (F), and any sequence d_N = o(N) with
  3^(d_N) / min_(N <= t <= floor(C N)) x_t -> 0. Uniformly over all
  partitions of [N, floor(C N)) (length L) into <= M_pieces pieces each
  either an unrestricted word W (total length B) or a power G^m with
  |G| <= d_N, L <= log_2 u_N + U B + o(N) as N -> inf, where U = U_D if all
  unrestricted pieces have depth <= D (D >= 2) and U = U_inf otherwise;
  hence log_2 u_N <= g N + O(1) implies liminf B/L >= max{0, (1 - g/(C - 1))/U}.
  At C = 2, on any globally depth-2 divergent fixed odd-denominator orbit
  (L683-free via (b1)), B/L >= 3 log_3 2 - 1 = 0.892789260714372..., so any
  fixed number of periodic stretches cover at most
  (2 - 3 log_3 2 + o(1)) N = (0.107210739285627... + o(1)) N of [N, 2 N);
  moreover for every C > 1 + g_D the defective-macro count in [N, C N) tends
  to inf and #{defects <= N}/log N -> inf. (2) (consumes L683 to supply (F))
  At C = 2 on any divergent ordinary integer orbit, B/L >= 3 log_3 2 - 3/2
  = 0.392789260714372... if depth <= 2 inside [N, 2 N), and
  B/L >= 2 log_3 2 - 1 = 0.261859507142914... without any depth cap.
  (3) (L683-free) If log_2 u_N / N -> 0 along a subsequence then g = 0
  applies there; if log x_t = o(t) along the orbit then every o(N)-root
  periodic stretch has length o(N). Using centered
  Y = (3^D - 2^(D+1)) u + (3^D - 2^D) q (nonnegative macro corrections
  b_a = 2^a 3^D - 2^D 3^a >= 0, b_D = 0), Evertse Theorem 2 applies directly
  to finite paths of G = 1^D 0 powers separated by fixedly many depth-D
  groups without (F).
  (b3) Depth-D density census and positive rational cycle deficit ceiling
  (zero-import): depth-<= D binary words of length n with k ones (z = n - k
  zeros) have count [y^k](1 + y + ... + y^D)^(z + 1) and complete-macro
  slack D z - k = sum_(a=0)^D (D - a) m_a = (D + 1) n (p_D - k/n). At D = 2
  (counts a, b, c of 0, 10, 110), (a + b)/n <= 2 - 3 p
  (<= 0.107210739285627... at p = p_*) and the sharp perfect-macro fraction
  per zero is c/z >= (2 p - 1)/(1 - p) (sharp floor
  (2 log_3 2 - 1)/(1 - log_3 2) = 0.709511291351454... at p = p_*, equality
  when a = 0). For every D >= 2, any universal positive odd-denominator
  deficit floor delta_D <= p_D - k/n obeys 0 <= delta_D <= p_D - log_3 2,
  with upper endpoint sharp on positive rational cycles (110)^(k-z)(10)^(2z-k)
  (k = floor(n log_3 2)); at D = 1 the sharp all-positive floor is 0.
  (b4) Moving-window Vaananen-Wallisser quadratic defect exclusion (uses
  Vaananen-Wallisser 1989 SATZ pp. 200-201, claims checked / proof not read;
  effective constant Lambda not computed here): for fixed D >= 2,
  0 <= a < D (admitting contracting minority blocks B = 1^a 0 beyond
  L13593's expanding pairs), h >= 0, g >= 1, G = 1^D 0, R = 2^(D+1)/3^D,
  V = 2^(a+1)/3^a, Q = R^(-g), and Y = (3^D - 2^(D+1)) u + (3^D - 2^D) q,
  the ramp G^(h + g j) B (j >= 0) has unique 2-adic seed
  Y_* = -q (b_a / 3^a) R^h f_Q(V R^h). With gamma_D = 1 - (D + 1)/(D log_2 3)
  < 3/8 < (3 - sqrt(5))/2 and mu_D = 1 + (1 + sqrt(5))/(2 - gamma_D(3 + sqrt(5))),
  every L-bit matching prefix from (u, q) satisfies
      L <= (mu_D + eps) log_2 max(u, q) + O_(D, a, h, g, eps)(1)
  for every eps > 0; on any globally depth-2 positive fixed-denominator
  orbit (mu_2 = 2.882180476090808..., g_2 = 0.056641667147437...,
  mu_2 g_2 = 0.163251507185578... in (0.16, 0.17)), arbitrarily late
  matching windows of length (mu_2 g_2 + eta) N are excluded for every
  eta > 0.
  (b5) Aligned L10265 depth-2 exhaustion and two-place match bound
  (zero-import): in {110, 101}^inf, 101110 contains 111, so every depth-<= 2
  concatenation is eventually constant (110^inf or 101^inf, negative fixed
  points -5, -7), excluding all positive odd-denominator rationals. Distinct
  cuts i, j of a divergent positive odd-denominator orbit sharing a past
  word of weight k and future of length m obey 2^m 3^k <= |u_i - u_j|,
  sharp on finite lifts differing by 2^(l + m).
  [map: shortcut T on positive odd-denominator rationals]
status: proved
tier: 0
depends_on:
  - L611
  - L683
  - L13737
created: 2026-12-10T01:25:00Z
updated: 2026-12-10T01:25:00Z
---

# theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_proof|_proof]]: Complete self-contained proof of L13753: master Hankel certificate, 89.27%... fixed-suffix exclusion, inlined rounding/desubstitution/pairing for the near-linear 9/8 window and improved margin, bounded-bank regular cycles with denominator bound (L13737: q > 2^98) and L611 ESS bound, Evertse Thm 2 depth-2 periodic-stretch ceiling, depth-D census, VW moving-window quadratic defect exclusion, and aligned L10265 / two-place bounds.

[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb and exact integer/Fraction verification for L13753 covering Hankel gates (dense, sparse, hand, improved-margin), 20,480 suffix identities, 3,640 pairing-parity words, symbolic radius 89/1377 and 12 finite witnesses, bounded-bank regular control (m_* = 5, J = 20^20), L13737 J_prim = 2^69 and q > 2^98, depth-D census, centered macros, quadratic ramp 2-adic series, Evertse expansions, and hostile controls.

***

**Establishes the master finite Hankel exclusion certificate, the
$1 - \tau_H = 6/\log_2 9 - 1 = 0.892789260714372...$ ($89.27\%...$) free-digit
fixed-suffix exclusion for $9/8$ (and general $3^k/2^\ell$), the near-linear
$9/8$ centered-power exceedance window $[N, N\exp(O(\log^*\!\log N))]$ with
improved effective margin $B_D + \frac{P(8/9)}{288} N^{-(4/3)\log_2(9/8)}$,
and bounded-bank regular finite-prime counterexamples with
$q > 2^{37}(J_{\mathrm{prim}} - 1)/246$ ($q > 2^{98}$ on `L13737`) and the
variable-depth `L611` bound; together with the global depth-$2$
periodic-stretch coverage ceiling $(2 - 3\log_3 2 + o(1)) N$
($10.72\%...$) via Evertse's Theorem 2, the sharp $70.95\%...$ depth-$2$
perfect-macro floor, the direct Subspace Theorem $H^{-2}$ wall, aligned
`L10265` exhaustion, and the Väänänen–Wallisser moving-window quadratic defect
exclusion.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3 x + 1)/2$ ($x$ odd) on
positive odd-denominator rationals $q^{-1}\mathbb{N}$ (odd $q \ge 1$,
numerators $u_t = q x_t$). Set $\lambda := 9/8$, $r := 8/9$,
$P(x) := \prod_{j \ge 0} (1 - x^{2^j})$,
$B_D := (9 - P(r))/144 = 0.062469253571215...$, and for shortcut odd-run depth
cap $D \ge 2$ put $p_D := D/(D + 1)$, $U_D := p_D \log_2 3$, $g_D := U_D - 1$,
$p_* := \log_3 2 = 0.630929753571457...$, $U_\infty := \log_2 3$,
$g_\infty := \log_2(3/2)$, and let `(F)` denote
$\sum_{j \ge 0,\, w_j = 1} 1/x_j < \infty$.

- **(a) Master Hankel certificate, $89.27\%...$ fixed-suffix exclusion, near-linear $9/8$ window, and bounded-bank regular cycles.**
  1. *(Master finite Hankel certificate, zero-import)* Let $Q, L \in \mathbb{Z}_{>0}$
     with $\gcd(Q, L) = 1$, $L > Q \ge 2$, $\alpha = L/Q$, $C \in \mathbb{Z} \setminus \{0\}$
     with $\gcd(C, Q) = 1$, $B \ge 1$, $E \ge 0$, and $2 \le D \le T$. Suppose
     integers $H_0, \dots, H_{2 T}$ ($H_0 \neq 0$) satisfy
     $Q H_{i+1} = L H_i + C b_i$ ($|b_i| \le B$) and $H_i = Z \alpha^i + E_i$
     ($1 \le Z \le X$, $|E_i| \le E$). Under either identity columns ($\kappa = 1$)
     or lag-$p$ column differencing $x_j \mapsto x_j - x_{j - p}$ for $j \ge p$
     ($\kappa = 2$), let $W \ge 1$ bound the Euclidean norm of every resulting
     row of width $\le T$ in $A_d = \det(H_{i+j})_{0 \le i, j < d}$ and
     $U = (b_{i+j})_{0 \le i \le T - 2,\, 0 \le j \le d}$, and set
     $\mathcal{R} := \kappa D W^{D - 1}$ (for $\kappa = 1$, $W_d = B\sqrt{d}$
     in (i) and $\mathcal{R} = D(B\sqrt{D})^{D - 1}$ also suffice). No such
     sequence exists if all four strict gates hold:
     (i) $\kappa \sqrt{d}(X + E)(\alpha W / Q)^{d - 1} < 1$ ($D \le d \le T$);
     (ii) $B \mathcal{R} < Q^{T - 1}$;
     (iii) $(X + E)\alpha^{D - 1} \mathcal{R} < Q^{T - 1}$;
     (iv) $\alpha^{T - 1} > E \mathcal{R} Q^{D - 1}$.
  2. *(Fixed-suffix Hankel exclusion, zero-import)* Let $P = 3^k > q_0 = 2^\ell$,
     $L = P^M$, $Q = q_0^M$, for a fixed alphabet of literal shortcut macros of
     length $\ell$ and odd count $k$ with $q_0 y' = P y + c(e)$
     ($0 \le c(e) \le c_{\max}$; for $\{110, 101\}$, $y = (X + 5)/2$ with
     $c(e) \in \{0, 1\}$). For length-$M$ blocks sharing a fixed suffix $v$ of
     length $a$ (or a common cyclic contiguous interval after shifting by at
     most one block), the lift $c_{u v} = P^a c_u + t$ ($t = q_0^{M - a} c_v$),
     $H = (L - Q) y + t$, $C = (L - Q) P^a$ (odd), $b = c_u$ (scaled by fixed
     odd $q_*$) has per-row factor $\alpha B / Q \asymp P^{2 M - a}/q_0^{2 M}$,
     giving fixed-suffix threshold $\tau_H(k, \ell) = 2(1 - \ell/(k\log_2 3))$
     and free-digit ceiling $1 - \tau_H(k, \ell) = 2\ell/(k\log_2 3) - 1$:
     for $(2, 3)$ ($9/8$), $\tau_H = 0.107210739285627...$ and
     $1 - \tau_H = 0.892789260714372...$; for $(3, 4)$,
     $1 - \tau_H = 0.682479342857219...$; for $(5, 7)$,
     $1 - \tau_H = 0.766603310000080...$. Whenever $a/M \ge \tau_H + \eta$
     ($\eta > 0$), $0 < \gamma < \eta \log_2 P$,
     $K \log_2 N \le M = O(\log N)$ ($K > 2/\gamma$),
     $D = 4 + \lceil 8(s + 1)/(\gamma M) \rceil$, and
     $T = A D \le 2^{\gamma M / 2}$ ($A \ge 6$, $(P/q_0)^{A - 1} > q_0^4$),
     (a1) excludes every fixed odd-denominator positive follower across
     $2 T M = O_{\eta, P, q_0}(N)$ macro digits. The same certificate applies
     to any odd divisor $g \mid (c_w - t)$, whereas last-bit flips and
     alternating fixed/free masks refute deducing a universal factor $3$ from
     fixed-digit count alone.
  3. *(Near-linear $9/8$ exceedance window, improved margin, and symbolic fixed-radius obstruction, zero-import)*
     On $2 T$ aligned $m$-blocks built from $\le h + 1$ pieces each periodic of
     period dividing $p$, lag-$p$ differencing satisfies $W^2 \le p + 4 h p$,
     and (a1) excludes the window for $m \ge 16$, $s \ge 4 m$,
     $D = \lceil s/m \rceil + 3$, $T = 64 D$ whenever $(1 + 4 h) p \le 2^{2 m}$
     (removing the $T \le 2^{2 m}$ cutoff). For fixed $\theta > 0$:
     (1) taking $M$ the least power of $2$ with $2^M \ge 1024 N$ and
     $g = g(N) = O(\log^*\!\log N)$ counting milestone jumps
     $m \mapsto \min(2^m, M)$ from $16$, under $N \ge 2^{16}$,
     $16\theta\lambda^N \ge 4$, $16\theta \le \lambda^N$, $4 M \le N$, and
     $64(\lceil 3 N \cdot 300^g / M \rceil + 2) \le 2^{2 M}$, some integer
     $i \in [N, 1000 \cdot 300^g (3 N + 100 M)] = [N, N\exp(O(\log^*\!\log N))]$
     satisfies $\|\theta\lambda^i\| > B_D + \frac{P(r)}{288} r^{3 M}$
     (yielding $\gg_\theta \frac{\log X}{1 + \log^*\!\log X}$ exceedances in
     $[1, X]$);
     (2) taking $N > 2^{36}$ and $M$ the least power of $2$ with
     $2^{9 M} \ge N^2$ (forcing both $M \ge 16$ and the strict inequality
     $M < (4/9)\log_2 N$), under $16\theta\lambda^N \ge 4$,
     $16\theta \le \lambda^N$, $4 M \le N$, and $\log_2 T \le 5 M$
     ($s \le 3 N \cdot 300^g$, $D = 4 + \lceil 8(s + 1)/M \rceil$, $T = 64 D$),
     some integer $i \in [N, 3000 \cdot 300^g (3 N + 100 M)]$ satisfies
     $\|\theta\lambda^i\| > B_D + \frac{P(r)}{288} N^{-(4/3)\log_2(9/8)}$.
     Conversely, for infinite sign tapes $a \in \{+1, -1\}^{\mathbb{N}}$ with
     $F_i(x) = a_i \sum_{j \ge 0} a_{i + j} x^j$ and
     $e_i = a_i(9 - F_i(r))/144$, every concatenation in $\{+-, -+\}^\infty$
     obeys $F_{2 i}(r) \ge -47/153$, $F_{2 i + 1}(r) \ge 9/17$, and
     $|e_i| \le 89/1377 = 0.064633260711692... < 7/100 < 1/8 < 1/2$ (so
     $9 e_i - 8 e_{i + 1} = d_{i + 1} - d_i$ with $d_i = \mathbf{1}_{a_i = -1}$
     holds even where $F_i(r) < 0$ and $|e_i| > 1/16$); for every $B > B_D$,
     some dyadic $m$ admits all arbitrary sign choices on Thue–Morse $m$-blocks
     inside symbolic radius $B$, and $+---, +--+--, +--+-+-$ occur in finite
     power windows at each radius $7/100, 8/100, 9/100, 10/100$.
  4. *(Bounded-bank regular finite-prime counterexamples, denominator lower bound, and variable-depth ESS bound)*
     (1) *(Zero-import)* For every integer $m_* > 1$ coprime to $6$, there
     exist arbitrarily long primitive positive rational $T$-cycles with every
     anchor of depth $64$, every anchor bank $m_i \in (10, 256)$ with
     $3^{64} m_i \equiv 1 \pmod{2^{37}}$ (hence $m_i \equiv 1 \pmod{256}$),
     every exit clearance $192 - 2 g_i \in \{116, 118\}$ (all anchors pd),
     every $p^a \parallel m_*$ dividing the primitive conductor $2^n - 3^K$ to
     at least valuation $a$, and every $p \mid m_*$ regular (not dividing the
     reduced denominator $q$).
     (2) *(Zero-import)* Every primitive positive rational $T$-cycle of reduced
     odd denominator $q$ with $J_{\mathrm{prim}}$ anchors all of depth $64$,
     all anchor banks $m_i \in (10, 256)$, and all exit gaps $g_i \ge 37$
     (clearance $\le 118$) obeys $q > 2^{37}(J_{\mathrm{prim}} - 1)/246$.
     (3) *(Consumes [[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_index|L13737]])*
     On the `L13737(a1)` cycle ($J = 2^{70}$,
     $S = \lceil 64\log_2(3/2) \cdot 2^{70} \rceil + 1 \equiv 2 \pmod 8$),
     $\gcd(J, S) = 2$ gives $J_{\mathrm{prim}} = 2^{69}$ exactly and hence
     $q > 2^{98}$.
     (4) *(Consumes [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]], importing Evertse–Schlickewei–Schmidt 2002 Theorem 1.1)*
     For any primitive positive rational $T$-cycle of odd denominator $q$ in
     which every maximal odd-run anchor (variable depths $d_i \ge 1$, gaps
     $g_i \ge 1$) has bank $m_i \in (10, 256)$,
     $J_{\mathrm{prim}} \le \exp(4 \cdot 18^9)(246 q - 1)^2 < \exp(4 \cdot 18^9)(246 q)^2$.

- **(b) Depth-$2$ global periodic-stretch ceiling, density census, moving-window quadratic defect exclusion, and aligned `L10265` / two-place bounds.**
  1. *(Fixed-$q$ bounded-depth `(F)`, unbounded formal tail, and direct Subspace $H^{-2}$ wall, zero-import)*
     Every divergent positive fixed odd-denominator orbit of odd-run depth
     $\le D$ obeys `(F)`. The formal depth-$2$ word
     $\prod_{j \ge 1} (110)^{12 j} 0^j$ has asymptotic expansion rate
     $\rho = \log_2((9/8)^{12}/2)/37 = 0.028083784251560... > 0$ yet scaled
     real tail $R_t = P_t(\theta - A_t) \ge 5/9 + (8/9) 2^j \to \infty$ at the
     last `110` of stage $j$. For an ordinary orbit $X = 2^t x_t$,
     $Y = 3^{k_t}$, the $6$-place product of $X - \theta Y, Y$ at $\infty$ and
     coordinate forms at $2, 3$ equals $2^{-v_2(x_t)} R_t = R_{t + v_2(x_t)} \ge 1$,
     giving normalized product $\ge H(X, Y)^{-2}$ against the $H^{-2 - \varepsilon}$
     requirement of Evertse–Ferretti (2013) Theorem 3.1.
  2. *(Evertse window theorem and global periodic-stretch ceiling — consumes Evertse 1984 Theorem 2 read with $C > 0$, claims checked / proof not verified / ineffective; clauses (1) and (3) are `L683`-free; clause (2) consumes [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]])*
     (1) Fix $C > 1$, $M_{\mathrm{pieces}} \ge 1$, a positive odd-denominator
     orbit $x_t = u_t/q$ with $x_t \to \infty$ satisfying `(F)`, and any
     sequence $d_N = o(N)$ with
     $3^{d_N}/\min_{N \le t \le \lfloor C N \rfloor} x_t \to 0$. Uniformly over
     all partitions of $[N, \lfloor C N \rfloor)$ (length $L$) into at most
     $M_{\mathrm{pieces}}$ pieces each either an unrestricted word $W$ (total
     unrestricted length $B$) or an exact power $G^m$ with $|G| \le d_N$,
     $L \le \log_2 u_N + U B + o(N)$ as $N \to \infty$, where $U = U_D$ if all
     unrestricted pieces have depth $\le D$ ($D \ge 2$) and $U = U_\infty$
     otherwise; hence $\log_2 u_N \le g N + O(1)$ gives
     $\liminf B/L \ge \max\{0, (1 - g/(C - 1))/U\}$. At $C = 2$ on any globally
     depth-$2$ divergent fixed odd-denominator orbit (`L683`-free via (b1)),
     $B/L \ge 3\log_3 2 - 1 = 0.892789260714372...$, so any fixed number of
     periodic stretches cover at most
     $(2 - 3\log_3 2 + o(1)) N = (0.107210739285627... + o(1)) N$ of
     $[N, 2 N)$; for every $C > 1 + g_D$, the defective-macro count in
     $[N, C N)$ tends to $\infty$ and $\#\{\text{defects} \le N\}/\log N \to \infty$.
     (2) *(Consumes `L683`)* At $C = 2$ on any divergent ordinary integer
     orbit, $B/L \ge 3\log_3 2 - 3/2 = 0.392789260714372...$ if depth $\le 2$
     inside $[N, 2 N)$, and $B/L \ge 2\log_3 2 - 1 = 0.261859507142914...$
     without any depth cap.
     (3) *(`L683`-free)* If $\log_2 u_N / N \to 0$ along a subsequence then
     $g = 0$ applies there; if $\log x_t = o(t)$ along the whole orbit then
     every $o(N)$-root periodic stretch has length $o(N)$. Using centered
     $Y = (3^D - 2^{D+1}) u + (3^D - 2^D) q$ (nonnegative macro corrections
     $b_a = 2^a 3^D - 2^D 3^a \ge 0$, $b_D = 0$), Evertse Theorem 2 applies
     directly to finite paths of $G = 1^D 0$ powers separated by fixedly many
     depth-$D$ groups without `(F)`.
  3. *(Depth-$D$ density census and positive rational cycle deficit ceiling, zero-import)*
     Depth-$\le D$ binary words of length $n$ with $k$ ones ($z = n - k$ zeros)
     have count $[y^k](1 + y + \dots + y^D)^{z + 1}$ and complete-macro slack
     $D z - k = \sum_{a = 0}^D (D - a) m_a = (D + 1) n (p_D - k/n)$. At $D = 2$
     (counts $a, b, c$ of $0, 10, 110$), $(a + b)/n \le 2 - 3 p$
     ($\le 0.107210739285627...$ at $p = p_*$) and the sharp perfect-macro
     fraction per zero is $c/z \ge (2 p - 1)/(1 - p)$ (sharp floor
     $(2\log_3 2 - 1)/(1 - \log_3 2) = 0.709511291351454...$ at $p = p_*$,
     equality when $a = 0$). For every $D \ge 2$, any universal positive
     odd-denominator deficit floor $\delta_D \le p_D - k/n$ satisfies
     $0 \le \delta_D \le p_D - \log_3 2$, with upper endpoint sharp on positive
     rational cycles $(110)^{k - z}(10)^{2 z - k}$ ($k = \lfloor n\log_3 2 \rfloor$);
     at $D = 1$ the sharp all-positive floor is $0$.
  4. *(Moving-window Väänänen–Wallisser quadratic defect exclusion — consumes Väänänen–Wallisser 1989 SATZ pp. 200–201, claims checked / proof not read; constant $\Lambda$ effective in principle but not computed here)*
     For fixed $D \ge 2$, $0 \le a < D$ (admitting contracting minority blocks
     $B = 1^a 0$, extending `L13593`'s expanding-pair scope), $h \ge 0$,
     $g \ge 1$, $G = 1^D 0$, $R = 2^{D+1}/3^D$, $V = 2^{a+1}/3^a$, $Q = R^{-g}$,
     and $Y = (3^D - 2^{D+1}) u + (3^D - 2^D) q$, the ramp $G^{h + g j} B$
     ($j \ge 0$) has unique $2$-adic seed $Y_* = -q(b_a/3^a) R^h f_Q(V R^h)$.
     With $\gamma_D = 1 - \frac{D + 1}{D\log_2 3} < 3/8 < (3 - \sqrt{5})/2$ and
     $\mu_D = 1 + \frac{1 + \sqrt{5}}{2 - \gamma_D(3 + \sqrt{5})}$, every
     $L$-bit matching prefix from $(u, q)$ satisfies
     $L \le (\mu_D + \varepsilon)\log_2 \max(u, q) + O_{D, a, h, g, \varepsilon}(1)$
     for every $\varepsilon > 0$. On any globally depth-$2$ positive
     fixed-denominator orbit ($\mu_2 = 2.882180476090808...$,
     $g_2 = 0.056641667147437...$,
     $\mu_2 g_2 = 0.163251507185578... \in (0.16, 0.17)$), arbitrarily late
     matching windows of length $(\mu_2 g_2 + \eta) N$ are excluded for every
     $\eta > 0$.
  5. *(Aligned `L10265` depth-$2$ exhaustion and two-place match bound, zero-import)*
     In $\{110, 101\}^\infty$, $101110$ contains `111`, so every depth-$\le 2$
     concatenation is eventually constant ($110^\infty$ or $101^\infty$,
     negative fixed points $-5, -7$), excluding every positive odd-denominator
     rational. Distinct cuts $i, j$ of a divergent positive odd-denominator
     orbit sharing a past word of weight $k$ and future of length $m$ obey
     $2^m 3^k \le |u_i - u_j|$, sharp on finite lifts differing by $2^{l + m}$.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) supplies a unified finite Hankel determinant engine that delivers
three quantitative results and one finite-prime obstruction:

- On fixed-suffix macro alphabets for $9/8$ (and general $3^k/2^\ell$),
  accounting for the top-row growth factor $\alpha^{d-1}$ pins the Hankel
  threshold at $\tau_H = 2(1 - \ell/(k\log_2 3))$, closing $89.27\%...$ free
  digits ($1 - \tau_H = 0.892789260714372...$) for $9/8$ in linear window
  length $O(N)$, while disproving naive fixed-digit-count divisors via last-bit
  flips and alternating masks.
- Grouping desubstitution stages across doubly-exponential milestones with
  lag-$p$ column differencing removes the $T \le 2^{2 m}$ cutoff and tightens
  the effective $9/8$ Dubickas exceedance window from $O(N(\log N)^{0.223...})$
  to $[N, N\exp(O(\log^*\!\log N))]$ while simultaneously improving the
  exceedance margin to $B_D + \frac{P(8/9)}{288} N^{-(4/3)\log_2(9/8)}$ for
  $N > 2^{36}$. Conversely, the symbolic pair language $\{+-, -+\}^\infty$
  sits inside radius $89/1377 = 0.064633260711692... < 7/100$, explaining why
  local forbidden words alone cannot force a fixed excess above $B_D$.
- For bounded-bank rational clearance cycles, balanced mechanical swaps show
  that any prescribed finite set of primes coprime to $6$ can divide the
  primitive conductor while staying regular (absent from the reduced
  denominator $q$), while elementary $2^{37}$-congruence packing forces
  $q > 2^{37}(J_{\mathrm{prim}} - 1)/246$ (giving $q > 2^{98}$ on `L13737`,
  whose primitive period is $2^{69}$, catching the factor-of-$2$ redundancy in
  $J = 2^{70}$) and `L611` gives a variable-depth bound
  $J_{\mathrm{prim}} < \exp(4 \cdot 18^9)(246 q)^2$.

Clause (b) establishes global macroscopic rigidity for divergent bounded-depth
orbits:

- Evertse's Theorem 2 bounds the total length of any fixed number of arbitrary
  periodic stretches in $[N, 2 N)$ by $(2 - 3\log_3 2 + o(1)) N$
  ($10.72\%...$) on globally depth-$2$ fixed-denominator divergent orbits
  (zero-import on `L683`), with uncapped ordinary-orbit analogues consuming
  `L683` (`FLOOR`).
- Combinatorial census pins the sharp depth-$2$ perfect-macro floor at
  $70.95\%...$ and shows that positive rational cycles realize deficit
  arbitrarily close to $p_D - \log_3 2$, refuting any rational-uniform deficit
  floor strictly larger than $2/3 - \log_3 2$.
- Väänänen–Wallisser's SATZ extends quadratic-defect exclusions beyond
  `L13593`'s expanding pairs to contracting minority blocks $1^a 0$ ($a < D$)
  and yields a moving-window exclusion at length $(\mu_2 g_2 + \eta) N$
  ($\mu_2 g_2 = 0.163251507185578...$).
- Finally, the direct $6$-place Subspace Theorem hits an exact $H^{-2}$ wall,
  aligned `L10265` macro words at depth $\le 2$ are exhausted completely, and
  shared past/future cuts obey the sharp bound $2^m 3^k \le |u_i - u_j|$.

## What it does not give

- **Ineffective constants in Clauses (b2) and (b4).** Clause (b2) imports
  Evertse (1984) Theorem 2, which is ineffective and gives no explicit onset
  $N_0$; Clause (b4) imports Väänänen–Wallisser (1989) SATZ, whose constant
  $\Lambda$ is effective in principle but is not computed here.
- **No pointwise bit-density deficit floor or full `L528`/`L1206`/`L9960`
  closure.** The complementary $(3\log_3 2 - 1 - o(1)) N$ region in Clause (b2)
  consists of unrestricted intervals that may themselves contain many short
  `110` runs (not individual defects); dispersed cubic defect schedules
  $j^3$ evade both Clause (b2) and Clause (b4); and open two-block languages
  such as `L1206` ($(110)^5 10, (110)^6 10$) and general `L9960`/`L10265`
  $1/9$-arc words remain open.
- **No reduction of the $9/8$ exceedance window loss to $O(1)$.** Clause (a3)
  leaves an $\exp(O(\log^*\!\log N))$ factor and a vanishing margin above
  $B_D$ rather than reaching $1/9$.

## Standing

Proved, tier 0 (author-recorded by Plasma AI), conditional on the three
published external theorems listed below where explicitly noted. Clauses
(a1), (a2), (a3), (a4)(1)–(2), (b1), (b3), and (b5) are wholly zero-import.
Comparison-only context cites `L528`, `L1206`, `L9960`, `L9971`, `L10265`,
`L12995`, `L13499`, `L13511`, `L13592`, `L13593`, `L13595`, `L13596`,
`L13722`, and [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse–Ferretti (2013), Theorem 3.1]], none of which is consumed as a premise.

**Dependency roles.**

- [[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_index|L13737]]
  (tier 0): supplies the explicit $J = 2^{70}$, $S = \lceil 64\log_2(3/2) \cdot 2^{70} \rceil + 1$
  bounded-bank clearance cycle whose exact primitive period $J_{\mathrm{prim}} = 2^{69}$
  and denominator bound $q > 2^{98}$ are deduced in Clause (a4)(3).
- [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]]
  (tier 1): supplies the coefficient-uniform Evertse–Schlickewei–Schmidt (2002)
  Theorem 1.1 count $A(3, 3) = \exp(4 \cdot 18^9)$ (carded on
  [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1]],
  read status: claims checked, proof not verified) used in Clause (a4)(4) for
  the variable-depth cycle bound $J_{\mathrm{prim}} < \exp(4 \cdot 18^9)(246 q)^2$.
- [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
  (tier 0): supplies the reciprocal-mass convergence condition `(F)` (`FLOOR`)
  for unbounded-depth divergent ordinary integer orbits, consumed **only** in
  Clause (b2)(2) (the unbounded-depth rows). Clauses (b2)(1) and (b2)(3)
  (the `(F)`-conditional window theorem, the globally depth-$D$ fixed-denominator
  specialization including the $10.72\%...$ depth-$2$ ceiling, and the
  finite-path $G = 1^D 0$ version) do not consume `L683`.
- [[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]]
  (p. 228, read status: claims checked, proof not verified in corpus): consumed
  as published in Clause (b2) at $S = \{\infty, 2, 3\}, T = \{2\}$, read with
  its constant $c_{\varepsilon, h} > 0$ (not printed explicitly in the paper;
  ineffective, no onset computed).
- [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), SATZ]]
  (pp. 200–201, read status: claims checked on pp. 200–201, proof not read in
  corpus): consumed as published in Clause (b4) at $p = 2, l = 1, \sigma = 0$;
  constant $\Lambda$ is effective in principle but not computed here.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/evidence/main.py
```

Both default and `--quick` modes complete in under two seconds.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Close the remaining Hankel top-row gap ($\tau_H$ vs. $\tau$) for fixed
      suffixes and eliminate the $\exp(O(\log^*\!\log N))$ factor in the
      $9/8$ exceedance window.
- [ ] Replace the fixed-arity Evertse periodic-stretch cover in Clause (b2)
      with a variable-arity bound controlling individual defects (and resolve
      dispersed cubic defect schedules $j^3$) toward `L528`.
