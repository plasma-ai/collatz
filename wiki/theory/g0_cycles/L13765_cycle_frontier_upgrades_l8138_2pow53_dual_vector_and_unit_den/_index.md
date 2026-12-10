---
name: theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den
desc: |
  Cycle-frontier upgrades: L13751 stopped-martingale ballot bound E_y(D) <<_y
  2^(h D)/sqrt(1 + D), log-log clearance, and sharp y >= 2^53 two-total
  threshold (down from 2^319); L13739 growing signed support sqrt(n / (256
  ell)) (3,426 at n = 114208327604) and zero-import log_2 q = n - (7/6 + o(1))
  n^(2/3) under the 1.46 and L13760 envelopes; plus L13740 unit-valuation DEN
  spine (first cell (20511, 12941), unconditional floor 756.1656) and (27, 17)
  Pade controls.
tags: []
sources: []
id: L13765
statement: |
  Use the odd Collatz map U(x) = oddpart(3x + 1) and shortcut map T(x) = x/2
  (even), (3x + 1)/2 (odd) on positive odd-denominator rationals and positive
  integers, with theta := log_2 3, p := 1 / theta, and
  h := H_2(p) = -p log_2 p - (1 - p) log_2(1 - p) = 0.949955... .
  (a) L13751 (L8138) UPGRADES — SHARP y >= 2^53 THRESHOLD AND ELEMENTARY
  BALLOT CLEARANCE (ZERO-IMPORT): Using the floor-word conventions of L13751
  (fixed odd endpoint y >= 1, odd depth k >= 1, total halvings n, excess
  d = n - theta k > 0, distinct-depth count E_y(D) for d <= D,
  V_k := floor(k log_2(3 + 1/y)), least odd first-arrival floor source
  omega_y(k)):
  (a1) For every odd integer y >= 2^53 (bit length L >= 54, dropping
  L13751(e2)'s sufficient threshold from 2^319 to sharp 2^53), every
  first-arrival floor word from odd x to y (including one simple first return
  from x = y omitting terminal y) satisfies
    0 < n - log_2(3^k x / y) < 1,   n = floor(log_2(3^k x / y)) + 1,
    n <= V_k  <=>  3^k x < y 2^(V_k)  (equivalently 3^k omega_y(k) < y 2^(V_k)).
  For this shell-sum certificate, L = 54 gives credit numerator
  2.003545... < 2.01 < 3 ln 2, whereas L = 53 (y >= 2^52) exceeds
  2.101916... > 3 ln 2.
  (a2) Elementarily and period-independently (upgrading L13751(b1) by
  (1 + D)^(5/2)), for every fixed odd y >= 1 and all D >= 0,
    E_y(D) <<_y 2^(h D) / sqrt(1 + D).
  Consequently, for every fixed odd y >= 1 and every fixed real
  c < 1 / (2 h) = 0.526340..., the floor excess strip
  0 < d <= h^(-1) log_2 k + c log_2 log_2 k is empty on a natural-density-1
  set of odd depths k (monotone for k >= 3 when c >= 0, and for all
  sufficiently large k when c < 0). (The ineffective nu-branch L13751(b2)
  retains its larger leading slope 1/nu > 1/h.)
  (b) L13739 GROWING-SUPPORT, MANY-COMPANION, AND ZERO-IMPORT NEAR-FULL-BIT
  DUAL-VECTOR OBSTRUCTION (ZERO-IMPORT): Using the conventions of L13739
  (length-n, weight-K binary word w, D = 2^n - 3^K > 0, cycle numerator
  rho(w), reduced denominator q(w) = D / gcd(D, rho(w)), rational states
  x_i = rho(sigma^i w) / D, cleared numerators X_i = q(w) x_i in Z, height
  H(x) = log_2(x + 1)):
  (b1) Fix g >= 1 and let (p_0, k) run through any sequence of coprime
  positive cells with k -> infinity and 0 < p_0 - k theta -> 0 (in particular
  upper convergents of theta). Put n = g p_0, K = g k, D = 2^n - 3^K,
  ell := ceil(log_2(2 n)), r := floor(n^(1/3)),
  s := floor(sqrt(n / (256 ell))), and M := floor(n / s). For all
  sufficiently large n, there exists a primitive length-n, weight-K binary
  word w whose positive rational cycle satisfies (V2) at every point, maximal
  cyclic odd run <= 7, x_min(w) -> infinity, log_2 max_(odd) x_i >= (9/100) n,
  denominator floor
    q(w) >= D^(1 - 1/r) 2^(-(r^2 - 1) / 6),
  and simultaneous signed-coordinate obstruction c . X != 0 and
  v_2(c . X) < M = o(n) for EVERY nonempty signed vector c in {-1, 0, 1}^n
  with 1 <= |supp(c)| <= s (upgrading L13739(a1) from support 6 to s; at
  n = 114208327604, K = 72057431991, one has s = 3426 and M = 33335764).
  (b2) Without any Diophantine irrationality measure, choosing arbitrarily
  late upper convergents U = (a, v) (0 < e_U < 1/v) and preceding lower
  convergents L (e_L < 0) of theta, putting t_0 := ceil((v^(-1/2) - e_L)/e_U),
  and setting (p_0, k) := t_0 U + L (n = g p_0, K = g k) yields coprime cells
  with p_0 - k theta in [v^(-1/2), v^(-1/2) + 1/v) and v <= k, hence
  log_2 D = n - O_g(log n) and via (b1) with r = floor(n^(1/3)),
    log_2 q(w) = n - (7/6 + o(1)) n^(2/3)
  (and log_2 q(w) = n - O_g(n^(2/3)) on original upper convergents when L328
  is also invoked). Furthermore, because maximal odd runs have length <= 7,
  head heights satisfy H(x_(i+1)) < H(x_i) + 7 log_2(3/2) between successive
  true troughs (and shortcut run heads), so these rational cycles satisfy the
  1.46 upper height envelope once x_min(w) >= 478 and the stricter 57/40 =
  1.425 upper height envelope of L13760 once x_min(w) >= 794 (with oscillation
  1 and restart floor 0).
  (c) L13740 UNIT-VALUATION DEN SPINE UPGRADE AND MATCHED-CELL PADE CONTROLS
  (USING L13628 + L328, DROPPING L13505):
  (c1) On any nontrivial positive integer T-cycle of least period n, odd count
  K, minimum x_min, g = gcd(n, K), reduced coprime cell (p_0, k) := (n/g, K/g),
  and reduced margin eta' := p_0 - k theta > 0, charging the R >= 2 K - n
  unit-valuation odd positions (whose R distinct successors exceed 3 x_min / 2)
  yields
    x_min < (p_0 + k) / (9 ln 2 * eta').
  (c2) Combining (c1) with one-sided determinant-1 mediant enumeration through
  p_0 >= 2^128 and L328 for the tail (eliminating L13505(b) and CF-8228) gives
  the certified lower bounds (all strictly rounded down):
  - Unconditional (L13628(1a): x_min >= 2^24, eta < 0.99254): first surviving
    reduced cell advances from (19457, 12276) to (20511, 12941) (G_U = 3568),
    raising the one-sided DEN acceptance floors from L13740(d1)'s 465.1,
    11.12, 0.00635 to p_0 / log_2(2 g p_0) > 756.1656 (minimized at
    (20511, 12941, 3568)), p_0 / (log_2(2 g p_0))^2 > 26.0651, and
    p_0 / (log_2(2 g p_0))^4 > 0.0274 (both minimized at (24727, 15601,
    37812)). (Separately, L13761 pushes the full global unconditional DEN
    floor to 3,611 via a 1.45 * 10^9 descent sieve and odd-state packing.)
  - Under (H68) (L13628(1b): x_min >= 2^68, eta < 0.15091): first surviving
    cell (114208327604, 72057431991) (G_U = 18981115427), raising L13740(d2)'s
    floors to > 1588947345.4667 (d = 1), > 22106563.6773 (d = 2), and
    > 4279.0238 (d = 4).
  - Under (H71) (L13628(1c): x_min >= 2^71, eta < 0.13363): first surviving
    cell (114208327604, 72057431991) (G_U = 16807676460), raising the floors
    to > 1592835310.1734 (d = 1), > 22214880.2855 (d = 2), and > 4321.0588
    (d = 4).
  (c3) Exact matched-cell (27, 17) Pade-divisor negative controls
  (D = 2^27 - 3^17 = 5077565): for the hypergeometric Pade polynomials
  P_(N,p,q)(z), Q_(N,p,q)(z), at Place 2 (N = 8, (p, q) = (3, 2)) the joint
  coefficient contents are 5 at both adjacent degrees p = 3 and p = 4, yet the
  primitive words with ones at {0, ..., 16} and at ({0, ..., 16} \ {1}) U {20}
  have reduced cycle denominators 5077565 (5 | q) and 1015513 (5 nmid q); at
  Place 3 (N = 9, (p, q) = (2, 5)) the contents are 7 and 14, yet
  2^27 - 3^17 == 3 (mod 7) (coprime to D, acting as a unit in L13740(a)'s
  quotient R / beta R ~= Z/D Z); at (N, p, q, ell) = (9, 4, 1, 5), base-degree
  defect 2 holds yet Q_(9, 5, 1)(z) = 6 + 4 z is nonzero mod 5 at both z = -8
  and z = 9; and any unnormalized full floor word 2^n y = 3^k x + C (k >= 3,
  n <= V_k <= 2 k) has C >= 3^(k - 1), forcing (log_2 C) / n >= theta / 3 =
  0.528320... > 1/2 > 0.4591.
  [map: odd map U / shortcut T]
status: proved
tier: 0
depends_on:
  - L328
  - L13628
  - L13739
  - L13740
  - L13751
  - L13760
created: 2026-12-10T07:25:39Z
updated: 2026-12-10T07:25:39Z
---

# theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_proof|_proof]]: Proof of L13765: sharp y >= 2^53 shell-credit certificate and stopped-martingale 3-block ballot bound E_y(D) <<_y 2^(h D)/sqrt(1 + D) for L13751; growing-support s = floor(sqrt(n/(256 ell))) backward-recurrence avoidance, r-companion LCM denominator floor, and zero-import t_0 U + L cells under the 1.46 and L13760 envelopes for L13739; and unit-valuation charge R >= 2 K - n, one-sided mediant DEN spine, and (27, 17) Pade negative controls for L13740.

[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 1024-bit flint.arb verification suite for L13765 certifying the sharp y >= 2^53 credit cutoff, ballot injection and stopped-moment identities, growing-support companion budgets at n = 114208327604 (s = 3,426), one-sided mediant DEN floors (756.1656 / 1.5889e9 / 1.5928e9) with L328 tail, and (27, 17) Pade-divisor and Syracuse negative controls.

***

**Three quantitative cycle-frontier upgrades advance `L13751`, `L13739`, and `L13740`: the elementary distinct-depth ballot bound improves to $E_y(D) \ll_y 2^{h D}/\sqrt{1 + D}$ (extending density-$1$ clearance to $h^{-1}\log_2 k + c\log_2\log_2 k$ for $c < 1/(2 h)$) while the unconditional first-arrival two-total equivalence threshold drops sharply from $2^{319}$ to $y \ge 2^{53}$; the signed dual-vector obstruction extends from support $6$ to $\lfloor \sqrt{n / (256 \lceil \log_2(2 n) \rceil)} \rfloor$ (`3,426` at $n = 114208327604$) with zero-import $\log_2 q = n - (\frac{7}{6} + o(1)) n^{2/3}$ under both the `1.46` and `L13760` (`57/40`) height envelopes; and charging $R \ge 2 K - n$ unit-valuation odd steps tightens `L3(iii)` to $x_{\min} < (p_0 + k)/(9 \ln 2 \, \eta')$, advancing the first unconditional reduced cell to `(20511, 12941)` and lifting the `L13628`-plus-`L328` linear `DEN` floor from `465.1` to `756.1656` (dropping `L13505`), paired with exact `(27, 17)` Padé-divisor negative controls.**

## Statement

Use the odd Collatz map $U(x) = \operatorname{oddpart}(3 x + 1)$ and shortcut
map $T(x) = x/2$ ($x$ even), $(3 x + 1)/2$ ($x$ odd) on positive
odd-denominator rationals and positive integers, with $\theta := \log_2 3$,
$p := 1/\theta$, and
$h := H_2(p) = -p \log_2 p - (1 - p)\log_2(1 - p) = 0.949955...$.

- **(a) `L13751` (`L8138`) upgrades — sharp $y \ge 2^{53}$ threshold and elementary ballot clearance (zero-import).**
  In the floor-word conventions of
  [[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751]]
  (fixed odd endpoint $y \ge 1$, odd depth $k \ge 1$, total halvings $n$,
  excess $d = n - \theta k > 0$, distinct-depth count $E_y(D)$ for $d \le D$,
  $V_k := \lfloor k \log_2(3 + 1/y) \rfloor$, least odd first-arrival floor
  source $\omega_y(k)$):
  - **(a1) Sharp $y \ge 2^{53}$ threshold.** For every odd $y \ge 2^{53}$
    (bit length $L \ge 54$, improving `L13751(e2)` from $2^{319}$), every
    first-arrival floor word from odd $x$ to $y$ (including one simple first
    return from $x = y$ omitting terminal $y$) satisfies
    $0 < n - \log_2(3^k x / y) < 1$, hence
    $n = \lfloor \log_2(3^k x / y) \rfloor + 1$ and
    $n \le V_k \iff 3^k x < y 2^{V_k}$ (equivalently
    $3^k \omega_y(k) < y 2^{V_k}$). At $L = 54$, the shell-credit numerator is
    $2.003545... < 2.01 < 3 \ln 2$, whereas at $L = 53$ ($y \ge 2^{52}$) it is
    $2.101916... > 3 \ln 2$, so $y \ge 2^{53}$ is sharp for this shell-sum
    certificate.
  - **(a2) Elementary stopped-martingale ballot bound.** Elementarily and
    period-independently (improving `L13751(b1)` by $(1 + D)^{5/2}$), for every
    fixed odd $y \ge 1$ and all $D \ge 0$,
    $E_y(D) \ll_y 2^{h D} / \sqrt{1 + D}$. Consequently, for every fixed odd
    $y \ge 1$ and every fixed real $c < 1/(2 h) = 0.526340...$, the floor strip
    $0 < d \le h^{-1} \log_2 k + c \log_2\log_2 k$ is empty on a
    natural-density-$1$ set of odd depths $k$ (monotone for $k \ge 3$ when
    $c \ge 0$, and for large $k$ when $c < 0$). (The ineffective $\nu$-branch
    `L13751(b2)` retains its larger leading slope $1/\nu > 1/h$.)
- **(b) `L13739` growing-support, many-companion, and zero-import near-full-bit dual-vector obstruction (zero-import).**
  In the conventions of
  [[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739]]
  (length-$n$, weight-$K$ word $w$, $D = 2^n - 3^K > 0$, $\rho(w)$,
  $q(w) = D / \gcd(D, \rho(w))$, states $x_i = \rho(\sigma^i w)/D$, cleared
  numerators $X_i = q(w) x_i \in \mathbb{Z}$, height $H(x) = \log_2(x + 1)$):
  - **(b1) Growing simultaneous support and many-companion floor.** Fix
    $g \ge 1$ and take any sequence of coprime positive cells $(p_0, k)$ with
    $k \to \infty$ and $0 < p_0 - k\theta \to 0$. Put $n = g p_0$, $K = g k$,
    $D = 2^n - 3^K$, $\ell := \lceil \log_2(2 n) \rceil$,
    $r := \lfloor n^{1/3} \rfloor$, $s := \lfloor \sqrt{n / (256 \ell)} \rfloor$,
    and $M := \lfloor n / s \rfloor$. For all sufficiently large $n$, there is
    a primitive length-$n$, weight-$K$ word $w$ whose positive rational cycle
    satisfies `(V2)` at every point, maximal cyclic odd run $\le 7$,
    $x_{\min}(w) \to \infty$, $\log_2 \max_{\text{odd}} x_i \ge (9/100) n$,
    $q(w) \ge D^{1 - 1/r} 2^{-(r^2 - 1)/6}$, and $c \cdot X \ne 0$ with
    $v_2(c \cdot X) < M = o(n)$ for **every** nonempty signed vector
    $c \in \{-1, 0, 1\}^n$ with $1 \le |\operatorname{supp}(c)| \le s$
    (upgrading `L13739(a1)` from support `6` to $s$; at $n = 114208327604, K = 72057431991$,
    $s = 3426$ and $M = 33335764$).
  - **(b2) Zero-import near-full-bit sequence under the `1.46` and `L13760` envelopes.**
    Taking arbitrarily late upper convergents $U = (a, v)$ ($0 < e_U < 1/v$)
    and preceding lower convergents $L$ ($e_L < 0$) of $\theta$, setting
    $t_0 := \lceil (v^{-1/2} - e_L)/e_U \rceil$, and putting
    $(p_0, k) := t_0 U + L$ ($n = g p_0, K = g k$) produces coprime cells with
    $p_0 - k\theta \in [v^{-1/2}, v^{-1/2} + 1/v)$ and $v \le k$, yielding
    $\log_2 D = n - O_g(\log n)$ and, via `(b1)` with $r = \lfloor n^{1/3} \rfloor$,
    $\log_2 q(w) = n - (\frac{7}{6} + o(1)) n^{2/3}$ with zero Diophantine
    imports (and $\log_2 q(w) = n - O_g(n^{2/3})$ on original upper convergents
    when `L328` is also used). Moreover, because every maximal odd run has
    length $\le 7$, head height satisfies
    $H(x_{i + 1}) < H(x_i) + 7 \log_2(3/2)$ between successive true troughs
    (and shortcut run heads), so these rational cycles satisfy the `1.46`
    envelope once $x_{\min}(w) \ge 478$ and the stricter `57/40 = 1.425` upper
    height envelope of
    [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]]
    once $x_{\min}(w) \ge 794$ (with oscillation $1$ and restart floor $0$).
- **(c) `L13740` unit-valuation `DEN` spine upgrade and matched-cell Padé controls (`L13628` + `L328`, dropping `L13505`).**
  - **(c1) Unit-valuation charge.** On any nontrivial positive integer
    $T$-cycle of least period $n$, odd count $K$, minimum $x_{\min}$,
    $g = \gcd(n, K)$, reduced coprime cell $(p_0, k) := (n/g, K/g)$, and
    $\eta' := p_0 - k\theta > 0$, charging the $R \ge 2 K - n$ unit-valuation
    odd positions (whose $R$ distinct successors exceed $3 x_{\min}/2$) yields
    $x_{\min} < (p_0 + k) / (9 \ln 2 \, \eta')$.
  - **(c2) Sharp one-sided `DEN` acceptance constants (dropping `L13505`).**
    Combining `(c1)` with determinant-$1$ one-sided mediant enumeration through
    $p_0 \ge 2^{128}$ and
    [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
    on the tail certifies (all strictly rounded down):
    - *Unconditional (`L13628(1a)`: $x_{\min} \ge 2^{24}, \eta < 0.99254$):*
      first surviving cell advances from `(19457, 12276)` (`L13740(d1)`) to
      **`(20511, 12941)`** ($G_U = 3568$), lifting the one-sided linear,
      quadratic, and degree-$4$ `DEN` acceptance floors to **`756.1656`**
      (at `(20511, 12941, 3568)`), **`26.0651`**, and **`0.0274`** (both at
      `(24727, 15601, 37812)`), up from `465.1`, `11.12`, `0.00635` with zero
      reliance on `L13505`. *(Separately,
      [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761]]
      pushes the full global unconditional `DEN` floor to `3,611` using a
      $1.45 \times 10^9$ descent sieve and odd-state packing.)*
    - *Under `(H68)` (`L13628(1b)`: $x_{\min} \ge 2^{68}, \eta < 0.15091$):*
      first surviving cell `(114208327604, 72057431991)` ($G_U = 18981115427$),
      lifting `L13740(d2)` to **`1588947345.4667`**, **`22106563.6773`**, and
      **`4279.0238`** (up from `1.3583e9`, `1.6155e7`, `2285.2`).
    - *Under `(H71)` (`L13628(1c)`: $x_{\min} \ge 2^{71}, \eta < 0.13363$):*
      first surviving cell `(114208327604, 72057431991)` ($G_U = 16807676460$),
      lifting the floors to **`1592835310.1734`**, **`22214880.2855`**, and
      **`4321.0588`** (up from `1.3611e9`).
  - **(c3) Matched-cell `(27, 17)` Padé-divisor negative controls.** For
    $D = 2^{27} - 3^{17} = 5077565$ and hypergeometric Padé polynomials
    $P_{N, p, q}, Q_{N, p, q}$: at Place 2 ($N = 8, (p, q) = (3, 2)$) the joint
    contents are `5` at adjacent degrees $p = 3, 4$, yet the primitive words
    with ones at $\{0, \dots, 16\}$ and at $(\{0, \dots, 16\} \setminus \{1\}) \cup \{20\}$
    have reduced denominators `5077565` (`5 | q`) and `1015513` (`5 nmid q`);
    at Place 3 ($N = 9, (p, q) = (2, 5)$) contents are `7` and `14` while
    $D \equiv 3 \pmod 7$ (a unit in `L13740(a)`'s quotient
    $R / \beta R \cong \mathbb{Z}/D\mathbb{Z}$); at $(N, p, q, \ell) = (9, 4, 1, 5)$
    base-degree defect `2` holds yet $Q_{9, 5, 1}(z) = 6 + 4 z$ is nonzero mod
    `5` at both $z = -8$ and $z = 9$; and every unnormalized full floor word
    $2^n y = 3^k x + C$ ($k \ge 3, n \le V_k \le 2 k$) has $C \ge 3^{k - 1}$,
    forcing $(\log_2 C)/n \ge \theta/3 = 0.528320... > 1/2 > 0.4591$.

The complete proof is on [the proof page](_proof.md).

## What it says

This claim delivers sharp upgrades across all three cycle-frontier cards
`L13751`, `L13739`, and `L13740`:

1. **Tighter floor-word clearance and a $2^{266}\times$ lower equivalence threshold (`L13751`).**
   Replacing crude shell counting by the exact affine rearrangement bound
   $T^\ell(z) < 3^a + (3/2)^a$ and an explicit $t = 5/3$ Chernoff tail cuts the
   unconditional first-arrival equivalence threshold from $2^{319}$ down to
   sharp $y \ge 2^{53}$ (`(a1)`). Replacing the union bound over bad states by
   a stopped-martingale ballot bound, a three-block Fourier local CLT, and a
   shell-dependent arrival-depth cost $1 + L(L - \ell + 1)$ removes a full
   $(1 + D)^{5/2}$ factor from `L13751(b1)`, breaking past the critical slope
   $h^{-1} \log_2 k$ by $+ c \log_2\log_2 k$ ($c < 1/(2 h)$) completely
   elementarily (`(a2)`).
2. **Sub-linear support and near-full-bit denominators on `(V2)` rational cycles (`L13739`).**
   Clause `(b)` lifts the bounded-support signed dual-vector barrier of
   `L13739(a1)` from constant support `6` to growing support
   $\Omega(\sqrt{n / \log n})$ (`3,426` at `n = 114208327604`), replaces the
   two-companion $\sqrt{D}$ floor by an $r$-companion LCM bound reaching
   $\log_2 q = n - (\frac{7}{6} + o(1)) n^{2/3}$ with zero Diophantine imports,
   and confirms that these rational counterexamples also satisfy both the
   `1.46` two-run height envelope and the stricter `57/40` four-circuit
   envelope of `L13760`.
3. **Zero-cost tightening of `L3(iii)` and Padé-divisor negative controls (`L13740`).**
   Charging the $R \ge 2 K - n$ rising positions directly tightens `L3(iii)` by
   `13.83%`, upgrading every `L13740(d)` `DEN` acceptance floor (to `756.1656`,
   `1.5889e9`, `1.5928e9`) while dropping `L13505(b)` and CF-$8228$ completely.
   Because `(c1)` is purely algebraic, it stacks directly on top of any state
   floor (`L13628` here; `L13761` pushes the global unconditional floor further
   to `3,611` using a dedicated $1.45 \times 10^9$ sieve and odd-state packing).
   Clause `(c3)` exhibits exact `(27, 17)` negative controls explaining why
   cell-level Padé prime divisors do not supply a word-dependent `DEN` floor
   and why single-degree Kummer defect `2` does not guarantee divisibility at
   adjacent degree $p + 1$.

## What it does not give

- **No proof of `L8138`, `DEN`, or `L526`.** Clause `(a)` sharpens the
  elementary branch of `L13751` without clearing all depths or improving the
  ineffective $\nu$-slope $1/\nu$; Clause `(b)` obstructs growing-support
  rational-word tests while remaining consistent with `DEN`; Clause `(c)`
  relaxes the `DEN` acceptance constants without proving a general denominator
  floor on primitive window words.
- **Conditional `(H68)` and `(H71)` regimes.** Only the `(H68)` and `(H71)`
  sub-bullets of `(c2)` assume `L13628(1b)` / `L13628(1c)`; Clauses `(a)`,
  `(b)`, `(c1)`, `(c3)`, and the unconditional `756.1656` row of `(c2)` are
  unconditional.

## What was on file and what is new

- **On file:** `L13751` gave `E_y(D) <<_y (1 + D)^2 2^(h D)` and two-total
  equivalence at $y \ge 2^{319}$; `L13739` gave the signed dual-vector
  obstruction for support $\le 6$ with $q \ge \sqrt{D}$; `L13740` gave the
  `DEN` spine floors `465.1` / `1.3583e9` / `1.3611e9` using `L3(iii)`,
  `L13628`, `L328`, CF-$8228$, and `L13505(b)`; and `L13760` gave the
  elementary `57/40` four-circuit height envelope.
- **New here:** sharp $y \ge 2^{53}$ threshold and elementary ballot bound
  $E_y(D) \ll_y 2^{h D}/\sqrt{1 + D}$ with $c \log_2\log_2 k$ clearance
  (`(a)`); growing support $s = \lfloor \sqrt{n / (256 \ell)} \rfloor$,
  $r$-companion floor $D^{1 - 1/r} 2^{-(r^2 - 1)/6}$, and zero-import
  $\log_2 q = n - (\frac{7}{6} + o(1)) n^{2/3}$ under both the `1.46` and
  `L13760` height envelopes (`(b)`); and the unit-valuation charge
  $R \ge 2 K - n$, `L13505`-free one-sided mediant `DEN` upgrades
  (`(20511, 12941)`, `756.1656`, `1.5889e9`, `1.5928e9`), and matched-cell
  `(27, 17)` Padé negative controls (`(c)`).

**The search behind "new".** Checked `wiki/lemmas.md` and `wiki/theory/g0_cycles/`
for `2^53`, `756.1656`, `20511`, `3426`, and `9 ln 2`; no existing claim card
records these upgrades or the `(27, 17)` Padé negative controls.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (tier 0)]]
  supplies the floor-word definitions and baseline clauses `(b1)` and `(e2)`
  upgraded in Clause `(a)`.
- [[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]]
  supplies the `(V2)` rational-word dual-vector framework upgraded in Clause `(b)`.
- [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
  supplies the `57/40 = 1.425` four-circuit upper height envelope satisfied by
  the rational counterexamples in Clause `(b2)`.
- [[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (tier 0)]]
  supplies the Kummer quotient $R / \beta R \cong \mathbb{Z}/D\mathbb{Z}$
  (`L13740(a)`) and baseline `DEN` spine (`L13740(d)`) upgraded and contrasted
  in Clause `(c)`.
- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  supplies the minimum-state and cycle-margin pairs `(2^24, 0.99254)`
  (`L13628(1a)`), `(2^68, 0.15091)` (`L13628(1b)`), and `(2^71, 0.13363)`
  (`L13628(1c)`) consumed in Clause `(c2)`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies $\eta' > 1 / (360 k^{133/10})$ for the $p_0 \ge 2^{128}$ infinite
  tail in Clause `(c2)` (and optional upper-convergent remark in `(b2)`).

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/evidence/main.py
```

Both default and `--quick` modes finish in under two seconds using exact Python
integers, `Fraction`, and 1024-bit `flint.arb` ball arithmetic.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Establish an arithmetic separator between integer cycles ($q = 1$) and
  the growing-support `(V2)` rational cycles of Clause `(b)`, or prove a
  word-dependent denominator floor meeting the acceptance thresholds of
  Clause `(c)` and
  [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761]],
  toward [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
