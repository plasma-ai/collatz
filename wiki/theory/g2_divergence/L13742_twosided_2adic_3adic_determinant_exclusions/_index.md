---
name: theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions
desc: |
  Two-sided 2-adic/3-adic exclusions on positive rational followers of
  W_e = 10(110)^e 1^e 0 (e >= 4): regular T_* three-cut exclusion (gain
  14 - (27/2) log_2(27/16) = 3.809018720793...); stride determinants for
  periods p = 2, 3, 4 (kappa_p = 1.703883..., 1.175311..., 0.395110...) with
  full-support linear forms; two-cut (2^j, 2^(2^j)) and a.e./computable
  Sturmian exclusions (phase 0 open); exact cone optimum and converse.
tags: []
sources: []
id: L13742
statement: |
  Use the shortcut map on the numerator X of a positive odd-denominator
  rational u/q in lowest terms (u, q > 0, q odd): an odd bit sends X to
  (3 X + q)/2 and an even bit sends X to X/2. For integers e >= 4 set
  W_e = 10(110)^e 1^e 0, b = 27/16, r = 16/27, h = 8/3, c = 3/2,
  alpha = log_2(27/16), and beta = log_2 27 = 4 + alpha. Given a stage-depth
  sequence (e_t)_(t >= 4) with e_t >= 4, write s_t for the physical bit time at
  the start of stage t (s_4 = 0), X_t for the stage-start numerator (X_4 = u),
  and Y_t = X_t + 7 q. Every designated start s_t is depth-one present-dominated
  (3 a_(s_t + j) - 2 j <= 3 for all j >= 0) on the infinite tape prod_(t >= 4) W_(e_t),
  and consecutive stages obey Y_(t+1) = h^(-1) b^(e_t) Y_t + (13/2 - 2 c^(e_t)) q,
  equivalently 2^(l_t) X_(t+1) = a_t X_t + I_t q with l_t = 4 e_t + 3,
  a_t = 3^(3 e_t + 1), I_t = 7 a_t - 2^(3 e_t + 4) 3^(e_t) - 2^(4 e_t + 2)
  (positive, coprime to 6, 1 < I_t / a_t < 7, slope a_t / 2^(l_t) > 3), and
  one-stage inverse Y_t = (16/3)(8/9)^(e_t) q + h r^(e_t) (Y_(t+1) - (13/2) q).
  Write H = max(|u|, |q|) for source height and G = |p| + |z| for the affine
  price of an original-source row p u + z q.
  (a) REGULAR THREE-CUT EXCLUSION FOR T_* = prod_(j >= 4) W_j:
  For every integer n >= 2, set D = 3 n, L = D + 2 n + 2 = 5 n + 2,
  A = 4 n D + 6 n^2 + 4 n = 18 n^2 + 4 n, B = 3 D - 2 = 9 n - 2, and
  s = s_L - s_D. On the finite prefix prescribing stages 4, ..., L + n - 1 of
  T_*, there are explicitly constructible integer coefficients (c_0, c_1, c_2)
  on exactly the three consecutive cuts X_D, X_(D+1), X_(D+2) with modulus
  M = 2^(A + s) 3^(B - 1) such that: (i) Z_3 = c_0 X_D + c_1 X_(D+1) + c_2 X_(D+2)
  is divisible by M for every odd-denominator rational follower (and every
  driven integral numerator follower); (ii) on the formal/unit-carry intercept
  layer, both the raw numerator sum and normalized intercept sum vanish modulo
  3^(B - 1), with exact ternary coefficient valuations (0, 1 + v_3(4 D + 5), 0)
  (after dividing by 3), so every proper nonempty subsum is nonzero modulo
  3^(B - 1); and (iii) its original-source row p u + z q satisfies p > 0, z > 0
  for all sufficiently large n (and for every checked n >= 2), with quadratic
  gain lower bound
      log_2(M / G) >= (14 - (27/2) log_2(27/16)) n^2 - O(n),
      14 - (27/2) log_2(27/16) = 3.809018720793... > 0.
  Consequently no fixed positive odd-denominator rational follows T_*.
  (b) STRIDE DETERMINANT EXCLUSIONS (PERIODS 2, 3, 4) AND FULL-SUPPORT LINEAR
  FORMS:
  Fix a period p in {2, 3, 4} and a p-periodic integer sequence (eps_t) with
  e_t = t + eps_t >= 4 for all t >= 4. For n >= 2 put D = n + 4,
  m_0 = ceil(n / 2) + 1, end at the start of stage D + (p + 1)(n - 1) + m_0,
  and form D_n(u, q) = det[Y_(D + p i + j)]_(0 <= i, j < n).
  (b1) Every positive odd-denominator rational follower of this prefix satisfies
      log_2 max(u, q) >= kappa_p n^2 - O_eps(n),
      kappa_p = 1 + beta/4 + p/3 + 1/2 + beta (2 p + 1)/24
                - (alpha/2)(1 + (p + 1) + (p + 1)^2 / 3),
  with kappa_2 = 1.703883847586..., kappa_3 = 1.175311969160..., and
  kappa_4 = 0.395110923347... (whereas at p = 5 the cubic margin over x >= 1/2
  is bounded above by -0.3156661610...). The same bound holds on cofinal
  windows with uniformly bounded earlier jitter (e_t >= 4) whenever periodic
  agreement covers stages D - m_0, ..., D + (p + 1)(n - 1) + m_0 - 1; hence no
  fixed positive odd-denominator rational follows the infinite periodic tape.
  (b2) Take an integer anchor d -> infinity with d^2 = o(n) and any
  4 <= m <= d - 3 consecutive designated cuts ending at d. With past ternary
  precision B = sum_(4 <= j < d) (3 e_j + 1), complete remaining binary
  precision L from d to the endpoint above, and M = 2^L 3^B, there exist
  integer linear forms supported on every one of the m cuts, divisible by M on
  every follower, with strictly positive original-source slope and intercept:
  (i) with both local multipliers (a, b_0) coprime to 6 on the unit-carry layer
  and gain log_2(M / G) >= n / 10 - O(d^2 + 1); and (ii) without the local-unit
  restriction, with quadratic gain log_2(M / G) >= kappa_p n^2 - O(n).
  (c) TWO-CUT FAST-GROWTH EXCLUSIONS, STURMIAN PHASES, AND EXACT LATTICE CONE:
  (c1) For any integer sequence e_i >= 4 (i >= 4), the two-cut positive
  difference Z_i = X_(i+1) - X_i satisfies
  2^(3 min(e_i, e_(i+1)) + 4) 3^(min(e_(i-1), e_i)) | Z_i and excludes every
  fixed positive odd-denominator rational follower whenever
      sup_(i >= 5) [3 min(e_i, e_(i+1)) + (log_2 3) min(e_(i-1), e_i)
                    - alpha sum_(j = 4)^i e_j] = +infinity,
  which includes e_i = 2^i and e_i = 2^(2^i) (with any fixed finite reindexing).
  (c2) For golden-rotation Sturmian jitter e_j = j + floor((j + 1) eta + phi)
  - floor(j eta + phi) with eta = (sqrt(5) - 1)/2 and phi in [0, 1):
  (i) for Lebesgue-almost-every phi in [0, 1), taking
  d = 4 + floor((log_2 J)^(1/3)), all prior stages back to 4 for B, and J
  complete future stages for L, full-support positive linear forms on any
  4 <= m <= d - 3 consecutive cuts ending at d achieve gain >= J^(1/2 - eps)
  eventually on dyadic J for every eps > 0 (excluding any fixed positive
  rational follower); (ii) an explicit computable phase phi_* in [1/4, 3/4]
  defined by nested closed J^(-3)-grid cells (starting from [1/4, 3/4], J = 4,
  selecting at the least larger dyadic J the leftmost strictly interior cell
  with constant floors for 4 <= t <= d + J and no nonzero signed
  binary-compatible pair of height <= floor(J^(1/4)) at d) achieves positive
  gain J^(1/4 - o(1)) on its selected subsequence and admits no fixed positive
  rational follower; phase phi = 0 remains open; and for any fixed irrational
  slope in (0, 1), at most countably many phases mod 1 admit a positive
  rational follower.
  (c3) At fixed physical cuts t_1 < ... < t_m = T with affine rows
  2^(t_i) X_(t_i) = 3^(K_i) u + C_i q, lattice L_0 = sum_i Z 2^(T - t_i)(3^(K_i), C_i),
  binary cylinder of length N >= T with residue r_N, and M = 2^A 3^B (A, B >= 0),
  the exact admissible row lattice is
      L = L_0 cap {3^B | a, z} cap {2^(T + A) | a r_N + z} cap {2^(T + A) | 2^N a}
  (the last condition automatic when N >= T + A). In full rank, in coordinates
  (s, x) = (a + z, a) with basis (g, v), (0, h) (g, h > 0, 0 <= v < h),
  k_* = min{k >= 1 : (k v mod h) <= g k} gives the exact least positive-cone
  affine price G_+ = g k_* / 2^T and exact best gain R_+ = 2^T M / (g k_*).
  For two fixed rank-two cuts in an infinite tape with arbitrary signed integer
  coefficients and unbounded binary precision, such positive gains are
  unbounded if and only if no fixed positive odd-denominator rational follows
  the tape.
  [map: shortcut T on positive odd-denominator rationals]
