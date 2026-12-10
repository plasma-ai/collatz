---
name: theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions
desc: |
  Bounded-depth L528 plateau theorem (log_2 H >> d^2/(w + 1) on 4 k
  W_e-stages in [d, d + w], beating d^(3/2) for w = o(sqrt(d)), X_0 >= 8 q
  on c = -1); exhaustive 1,344 period-6/7/8 positive-cone certificates
  forcing max(u, q) >= 2^777 (min 777 at N = 1560, max 827); lifted
  degree-1 Farkas negative certificate for K_v <= -0.55594969... plus
  Pade/envelope obstructions; sharp [1/4, 1) true-trough correction,
  depth-7 separation floor (3/2)^6 < 16, and 3-carry zero-det controls.
tags: []
sources: []
id: L13771
statement: |
  Use the shortcut map on integer numerator layers with positive odd denominator
  q and carry c in {1, -1, 5}: bit 1 sends X to (3 X + c q)/2 and bit 0 sends X
  to X/2. For integer stage depth e >= 4, let W_e = 10(110)^e 1^e 0 be the
  depth-one present-dominated excursion word of L13742/L13752 (length 4 e + 3,
  odd count 3 e + 1), set b := 27/16, r := 16/27, C := 3/2, h_0 := 8/3,
  alpha_0 := log_2(27/16) = 0.7548875021634685..., beta := 4 + alpha_0, and
  Y_i := X_i + 7 c q, obeying the exact centered stage recurrence
    Y_(i+1) = h_0^(-1) b^(e_i) Y_i + (13/2 - 2 C^(e_i)) c q
  and unshifted law 2^(4 e + 3) X' = 3^(3 e + 1) X + c q I_e with
  I_e = 7 * 3^(3 e + 1) - 2^(3 e + 4) 3^e - 2^(4 e + 2). Every clause below is
  wholly zero-import.
  (a) BOUNDED-DEPTH WIDTH-DEPENDENT PLATEAU THEOREM (BEATING L13752(b1)'S d^(3/2)):
  Let d -> infinity, let 0 <= w = o(d) be an integer width, set
  k := floor(d / [64 (w + 1)]), m := 3 k, and consider a positive integral
  numerator trajectory (X_i)_(0 <= i <= 4 k) with odd denominator q > 0 through
  4 k consecutive W_(e_i)-stages with arbitrary depths e_i in [d, d + w]
  (no periodicity assumed) and local height H := max(X_0, q). For carry c = -1,
  assume X_0 >= 8 q (automatically satisfied along the tail of any divergent
  fixed-denominator orbit; sharp in that X_0 = 6 q gives Y_0 = -q and Y_1 < 0).
  Then
    log_2 H >= (4 - 3 alpha_0 - o(1)) k d >> d^2 / (w + 1),
  where 4 - 3 alpha_0 = 1.7353374935095943... > 0. Consequently: (i) whenever
  w = o(sqrt(d)), this strictly improves L13752(b1)'s d^(3/2) local height
  bound (achieving log_2 H >> d^2 on arbitrarily ordered bounded-width plateaus
  w = O(1)); and (ii) any tape containing infinitely many such windows whose
  prior source log-price is o(d^2 / (w + 1)) admits no fixed positive
  odd-denominator rational follower.
  (b) EXHAUSTIVE PERIOD-6, 7, 8 POSITIVE-CONE CERTIFICATES:
  For each period p in {6, 7, 8}, every binary jitter mask eps in {0, 1}^p
  (64 + 128 + 256 = 448 masks), and every carry c in {1, -1, 5} (1,344 total
  combinations, with no minimal-period or q-bound hypothesis), let e_t =
  t + eps_(t mod p) for 4 <= t <= 27. Every positive odd-denominator rational
  follower (u, q) of the concatenated stage prefix W_(e_4) ... W_(e_27) obeys
    max(u, q) >= 2^777.
  Each of the 1,344 instances is self-certified by explicit positive integers
  a, b > 0 satisfying a s + b = 0 (mod 2^N) on the exact parity cylinder
  u = s q (mod 2^N) (giving a u + b q >= 2^N and max(u, q) >= 2^N/(a + b)),
  with exact certified floor distribution min = 777 (attained at the all-zero
  mask eps = (0, ..., 0), N = 1560 bits) and max = 827 across every period
  p in {6, 7, 8}. This finite prefix supplies no lower bound tending to infinity
  for a single infinite periodic mask.
  (c) LIFTED DEGREE-1 FARKAS NEGATIVE CERTIFICATE & PADE / ENVELOPE OBSTRUCTIONS:
  (c1) Opposite-sign lifted degree-1 Farkas certificate: on the single-phase
  stride objective K_v(r, s, x) of L13752(a2) (domain r >= 6, s >= 1, x >= 0),
  putting R := r + s, u := R - 7 >= 0, C_0 := 1 + beta/4, and
  z := (1 - 2 x)_+^3 / [24 (1 + 2 r)(1 + 2 s)] in [0, 1/936], the exact
  algebraic identity
    K_v(6, 1, 0) - K_v(r, s, x)
      = (7 alpha_0/2 - C_0) x + (alpha_0/2)(x^2 + x u)
        + (7 alpha_0/3 - C_0/3 - beta/54) u + (beta/54)(s - 1)
        + (alpha_0/6) u^2 + beta (1/936 - z)
  holds identically. Every affine coefficient is strictly positive throughout
  alpha_0 in (3/4, 19/25) (certified by 27^4 > 2^3 * 16^4 and
  27^25 < 2^19 * 16^25), and every lifted variable (x^2, x u, u^2) and slack is
  nonnegative on r >= 6, s >= 1, x >= 0. Hence
    K_v(r, s, x) <= K_v(6, 1, 0) = (399 - 586 alpha_0)/78 = -0.5559496957409303... < 0
  globally on the period->=6 domain, certifying (beyond L13752(a2)'s calculus
  negativity) that no bilinear lifting or sequential degree-1 Farkas LP
  compression can prove positivity of K_v.
  (c2) Stage-intercept & Pade substitution obstruction: for every integer
  e >= 2 (in particular all e >= 4), I_e > 3^(3 e + 1) > 2^(4 e + 3). Along any
  hypothetical divergent periodic ramp e_t = t + O(1) with fixed odd q,
  log_2 X_t = (alpha_0/2) t^2 + O(t) while gcd(X_t, X_(t+1)) | |c| q I_e = 2^(O(t)),
  so even after primitive reduction both cofactor log-heights stay quadratic
  while the native Pade exponents (4 e + 3, 3 e + 1) are linear, defeating
  direct substitution into both prime-free and Chebyshev-Kummer Pade families.
  (c3) Growth-envelope & Hankel obstructions: any scalar upper envelope
  H_(i+j) <= C mu^j H_i with mu > 1 (including 1.46 and 1.4409) admits the
  unbounded linear countermodel H_i = H_0 + i for large H_0 (consistent with
  log_2(x + 5) gaining <= D_0 log_2(3/2) per bounded-depth run across all three
  carries), and leaves unchanged the 89.27%... fixed-suffix Hankel threshold,
  near-linear Dubickas window, and depth-2 periodic-stretch ceiling of L13753.
  (d) SHARP [1/4, 1) TRUE-TROUGH CORRECTION, DEPTH-7 FLOOR, & ZERO-DET CONTROLS:
  (d1) Sharp [1/4, 1) normalized correction across all three maps: for
  successive shifted true troughs x_b + d = 2^(r_b) a_b and x_j + d = 2^(r_j) a_j
  (r_b, r_j >= 2, x + d > 0, d in {1, -1, 5}) with intervening contraction gaps
  e_1, ..., e_v >= 2 (v >= 1), S = sum_(i=1)^v e_i, M = r_b - 1 + v,
  L = S + r_j - 1, and c_* := 2^L a_j - 3^M a_b,
    1/4 <= c_* / (d * 2^S) < 1,
  governed by the exact recurrence K -> (1 - 2^(1 - e))/2 + 3 K / 2^e mapping
  [0, 1) into [1/4, 1). Both endpoints are sharp even with depth-2 rises at
  arbitrarily large positive starts on all three maps via shortcut bits
  (1,) + (1, 0)^v + (1, 1, 0, 1), attaining K = 1 - (3/4)^v (1/4 at v = 1,
  -> 1 as v -> infinity).
  (d2) Exact global depth-7 separation floor & zero-determinant controls:
  because r_b = v_2(x_b + d) equals the shortcut odd-run length starting at
  x_b and contracting steps do not increase odd states > 5 on all three maps,
  x_j + d <= (3/2)^(r_b - 1) (x_b + d). At r_b <= 7, (3/2)^6 = 729/64 =
  11.390625 < 16 (whereas r_b = 8 gives (3/2)^7 = 2187/128 = 17.0859375 > 16),
  proving depth 7 is the exact sharp global floor below which the 16-fold
  fast-endpoint separation guard cannot fire on the tail of a divergent orbit.
  Actual zero-determinant consecutive-run controls occur at 195 -> 55 -> 47 on
  3x + 1 (both ratios 64/63), 975 -> 275 -> 235 on 3x + 5, and 5 -> 5 -> 5 on
  3x - 1.
  [map: shortcut T_c on positive odd-denominator rationals and integers]
status: proved
tier: 0
depends_on:
  - L13742
  - L13752
  - L13753
created: 2026-12-10T07:18:00Z
updated: 2026-12-10T07:18:00Z
---

# theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_proof|_proof]]: Zero-import proof of L13771: width-dependent plateau Siegel filter giving log_2 H >> d^2/(w + 1) across c in {1, -1, 5} (sharp X_0 >= 8 q on c = -1); Gauss-reduced positive-cone certificates for all 1,344 period-6/7/8 prefixes (min 777 at N = 1560, max 827); lifted degree-1 Farkas negative certificate for K_v <= -0.55594969... and Pade/envelope obstructions; plus sharp [1/4, 1) true-trough correction, depth-7 floor, and 3-carry zero-det controls.

[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb, exact int/Fraction, fmpq_mat, and SymPy verification for L13771 certifying the SymPy lifted Farkas identity (diff == 0) and K_v(6,1,0) = -0.5559496957..., stage intercept I_e > 3^(3e+1) > 2^(4e+3), width-2 filter (512-bit divisibility, two-ray positivity, c=-1 8q vs 6q), all 1,344 period-6/7/8 cone certificates (min 777 at N=1560, max 827), 4,362 native runs, depth-2 sharpness, depth-7 floor, and zero-det controls.

***

**Advances the bounded-depth `L528` frontier with a width-dependent plateau
local height theorem ($\log_2 H \gg d^2/(w + 1)$ on $4 k$ arbitrary stages in
$[d, d + w]$, beating `L13752(b1)`'s $d^{3/2}$ whenever $w = o(\sqrt{d})$) and
exhaustive self-certifying positive-cone bounds ($\max(u, q) \ge 2^{777}$
across all `1,344` period-$6, 7, 8$ binary-mask/carry combinations on stages
$4..27$), while sealing four proposed period-$6$/bounded-depth routes: a lifted
degree-$1$ Farkas negative certificate showing $K_v \le -0.5559496957... < 0$
throughout $r \ge 6, s \ge 1, x \ge 0$, quadratic-vs-linear stage-intercept
obstructions to Padé substitution, linear countermodels to scalar growth
envelopes, and the sharp $[1/4, 1)$ true-trough correction with its exact
global depth-$7$ separation floor $(3/2)^6 = 729/64 < 16$ and three-carry
zero-determinant controls.**

## Statement

Use the shortcut map on integer numerator layers with positive odd denominator
$q$ and carry $c \in \{1, -1, 5\}$: bit `1` sends $X$ to $(3 X + c q)/2$ and
bit `0` sends $X$ to $X/2$. For integer stage depth $e \ge 4$, let
$W_e = 10(110)^e 1^e 0$ be the depth-one present-dominated excursion word of
`L13742`/`L13752` (length $4 e + 3$, odd count $3 e + 1$), put $b := 27/16$,
$r := 16/27$, $C := 3/2$, $h_0 := 8/3$,
$\alpha_0 := \log_2(27/16) = 0.7548875021634685...$, $\beta := 4 + \alpha_0$,
and $Y_i := X_i + 7 c q$, obeying

$$
Y_{i + 1} = h_0^{-1} b^{e_i} Y_i + \left(\frac{13}{2} - 2 C^{e_i}\right) c q,
\qquad
2^{4 e + 3} X' = 3^{3 e + 1} X + c q I_e,
\qquad
I_e = 7 \cdot 3^{3 e + 1} - 2^{3 e + 4} 3^e - 2^{4 e + 2}.
$$

Every clause below is wholly zero-import.

- **(a) Bounded-depth width-dependent plateau theorem.**
  Let $d \to \infty$, let $0 \le w = o(d)$ be an integer width, set
  $k := \lfloor d / [64(w + 1)] \rfloor$, $m := 3 k$, and take a positive
  integral numerator trajectory $(X_i)_{0 \le i \le 4 k}$ with positive odd
  denominator $q$ through $4 k$ consecutive $W_{e_i}$-stages of arbitrary
  depths $e_i \in [d, d + w]$ (no periodicity required) and local height
  $H := \max(X_0, q)$. For carry $c = -1$, assume $X_0 \ge 8 q$ (automatically
  true along the tail of any divergent fixed-denominator orbit; sharp since
  $X_0 = 6 q$ gives $Y_0 = -q$ and $Y_1 < 0$). Then

  $$
  \log_2 H \;\ge\; (4 - 3\alpha_0 - o(1)) k d \;\gg\; \frac{d^2}{w + 1},
  \qquad 4 - 3\alpha_0 = 1.7353374935095943... > 0.
  $$

  In particular: (i) whenever $w = o(\sqrt{d})$, this strictly improves
  `L13752(b1)`'s $d^{3/2}$ local height bound (attaining $\log_2 H \gg d^2$ on
  arbitrarily ordered bounded-width plateaus $w = O(1)$); and (ii) any tape
  containing infinitely many such windows whose prior source log-price is
  $o(d^2 / (w + 1))$ admits no fixed positive odd-denominator rational follower.

- **(b) Exhaustive period-$6, 7, 8$ positive-cone certificates.**
  For each period $p \in \{6, 7, 8\}$, every binary mask
  $\epsilon \in \{0, 1\}^p$ ($64 + 128 + 256 = 448$ masks), and every carry
  $c \in \{1, -1, 5\}$ (`1,344` combinations, with no minimal-period or
  $q$-bound hypothesis), set $e_t = t + \epsilon_{t \bmod p}$ for
  $4 \le t \le 27$. Every positive **odd-denominator** rational follower
  $(u, q)$ of the concatenated stage prefix $W_{e_4} \cdots W_{e_{27}}$
  satisfies

  $$
  \max(u, q) \;\ge\; 2^{777}.
  $$

  Each of the `1,344` instances is certified by explicit positive integers
  $a, b > 0$ obeying $a s + b \equiv 0 \pmod{2^N}$ on the exact parity cylinder
  $u \equiv s q \pmod{2^N}$ (forcing $a u + b q \ge 2^N$ and
  $\max(u, q) \ge 2^N/(a + b)$), with exact certified bit-floor distribution
  $\min = 777$ (attained at the all-zero mask $\epsilon = (0, \dots, 0)$,
  $N = 1560$ bits) and $\max = 827$ on every period $p \in \{6, 7, 8\}$. This
  fixed prefix yields no lower bound tending to $\infty$ for a single infinite
  mask.

- **(c) Lifted degree-$1$ Farkas negative certificate and Padé / envelope obstructions.**
  - *(c1) Opposite-sign lifted degree-$1$ Farkas certificate:* On the
    single-phase stride objective $K_v(r, s, x)$ of `L13752(a2)` (domain
    $r \ge 6, s \ge 1, x \ge 0$), setting $R := r + s$, $u := R - 7 \ge 0$,
    $C_0 := 1 + \beta/4$, and
    $z := (1 - 2 x)_+^3 / [24(1 + 2 r)(1 + 2 s)] \in [0, 1/936]$, the exact
    algebraic identity

    $$
    K_v(6, 1, 0) - K_v(r, s, x)
    = \left(\frac{7\alpha_0}{2} - C_0\right) x +
      \frac{\alpha_0}{2}(x^2 + x u) +
      \left(\frac{7\alpha_0}{3} - \frac{C_0}{3} - \frac{\beta}{54}\right) u +
      \frac{\beta}{54}(s - 1) +
      \frac{\alpha_0}{6} u^2 +
      \beta\left(\frac{1}{936} - z\right)
    $$

    holds identically. Every affine coefficient is strictly positive on
    $\alpha_0 \in (3/4, 19/25)$ ($27^4 > 2^3 \cdot 16^4$,
    $27^{25} < 2^{19} \cdot 16^{25}$) and every lifted variable
    ($x^2, x u, u^2$) and slack is nonnegative throughout
    $r \ge 6, s \ge 1, x \ge 0$. Hence
    $K_v(r, s, x) \le K_v(6, 1, 0) = (399 - 586\alpha_0)/78 = -0.5559496957409303... < 0$
    globally on the period-$\ge 6$ domain, establishing (beyond `L13752(a2)`'s
    calculus negativity) an explicit opposite-sign Farkas certificate showing
    that neither bilinear lifting nor sequential degree-$1$ Farkas LP
    compression can certify positivity of $K_v$.

  - *(c2) Stage-intercept & Padé substitution obstruction:* For every integer
    $e \ge 2$ (in particular all $e \ge 4$), $I_e > 3^{3 e + 1} > 2^{4 e + 3}$.
    On any hypothetical divergent periodic ramp $e_t = t + O(1)$ with fixed
    odd $q$, $\log_2 X_t = \frac{\alpha_0}{2} t^2 + O(t)$ while
    $\gcd(X_t, X_{t + 1}) \mid |c| q I_e = 2^{O(t)}$, leaving quadratic
    cofactor log-heights even after primitive reduction against linear native
    Padé exponents $(4 e + 3, 3 e + 1)$ and defeating direct substitution into
    both prime-free and Chebyshev–Kummer Padé families.
  - *(c3) Growth-envelope & Hankel obstructions:* Any scalar upper envelope
    $H_{i + j} \le C \mu^j H_i$ with $\mu > 1$ (including $1.46$ and $1.4409$)
    admits the unbounded linear countermodel $H_i = H_0 + i$ for sufficiently
    large $H_0$ (consistent with $\log_2(x + 5)$ growing by at most
    $D_0 \log_2(3/2)$ per complete bounded-depth run on all three maps), and
    leaves unchanged the $89.27\%...$ fixed-suffix Hankel threshold
    $P^{2 M - a}/q_0^{2 M}$, near-linear Dubickas window, and depth-$2$
    periodic-stretch ceiling of `L13753`.

- **(d) Sharp $[1/4, 1)$ normalized true-trough correction, depth-$7$ separation floor, and zero-determinant controls.**
  - *(d1) Sharp $[1/4, 1)$ normalized correction across all three maps:* For
    successive shifted true troughs $x_b + d = 2^{r_b} a_b$ and
    $x_j + d = 2^{r_j} a_j$ ($r_b, r_j \ge 2$, $x + d > 0$,
    $d \in \{1, -1, 5\}$) with intervening contraction gaps
    $e_1, \dots, e_v \ge 2$ ($v \ge 1$), $S = \sum_{i = 1}^v e_i$,
    $M = r_b - 1 + v$, $L = S + r_j - 1$, and $c_* := 2^L a_j - 3^M a_b$,

    $$
    \frac{1}{4} \;\le\; \frac{c_*}{d \cdot 2^S} \;<\; 1,
    $$

    governed by the exact recurrence $K \mapsto (1 - 2^{1 - e})/2 + 3 K / 2^e$
    mapping $[0, 1) \to [1/4, 1)$. Both endpoints are sharp even with depth-$2$
    rises at arbitrarily large positive starts on all three maps via shortcut
    bits `(1,) + (1, 0)*v + (1, 1, 0, 1)`, attaining $K = 1 - (3/4)^v$ ($1/4$
    at $v = 1$, $\to 1$ as $v \to \infty$).

  - *(d2) Exact global depth-$7$ separation floor & zero-determinant controls:*
    Since $r_b = v_2(x_b + d)$ equals the shortcut odd-run length starting at
    $x_b$ and contracting steps do not increase odd states $> 5$ on all three
    maps, $x_j + d \le (3/2)^{r_b - 1}(x_b + d)$. At $r_b \le 7$,
    $(3/2)^6 = 729/64 = 11.390625 < 16$ (whereas $r_b = 8$ gives
    $(3/2)^7 = 2187/128 = 17.0859375 > 16$), proving depth $7$ is the exact
    sharp global floor below which the $16$-fold fast-endpoint separation guard
    cannot fire on the tail of a divergent orbit. Actual zero-determinant
    consecutive-run controls occur at $195 \to 55 \to 47$ on $3x + 1$ (both
    ratios $64/63$), $975 \to 275 \to 235$ on $3x + 5$, and $5 \to 5 \to 5$ on
    $3x - 1$.

The complete proof is on [the proof page](_proof.md).

## What it says

`L13771` combines two concrete positive advances on the bounded-depth `L528`
excursion frontier with sharp obstructions explaining why the current single-phase
period-$6$ and consecutive-run toolkits stop short of an infinite period-$6$
exclusion:

- Clause (a) strengthens `L13752(b1)`'s period-free local Siegel bound from
  $d^{3/2}$ to $\gg d^2 / (w + 1)$ on $4 k$-stage narrow plateaus with
  arbitrary depths in $[d, d + w]$ ($w = o(\sqrt{d})$), reaching full quadratic
  local price $\log_2 H \gg d^2$ on bounded-width aperiodic plateaus across all
  three carries $c \in \{1, -1, 5\}$.
- Clause (b) exhaustively certifies $\max(u, q) \ge 2^{777}$ across all
  `1,344` binary-mask and carry combinations for periods $p \in \{6, 7, 8\}$ on
  stages $4..27$ (exact floor `777` at the all-zero mask, $N = 1560$ bits;
  exact maximum `827`), with zero minimal-period or $q$-bound hypothesis.
- Clause (c) explains why period-$6$ resists direct lifting of `L13752(a2)`'s
  objective $K_v$ (via an exact opposite-sign degree-$1$ Farkas certificate in
  lifted variables $x^2, x u, u^2$ showing $K_v \le -0.5559496957... < 0$
  globally), why direct substitution of $W_e$-stage cofactors into Padé bounds
  fails (quadratic cofactor log-heights vs linear exponents), and why scalar
  upper growth envelopes ($\mu > 1$) alone cannot exclude bounded-depth
  divergence or move `L13753`'s $89.27\%...$ Hankel wall.
- Clause (d) pins down the sharp $[1/4, 1)$ range of the normalized
  true-trough correction across all three carries and proves that depth $7$ is
  the exact threshold ($(3/2)^6 = 729/64 < 16 < 2187/128 = (3/2)^7$) below
  which the $16$-fold consecutive-run determinant guard cannot trigger on a
  divergent tail, paired with explicit zero-determinant controls on all three
  maps.

## What it does not give

- Does not prove an infinite exclusion for period-$6$ ramps $e_t = t + \epsilon_{t \bmod 6}$
  or resolve [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]:
  on a ramp $e_t = t + O(1)$, a window of length $4 k$ necessarily has width
  $w \asymp k$, so Clause (a)'s plateau bound does not apply, and Clause (b)
  certifies only the fixed finite prefix $4 \le t \le 27$.
- Clause (c1) rules out positive bilinear/degree-$1$ Farkas certificates for
  the specific single-phase objective $K_v(r, s, x)$ of `L13752(a2)`; it does
  not rule out irregular row selection, multi-phase determinants, or a new
  arithmetic divisor beyond $C_{n, r}$.
- Clause (d2) rules out the $16$-fold sufficient separation guard at global
  depth $\le 7$; it does not assert that consecutive-run determinants must
  vanish at depth $\le 7$.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742]]
  introduced the $W_e$ excursion family, centered stage law, and positive-cone
  criterion;
  [[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752]]
  proved the period-$5$ exclusion, noted calculus negativity of $K_v$ at
  period $\ge 6$, and established the $c_B d^{3/2}$ bounded-jitter local Siegel
  bound;
  [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753]]
  established the $89.27\%...$ fixed-suffix Hankel threshold, near-linear
  Dubickas window, and depth-$2$ periodic-stretch ceiling.