status: proved
tier: 0
depends_on: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_proof|_proof]]: Complete self-contained proof of L13742: regular three-cut exclusion for T_* (quadratic gain 14 - (27/2) log_2(27/16) = 3.809018720793... with exact inverse term (16/3)(8/9)^e), stride determinant exclusions for periods p = 2, 3, 4 (kappa_2, kappa_3, kappa_4) and full-support positive linear forms, two-cut fast-growth and a.e./computable Sturmian phase exclusions, and exact closed-cone optimum with two-cut converse.

[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for L13742 covering stage return and inverse laws, regular three-cut triples and native cycle controls, all 9 stride-determinant 2-adic/3-adic valuation pairs for p = 2, 3, 4 and n = 4, 6, 8, doubling/iterated-squaring two-cut gains, computable Sturmian nested cells through J = 64, and exhaustive closed-cone lattice checks.

***

**Establishes self-contained two-sided $2$-adic/$3$-adic exclusions of fixed
positive odd-denominator rational followers across structured excursion tapes
$\prod W_{e_t}$ ($W_e = 10(110)^e 1^e 0$, $e \ge 4$): a three-cut regular $T_*$
exclusion with quadratic gain $3.809018720793...\, n^2$, stride determinant
exclusions for bounded perturbations of periods $2, 3, 4$ with full-support
positive linear forms, two-cut fast-growth ($2^j, 2^{2^j}$) and almost-every /
computable golden-rotation Sturmian phase exclusions (with phase $0$ remaining
open), and the exact closed-cone lattice optimum with its two-cut converse.**

## Statement

Use the shortcut map on the numerator $X$ of a positive odd-denominator
rational $u/q$ in lowest terms ($u, q > 0$, $q$ odd): an odd bit sends $X$ to
$(3 X + q)/2$ and an even bit sends $X$ to $X/2$. For $e \ge 4$, put
$W_e := 10(110)^e 1^e 0$, $b := 27/16$, $r := 16/27$, $h := 8/3$, $c := 3/2$,
$\alpha := \log_2(27/16)$, and $\beta := \log_2 27 = 4 + \alpha$. Given
$(e_t)_{t \ge 4}$ with $e_t \ge 4$, let $s_t$ be the physical bit time at the
start of stage $t$ ($s_4 = 0$), $X_t$ the stage-start numerator ($X_4 = u$),
and $Y_t := X_t + 7 q$. Every designated start $s_t$ is depth-one
present-dominated ($3 a_{s_t + j} - 2 j \le 3$ for all $j \ge 0$) on
$\prod_{t \ge 4} W_{e_t}$, and consecutive stages obey
$Y_{t+1} = h^{-1} b^{e_t} Y_t + (13/2 - 2 c^{e_t}) q$, equivalently
$2^{l_t} X_{t+1} = a_t X_t + I_t q$ with $l_t = 4 e_t + 3$,
$a_t = 3^{3 e_t + 1}$, and
$I_t = 7 a_t - 2^{3 e_t + 4} 3^{e_t} - 2^{4 e_t + 2}$ (positive, coprime to
$6$, $1 < I_t/a_t < 7$, slope $a_t/2^{l_t} > 3$), with one-stage inverse
$Y_t = (16/3)(8/9)^{e_t} q + h r^{e_t}(Y_{t+1} - (13/2) q)$. Write
$H := \max(|u|, |q|)$ and $G := |p| + |z|$ for an original-source row
$p u + z q$.

- **(a) Regular three-cut exclusion for $T_* = \prod_{j \ge 4} W_j$.**
  For every integer $n \ge 2$, set $D := 3 n$, $L := D + 2 n + 2 = 5 n + 2$,
  $A := 4 n D + 6 n^2 + 4 n = 18 n^2 + 4 n$, $B := 3 D - 2 = 9 n - 2$, and
  $s := s_L - s_D$. On the prefix prescribing stages $4, \dots, L + n - 1$ of
  $T_*$, there are explicitly constructible integer coefficients
  $(c_0, c_1, c_2)$ on exactly $X_D, X_{D+1}, X_{D+2}$ with modulus
  $M := 2^{A + s} 3^{B - 1}$ such that: (i) $M \mid Z_3 := c_0 X_D + c_1 X_{D+1} + c_2 X_{D+2}$
  for every odd-denominator rational follower (and every driven integral
  numerator follower); (ii) on the formal/unit-carry intercept layer, both the
  raw numerator sum and the normalized intercept sum vanish modulo $3^{B - 1}$,
  with exact ternary coefficient valuations $(0, 1 + v_3(4 D + 5), 0)$ and
  every proper nonempty subsum nonzero modulo $3^{B - 1}$; and (iii) its
  original-source row $p u + z q$ has $p > 0, z > 0$ for all sufficiently large
  $n$ (and for every checked $n \ge 2$), with quadratic gain
  $\log_2(M/G) \ge (14 - (27/2)\log_2(27/16)) n^2 - O(n)$, where
  $14 - (27/2)\log_2(27/16) = 3.809018720793... > 0$. Consequently no fixed
  positive odd-denominator rational follows $T_*$.

- **(b) Stride determinant exclusions (periods $2, 3, 4$) and full-support
  positive linear forms.**
  Fix $p \in \{2, 3, 4\}$ and a $p$-periodic integer sequence $(\epsilon_t)$
  with $e_t = t + \epsilon_t \ge 4$ for $t \ge 4$. For $n \ge 2$ put
  $D := n + 4$, $m_0 := \lceil n/2 \rceil + 1$, prescribe the prefix ending at
  the start of stage $D + (p + 1)(n - 1) + m_0$, and form
  $\mathcal{D}_n(u, q) := \det[Y_{D + p i + j}]_{0 \le i, j < n}$.
  1. Every positive odd-denominator rational follower of this prefix obeys
     $\log_2 \max(u, q) \ge \kappa_p n^2 - O_\epsilon(n)$, where
     $\kappa_p := 1 + \beta/4 + p/3 + 1/2 + \beta(2 p + 1)/24 - (\alpha/2)(1 + (p + 1) + (p + 1)^2/3)$,
     giving $\kappa_2 = 1.703883847586...$, $\kappa_3 = 1.175311969160...$, and
     $\kappa_4 = 0.395110923347...$ (at $p = 5$ the leading cubic margin over
     $x \ge 1/2$ is at most $-0.3156661610...$). The same bound holds on
     cofinal windows with uniformly bounded earlier jitter ($e_t \ge 4$) when
     periodic agreement covers $D - m_0, \dots, D + (p + 1)(n - 1) + m_0 - 1$,
     so no fixed positive odd-denominator rational follows the full periodic
     tape.
  2. For an integer anchor $d \to \infty$ with $d^2 = o(n)$ and any
     $4 \le m \le d - 3$ consecutive designated cuts ending at $d$, let
     $B := \sum_{4 \le j < d}(3 e_j + 1)$, let $L$ be the complete remaining
     binary precision from $d$ to the determinant endpoint, and set
     $M := 2^L 3^B$. There exist integer linear forms supported on every one of
     the $m$ cuts, divisible by $M$ on followers, with strictly positive
     original-source slope and intercept: (i) with both local multipliers prime
     to $6$ on the unit-carry layer and gain
     $\log_2(M/G) \ge n/10 - O(d^2 + 1)$; and (ii) without that local-unit
     condition, with quadratic gain $\log_2(M/G) \ge \kappa_p n^2 - O(n)$.

- **(c) Two-cut fast-growth exclusions, Sturmian phases, and exact closed-cone
  lattice optimum.**
  1. For any integer sequence $e_i \ge 4$ ($i \ge 4$), the two-cut positive
     difference $Z_i := X_{i+1} - X_i$ satisfies
     $2^{3\min(e_i, e_{i+1}) + 4} 3^{\min(e_{i-1}, e_i)} \mid Z_i$ and excludes
     every fixed positive odd-denominator rational follower whenever
     $\sup_{i \ge 5}[3\min(e_i, e_{i+1}) + (\log_2 3)\min(e_{i-1}, e_i) - \alpha\sum_{j=4}^i e_j] = +\infty$,
     covering $e_i = 2^i$ and $e_i = 2^{2^i}$ (with any fixed finite reindexing).
  2. For golden-rotation Sturmian jitter
     $e_j = j + \lfloor (j+1)\eta + \phi \rfloor - \lfloor j\eta + \phi \rfloor$
     ($\eta = (\sqrt{5} - 1)/2$, $\phi \in [0, 1)$): (i) for
     Lebesgue-almost-every $\phi \in [0, 1)$, taking
     $d = 4 + \lfloor (\log_2 J)^{1/3} \rfloor$, all prior stages back to $4$
     for $B$, and $J$ complete future stages for $L$, full-support positive
     linear forms on any $4 \le m \le d - 3$ consecutive cuts ending at $d$
     achieve gain $\ge J^{1/2 - \varepsilon}$ eventually on dyadic $J$ for
     every $\varepsilon > 0$ (excluding any fixed positive rational follower);
     (ii) an explicit computable phase $\phi_* \in [1/4, 3/4]$ defined by
     nested closed $J^{-3}$-grid cells (starting from $[1/4, 3/4]$ and $J = 4$,
     picking at the least larger dyadic $J$ the leftmost strictly interior cell
     with constant floors for $4 \le t \le d + J$ and no nonzero signed
     binary-compatible pair of height $\le \lfloor J^{1/4} \rfloor$ at $d$)
     achieves gain $J^{1/4 - o(1)}$ on its selected subsequence and admits no
     fixed positive rational follower; phase $\phi = 0$ remains open; and for
     any fixed irrational slope in $(0, 1)$, at most countably many phases
     mod $1$ admit a positive rational follower.
  3. At fixed physical cuts $t_1 < \dots < t_m = T$ with affine rows
     $2^{t_i} X_{t_i} = 3^{K_i} u + C_i q$, image lattice
     $L_0 = \sum_i \mathbb{Z}\, 2^{T - t_i}(3^{K_i}, C_i)$, binary cylinder of
     length $N \ge T$ with residue $r_N$, and $M = 2^A 3^B$ ($A, B \ge 0$), the
     exact admissible row lattice is
     $L = L_0 \cap \{3^B \mid a, z\} \cap \{2^{T+A} \mid a r_N + z\} \cap \{2^{T+A} \mid 2^N a\}$
     (the last congruence automatic for $N \ge T + A$). In full rank, in
     coordinates $(s, x) = (a + z, a)$ with basis $(g, v), (0, h)$
     ($g, h > 0$, $0 \le v < h$),
     $k_* = \min\{k \ge 1 : (k v \bmod h) \le g k\}$ gives the exact minimal
     positive-cone affine price $G_+ = g k_* / 2^T$ and exact best gain
     $\mathcal{R}_+ = 2^T M / (g k_*)$. Conversely, on two fixed rank-two cuts
     in an infinite tape allowing arbitrary signed integer coefficients and
     unbounded binary precision, such positive gains are unbounded if and only
     if no fixed positive odd-denominator rational follows the tape.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) excludes fixed positive odd-denominator rational followers of the
regular depth-one present-dominated excursion tape $T_* = \prod_{j \ge 4} W_j$
by an explicit three-cut integer linear form with quadratic gain exponent
$14 - \frac{27}{2}\log_2(27/16) = 3.809018720793...$, simultaneously forcing
nonzero $3$-adic contributions from all three distinct histories on the
unit-carry layer. Because even the period-two perturbation
$e_j = j + (j \bmod 2)$ collapses the regular stencil's $2$-adic valuation from
quadratic $18 n^2 + 4 n$ to linear $3 D + 6 n + 4$, Clause (b) replaces the
one-sided annihilator with the stride-$p$ determinant $\mathcal{D}_n$, applying
distinct unit-determinant lower-triangular mode-elimination matrices at the
primes $2$ and $3$ to the same integer determinant. This clears all bounded
perturbations of periods $2, 3, 4$ and converts the resulting signed and
positive lattice floors into full-support positive linear forms on arbitrarily
many consecutive checkpoints.

Clause (c) shows that rapid depth growth ($e_i = 2^i, 2^{2^i}$) is already
excluded by the two-cut difference $X_{i+1} - X_i$, extends positive
full-support exclusions to almost every golden-rotation Sturmian phase and to
one explicitly specified computable phase $\phi_*$, and pins down the exact
closed-cone optimum $\mathcal{R}_+$ together with its two-cut converse:
unbounded positive gain on two fixed rank-two cuts with arbitrary integer
coefficients is equivalent to non-existence of a fixed positive odd-denominator
rational follower.