- **New here:** width-dependent plateau Siegel theorem achieving
  $\log_2 H \gg d^2 / (w + 1)$ across all three carries (beating $d^{3/2}$ for
  $w = o(\sqrt{d})$); exhaustive 1,344-case period-$6, 7, 8$ positive-cone
  certificates ($\max(u, q) \ge 2^{777}$); explicit opposite-sign lifted
  degree-$1$ Farkas certificate for $K_v(r, s, x) \le -0.5559496957... < 0$
  together with stage-intercept/Padé and linear growth-envelope obstructions;
  and the sharp $[1/4, 1)$ true-trough correction, exact depth-$7$ separation
  floor, and three-carry zero-determinant controls.

## Standing

Proved, tier 0 (author-recorded). Wholly zero-import (`sources: []`).

**Dependency roles.**

- [[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742]]
  (proved, tier 0, zero-import): supplies the $W_e = 10(110)^e 1^e 0$ excursion
  word convention, stage recurrence, and positive-cone height-floor criterion
  used in Clauses (a)–(c).
- [[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752]]
  (proved, tier 0, zero-import): supplies the single-phase stride objective
  $K_v(r, s, x)$ (Clause (a2)) certified negative by lifted degree-$1$ Farkas
  in Clause (c1), and the $d^{3/2}$ arbitrary-jitter benchmark (Clause (b1))
  strictly improved on narrow plateaus in Clause (a).
- [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753]]
  (proved, tier 0): supplies the fixed-suffix Hankel gate ($89.27\%...$),
  near-linear Dubickas window, and depth-$2$ periodic-stretch ceiling audited
  against scalar growth envelopes in Clause (c3).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence/main.py --quick
```

## Roadmap

- [ ] Commission independent adversarial verification of Clauses (a)–(d) for
  tier-1 promotion.
- [ ] Construct an irregular row selection, multi-phase determinant, or new
  arithmetic divisor beyond `L13752`'s single-phase $K_v$ objective to achieve
  an infinite period-$6$ exclusion toward
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