## What it does not give

- **No proof of `L528` or general bounded-depth-pd divergence exclusion.** The
  excluded families prescribe concrete interior excursion words $W_e$ and
  structured depth profiles (regular, period $2, 3, 4$, fast-growing, or
  almost-every / computable Sturmian). General
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
  (and its
  [[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]
  equivalences) remains open.
- **No exclusion for period $p \ge 5$ or for Sturmian phase $\phi = 0$.** At
  $p = 5$ the stride-determinant cubic margin is strictly negative
  ($\le -0.3156661610...$), and the measure-theoretic / nested-cell arguments
  of Clause (c2) do not decide the individual phase $\phi = 0$.
- **No finite-cut threshold without growth control.** Clause (c3)'s converse
  shows that cut count alone creates no universal barrier: controlling the
  positive-cone minimum $k_*$ on an arbitrary irregular tape requires
  arithmetic information beyond rank collapse.

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Completely self-contained: zero
external literature imports and zero prior claim dependencies; all proofs use
exact stage return identities, elementary Lagrange/Vandermonde perturbation,
two-dimensional lattice reduction, and Borel–Cantelli / nested-cell
constructions.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/evidence/main.py
```

Default (full) mode runs all exact bit-built stage checks, 256-bit `flint.arb`
constant enclosures, regular three-cut triples ($n = 2, 3, 4, 6, 8$) with all
five native cycle controls, all $9$ exact stride-determinant $2$-adic/$3$-adic
valuation pairs for $(p, n) \in \{2, 3, 4\} \times \{4, 6, 8\}$ plus the
$p = 5$ diagnostic and a period-$2$ full-support positive linear form,
two-cut doubling/iterated-squaring gains, computable Sturmian nested cells
through $J = 64$, and exhaustive closed-cone checks for $2 \le M < 48$ in
under ten seconds. Pass `--quick` (under three seconds) for reduced $n$ and
$J \le 32$.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Extend the two-sided determinant or positive-cone floor to period
      $p \ge 5$, to Sturmian phase $\phi = 0$, and to arbitrary excursion
      words arising in
      [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
