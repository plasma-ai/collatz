---
name: theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations
desc: |
  Non-circular fixed-endpoint floor word bounds J_y(D) <= y(3y+1) 2^D and
  O((3y+1) y^beta 2^D (1 + log_2(y 2^D))^6) (beta = h < 0.949956 elementary,
  nu < 0.9273 via L13583); density-1 clearance through c log_2 k (c < 1.0784)
  and uniform C < 0.23527; congruence collapse, restricted-head (y <= M^(5/3))
  pairs O(M^0.081705) / O(M^0.09636), all-cycle pairs << M^(25nu/6); and
  unconditional two-total equivalence (y >= 2^319), 2^32 empty strips, and
  first floor violation (61, 34, 63).
tags: []
sources: []
id: L13751
statement: |
  Use the odd Collatz map U(x) = oddpart(3x + 1) (equivalently the shortcut map
  T(x) = x/2 for even x and (3x + 1)/2 for odd x) on positive odd integers. Put
  s := log_2 3, p := 1/s, h := H_2(p) = -p log_2 p - (1 - p) log_2(1 - p) =
  0.949955... < 0.949956, nu := 46363840400337/50000000000000 = 0.92727680800674
  (L13583), and alpha_y := log_2(1 + 1/(3y)). For a fixed odd endpoint y >= 1,
  a floor word of odd depth k >= 1 and valuation total n has odd source x = x_0,
  x_k = y, all phases x_i >= y (0 <= i <= k), and excess d := n - s k > 0. Let
  J_y(D) count all floor words into y with d <= D (D >= 0), E_y(D) count the
  distinct depths k >= 1 admitting at least one such word,
  V_k := floor(k log_2(3 + 1/y)), R_k := ceil(y 2^(V_k) / 3^k), and
  omega_y(k) be the least odd source of a length-k first-arrival floor word
  into y (infinity if none).
  (a) NON-CIRCULAR AND IMPROVED UNIFORM FIXED-ENDPOINT WORD BOUNDS:
  (a1) Uniformly over all odd y >= 1 (periodic or nonperiodic, with zero
  dependence on any unknown period P or lap excess eta) and all D >= 0,
  J_y(D) <= y(3y + 1) 2^D (and J_y(D) <= y 2^D if y has no floor-admissible
  positive return). By contrast, on the 3x - 1 map at any cycle minimum with
  negative lap excess (such as y = 5 or y = 17), first-digit pumping
  x'_0 = (4^h (3 x_0 - 1) + 1)/3 populates the positive bottom strip 0 < d < 2
  at every sufficiently large depth k.
  (a2) With X := y 2^D, J_y(D) << (3y + 1) y^beta 2^D (1 + log_2 X)^6 holds
  with beta = h < 0.949956 (elementary, effective absolute constant) and with
  beta = nu < 0.9273 via L13583 and L13533(c) (ineffective absolute constant),
  giving J_y(D) = O_D(y^1.9273) at fixed D (omitting the factor 3y + 1 whenever
  y has no floor-admissible positive return).
  (b) DISTINCT-DEPTH BOUNDS AND DENSITY-1 / UNIFORM CLEARANCE:
  (b1) Elementarily, E_y(D) <<_y (1 + D)^2 2^(h D) (effective, period-independent),
  so for every fixed odd y and every c < 1/h = 1.0526808586..., the floor strip
  0 < d <= c log_2 k is empty on a natural-density-1 set of depths k.
  (b2) Transferring the local estimates (2.1)-(2.2) of L13583 (with ineffective
  constant from L13533(c)), E_y(D) <<_y (1 + D)^2 2^(nu D), extending density-1
  clearance to every c < 1/nu = 1.0784266266... (in particular c < 1.0784).
  (b3) Uniformly as y -> infinity, for every fixed 0 < a < 1 and
  0 < C < 3(1/nu - 1) = 0.2352798798... (in particular C < 0.23527), with
  H := floor(C y ln y), the proportion of depths k in [a H, H] admitting a
  first-arrival source x < R_k (with or without floor) tends to 0 as
  y -> infinity (ineffective constant from L13533(c)).
  (c) CONGRUENCE COLLAPSE, RATIONAL COUNTERFAMILY, RESTRICTED-HEAD PAIRS, AND
  OCTAVE ARC BOUND:
  (c1) Along any primitive lap of period P, total N, and suffix residuals
  R_r := 2^(N - A_r) y - 3^(P - r) x_r - c C(w_r), we have R_r = 2^(a_r) R_(r+1),
  collapsing all shorter suffix congruences to one equation modulo powers of 2
  and 3; an r-step head prescribes one residue class modulo 2^(A_r + 1). For
  every prime P >= 5, the balanced word A_i = floor(i ceil(s P) / P) defines a
  primitive positive rational cycle with eta < 1 and y eta > P / 6.
  (c2) Put m := floor(log_2 M) (M >= 2). By L328, the number of primitive
  integer cycle pairs (P, y) with M <= P < 2 M, 1 < y <= Y, and at most
  b in [0, m] indices 1 <= r <= m having U^r(y) >= 2 y is at most
    256 m^15 + (1 + 2^b Y / 3^m) sum_(i=0)^b binom(m, i) 4^i.
  For Y = M^(5/3), this gives O(M^(5/3 - s)) = O(M^0.081704...) for b = 0 and
  O(M^0.09636) for b = floor(m / 1024) (since 5/3 - s + 15/1024 = 0.096352...
  < 0.09636).
  (c3) Elementarily (with no linear forms), any simple odd arc of t steps
  staying in [y, 2y) (y > 1) satisfies t <= 2 ceil(log_3 y), hence
  m + 1 - b <= (b + 1)(2 ceil(log_3 y) + 1) when at most b steps exceed 2y.
  On the rational control 3811/29 at M = 8192 (D_13 = 8.597059), the exact
  longest free run is 26 (867 free candidates) and the exact longest anchored
  run is 18 (attained on laps 200..220; 73 anchored candidates on laps
  200..272).
  (d) UNCONDITIONAL ALL-CYCLE PAIR BOUND AND MULTIPLICITY OBSTRUCTION:
  Putting Delta_M := min_(M <= j < 2 M) (ceil(s j) - s j), combining L13628
  with exact-nu strong induction (from L13583 and L13533(c)) yields
  #{(P, y) realized by a primitive nontrivial integer cycle : M <= P < 2 M}
  << Delta_M^(-nu), and substituting L13505(b) (Delta_M >> M^(-25/6)) yields
  #{(P, y) : M <= P < 2 M} << M^(25 nu / 6) with exact exponent
  25 nu / 6 = 3.86365336669475 (ineffective constant). Conversely, a sparse
  sequence of upper convergent denominators P with floor(P^(1/4)) formal
  odd-unit minima in [2/delta, 3/delta] satisfies all scalar cycle-margin
  budgets (sum eta < 0.99254, tail O(Z^(-3/4)), count O(Z^(1/4))) while
  admitting > P^0.10555 minima at one period.
  (e) TWO-TOTAL GAP EQUIVALENCE, y >= 2^319 THRESHOLD, 2^32 EMPTY STRIPS, AND
  UNCONDITIONAL FIRST FLOOR VIOLATIONS:
  (e1) First-digit pumping x |-> 4 x + 1 shows a floor word with n <= V_k
  exists iff one exists with n in {V_k - 1, V_k}; if every odd unit y > 1
  has unbounded all-arrival floor gaps (no floor word with n <= V_k), then
  no nontrivial positive integer cycle exists (L526).
  (e2) For every odd y >= 2^319 (bit length L >= 320), every first-arrival
  floor word satisfies n = floor(log_2(3^k x / y)) + 1, so n <= V_k iff
  3^k omega_y(k) < y 2^(V_k).
  (e3) Exhaustive C++17 census below 2^25 plus the exhaustive 471-step halving
  sieve on [2^25, 2^32) certifies zero floor words in 0 < d <= alpha_y k for
  all 1 <= k <= H at the six endpoints (y, H) in {(7, 330), (19, 827),
  (41, 1681), (1063, 48518), (3077, 130616), (4541, 187456)}.
  (e4) Exhaustively over all odd units y > 1 and 1 <= k <= 34 (1,370 trials;
  ymax(34) = 146), there are zero ordinary floor violations for 1 <= k <= 33
  and the unique global first ordinary floor violation is (y, k, x) =
  (61, 34, 63) (R = 66, n = V = 54, deficit 0.0671... bits). Further exact
  floor violations occur at (23, 35, 31) (R = 34, n = V = 56, deficit
  0.1332... bits), (23, 37, 27) (R = 30, n = V = 59), (5, 37, 47) (first
  violation at y = 5, R = 52, n = V = 62), and the deep terminating witness
  (5, 582, 3743559068799) (R = 66,020,000,842,755,193, n = 962 <= 976 = V,
  deficit 14.1062... bits, 583 odd steps / 1549 ordinary steps to 1; existence
  only, with no minimality claim on omega_5(582)). [map: odd map U / shortcut T]
status: proved
tier: 0
depends_on:
  - L328
  - L13505
  - L13533
  - L13583
  - L13628
created: 2026-12-10T01:26:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_proof|_proof]]: Proof of L13751: period-independent and improved uniform fixed-endpoint floor word bounds, elementary and L13583-transferred distinct-depth and intermediate-window clearances, congruence rank collapse and restricted-head pair count with octave bound, unconditional M^(25 nu / 6) all-cycle pair bound and multiplicity obstruction, and unconditional two-total gap equivalence (y >= 2^319), 2^32 empty-strip horizons, and first global floor violations.

[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, 256-bit flint.arb, and C++17 verification suite for L13751 certifying all analytic exponents, 3x - 1 pumping, congruence collapse, prime-P rational counterfamily, corrected 3811/29 anchored run 18, y >= 2^319 threshold, exhaustive 1,370-trial global first floor violation (61, 34, 63), deep 14.106-bit witness (5, 582, 3743559068799), and exhaustive 2^32 C++17 empty-strip horizons across six endpoints.

***

**Period-independent floor word bounds $J_y(D) \le y(3y + 1) 2^D$ and $O((3y + 1) y^\beta 2^D (1 + \log_2(y 2^D))^6)$ ($\beta = h < 0.949956$ elementary; $\beta = \nu < 0.9273$ via `L13583`) yield density-1 clearance through $c \log_2 k$ for $c < 1/\nu = 1.0784...$ ($c < 1.0526...$ elementary) and uniform intermediate-window clearance for $C < 0.23527$; suffix congruences collapse to a single equation while restricted-head cycle pairs with $y \le M^{5/3}$ number $O(M^{5/3 - s})$ / $O(M^{0.09636})$ and all cycle pairs number $O(M^{25\nu/6})$; and the unconditional two-total core certifies the $y \ge 2^{319}$ equivalence threshold, six $2^{32}$ empty-strip horizons, the unique global first ordinary floor violation `(61, 34, 63)`, `(23, 35, 31)`, and existence of the `14.106`-bit violation `(5, 582, 3743559068799)`.**

## Statement

Use the odd Collatz map $U(x) = \operatorname{oddpart}(3 x + 1)$ (equivalently
shortcut $T(x) = x/2$ for even $x$, $(3x + 1)/2$ for odd $x$) on positive odd
integers. Put $s := \log_2 3$, $p := 1/s$, $h := H_2(p) = 0.949955... < 0.949956$,
$\nu := 46363840400337/50000000000000 = 0.92727680800674$
([[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]),
and $\alpha_y := \log_2(1 + 1/(3 y))$. For a fixed odd endpoint $y \ge 1$, a
floor word of odd depth $k \ge 1$ and total halvings $n$ has odd source
$x = x_0$, $x_k = y$, $x_i \ge y$ ($0 \le i \le k$), and excess
$d := n - s k > 0$. Let $J_y(D)$ count floor words with $d \le D$ ($D \ge 0$),
$E_y(D)$ count distinct depths $k \ge 1$ with at least one such word,
$V_k := \lfloor k \log_2(3 + 1/y) \rfloor$,
$R_k := \lceil y 2^{V_k} / 3^k \rceil$, and $\omega_y(k)$ be the least odd
source of a length-$k$ first-arrival floor word into $y$ ($\infty$ if none).

- **(a) Non-circular and improved uniform fixed-endpoint word bounds.**
  - **(a1)** Uniformly for all odd $y \ge 1$ (independent of any unknown period
    $P$ or lap excess $\eta$) and all $D \ge 0$, $J_y(D) \le y(3y + 1) 2^D$
    (and $J_y(D) \le y 2^D$ when $y$ has no floor-admissible positive return).
    By contrast, on $3 x - 1$ at any cycle minimum with negative lap excess
    (e.g. $y = 5, 17$), pumping $x'_0 = (4^h(3 x_0 - 1) + 1)/3$ occupies
    $0 < d < 2$ at every sufficiently large depth $k$.
  - **(a2)** With $X := y 2^D$,
    $J_y(D) \ll (3y + 1) y^\beta 2^D (1 + \log_2 X)^6$ holds with
    $\beta = h < 0.949956$ (elementary, effective) and with
    $\beta = \nu < 0.9273$ via `L13583` and
    [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (c)]]
    (ineffective), giving $O_D(y^{1.9273})$ at fixed $D$ (omitting $3y + 1$
    when $y$ has no floor-admissible return).
- **(b) Distinct-depth bounds and density-1 / uniform clearance.**
  - **(b1)** Elementarily, $E_y(D) \ll_y (1 + D)^2 2^{h D}$, so for every fixed
    odd $y$ and every $c < 1/h = 1.0526808586...$, the floor strip
    $0 < d \le c \log_2 k$ is empty on a density-1 set of depths $k$.
  - **(b2)** Via `L13583` `(2.1)–(2.2)` and `L13533(c)` (ineffective),
    $E_y(D) \ll_y (1 + D)^2 2^{\nu D}$, extending density-1 clearance to every
    $c < 1/\nu = 1.0784266266...$ (in particular $c < 1.0784$).
  - **(b3)** Uniformly as $y \to \infty$, for every fixed $0 < a < 1$ and
    $0 < C < 3(1/\nu - 1) = 0.2352798798...$ ($C < 0.23527$), with
    $H := \lfloor C y \ln y \rfloor$, the proportion of depths $k \in [a H, H]$
    with a first-arrival source $x < R_k$ (with or without floor) tends to $0$
    as $y \to \infty$ (ineffective constant from `L13533(c)`).
- **(c) Congruence collapse, rational counterfamily, restricted-head pairs, and octave arc bound.**
  - **(c1)** Along a primitive lap of period $P$ and total $N$, the suffix
    residuals $R_r := 2^{N - A_r} y - 3^{P - r} x_r - c C(w_r)$ satisfy
    $R_r = 2^{a_r} R_{r + 1}$, so all shorter suffix congruences collapse to
    one equation; an $r$-step head fixes one residue class modulo $2^{A_r + 1}$.
    For every prime $P \ge 5$, the balanced word $A_i = \lfloor i \lceil s P \rceil / P \rfloor$
    yields a primitive positive rational cycle with $\eta < 1$ and $y \eta > P / 6$.
  - **(c2)** Put $m := \lfloor \log_2 M \rfloor$ ($M \ge 2$). By
    [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], primitive
    integer cycle pairs $(P, y)$ with $M \le P < 2 M$, $1 < y \le Y$, and at
    most $b \in [0, m]$ indices $1 \le r \le m$ having $U^r(y) \ge 2 y$ number
    at most $256 m^{15} + (1 + 2^b Y / 3^m) \sum_{i = 0}^b \binom{m}{i} 4^i$.
    At $Y = M^{5/3}$, this gives $O(M^{5/3 - s}) = O(M^{0.081704...})$ ($b = 0$)
    and $O(M^{0.09636})$ ($b = \lfloor m / 1024 \rfloor$, since
    $5/3 - s + 15/1024 = 0.096352... < 0.09636$).
  - **(c3)** Elementarily, any simple odd arc of $t$ steps inside $[y, 2y)$
    ($y > 1$) satisfies $t \le 2 \lceil \log_3 y \rceil$ (hence
    $m + 1 - b \le (b + 1)(2 \lceil \log_3 y \rceil + 1)$ with $b$ excursions
    $\ge 2 y$). On the rational control `3811/29` at $M = 8192$
    ($D_{13} = 8.597059$), the exact longest free run is `26` (`867` free
    candidates) and the exact longest anchored run is **`18`** (attained on
    laps `200..220`; `73` anchored candidates on laps `200..272`).
- **(d) Unconditional all-cycle pair bound and multiplicity obstruction.**
  Setting $\Delta_M := \min_{M \le j < 2 M} (\lceil s j \rceil - s j)$,
  combining
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
  with exact-$\nu$ strong induction (`L13583`, `L13533(c)`) gives
  $\#\{(P, y) : M \le P < 2 M\} \ll \Delta_M^{-\nu}$, and substituting
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]]
  gives $\#\{(P, y) : M \le P < 2 M\} \ll M^{25 \nu / 6}$ with exact exponent
  $25 \nu / 6 = 3.86365336669475$ (ineffective constant). Conversely, a sparse
  sequence of upper convergent denominators $P$ with $\lfloor P^{1/4} \rfloor$
  formal odd-unit minima in $[2/\delta, 3/\delta]$ meets all scalar
  cycle-margin budgets while permitting $> P^{0.10555}$ minima at a single $P$.
- **(e) Unconditional two-total equivalence, $y \ge 2^{319}$ threshold, $2^{32}$ empty strips, and first floor violations.**
  - **(e1)** First-digit pumping $x \mapsto 4 x + 1$ shows a floor word with
    $n \le V_k$ exists if and only if one exists at $n \in \{V_k - 1, V_k\}$;
    unbounded all-arrival floor gaps at every odd unit $y > 1$ imply
    [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
  - **(e2)** For every odd $y \ge 2^{319}$ ($L \ge 320$), every first-arrival
    floor word satisfies $n = \lfloor \log_2(3^k x / y) \rfloor + 1$, so
    $n \le V_k \iff 3^k \omega_y(k) < y 2^{V_k}$.
  - **(e3)** Exhaustive C++17 census below $2^{25}$ plus the $471$-step halving
    sieve on $[2^{25}, 2^{32})$ certifies zero floor words in
    $0 < d \le \alpha_y k$ for all $1 \le k \le H$ at `(7, 330)`, `(19, 827)`,
    `(41, 1681)`, `(1063, 48518)`, `(3077, 130616)`, and `(4541, 187456)`.
  - **(e4)** Exhaustively over all odd units $y > 1$ and $1 \le k \le 34$
    (`1,370` trials, `ymax(34) = 146`), there are zero floor violations for
    $1 \le k \le 33$ and the unique global first ordinary floor violation is
    `(61, 34, 63)` ($R = 66, n = V = 54$, deficit `0.0671...` bits). Further
    exact floor violations occur at `(23, 35, 31)` ($R = 34, n = V = 56$,
    deficit `0.1332...` bits), `(23, 37, 27)` ($R = 30, n = V = 59$),
    `(5, 37, 47)` ($R = 52, n = V = 62$, first at $y = 5$), and the deep
    terminating violation `(5, 582, 3743559068799)` ($R = 66{,}020{,}000{,}842{,}755{,}193$,
    $n = 962 \le 976 = V$, deficit `14.1062...` bits, `583` odd steps / `1549`
    ordinary steps to $1$; existence only).

The complete proof is on [the proof page](_proof.md).

## What it says

This claim packages the non-circular excess-clearance machinery, restricted-head
and all-cycle pair bounds, and exact finite two-total obstructions around the
unit-return lane of
[[theory/models_computation/unit_return_trace/L8138_integer_light_subsequence/_index|L8138]]
and
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:

1. **Period-independent clearance past $\log_2 k$ and quadratic savings in $y$.**
   Every lap through $y$ pays $\eta \ge \alpha_y$, removing all circularity in
   the word count $J_y(D)$, while first-drop good-block stopping pushes the
   uniform $y$-dependence from $O_D(y^2)$ down to $O_D(y^{1.9273})$ and clears
   a density-1 set of depths up to $c \log_2 k$ ($c < 1.0784$) and intermediate
   windows $[a H, H]$ up to $C y \ln y$ ($C < 0.23527$).
2. **Exact separation between restricted-head counts and unrestricted scalar budgets.**
   Suffix congruences collapse to a single residual ($R_r = 2^{a_r} R_{r+1}$),
   and balanced prime-$P$ rational cycles obstruct uniform $O(1/y)$ pinning.
   Restricting excursions above $2 y$ in the first $\lfloor \log_2 M \rfloor$
   steps drops the count of pairs with $y \le M^{5/3}$ to $O(M^{0.09636})$,
   whereas unrestricted all-cycle pair counting via `L13628` + `L13505(b)`
   sits at $M^{25 \nu / 6}$ and faces a formal multiplicity obstruction at
   sparse upper convergents.
3. **Concrete ordinary floor violations sharpen the two-total target.**
   While six endpoints have empty linear strips through $2^{32}$-covered
   horizons (up to $k = 187{,}456$ at $y = 4541$), ordinary terminating
   endpoints *do* violate the linear source floor — uniquely first at
   `(61, 34, 63)`, then `(23, 35, 31)`, and by over `14.106` bits at
   `(5, 582, 3743559068799)` — showing that only an *unbounded-depth* gap
   (never an all-depth emptiness) can hold at general terminating endpoints.

## What it does not give

- **No proof of `L8138` or `L526`.** Density-1 clearance at logarithmic or
  intermediate scales does not exclude the positive linear drift $\eta k / P$
  of a hypothetical cycle or establish unbounded gaps in $n \le V_k$ for every
  odd unit $y > 1$.
- **No minimality claim on $\omega_5(582)$ and no deep uncarded table passes.**
  Clause `(e4)` certifies the **existence** of the 14.106-bit floor violation
  at `(5, 582, 3743559068799)`; certifying its exact *minimality* as
  $\omega_5(582)$, or certifying passes at `y = 7` ($k = 333 \dots 600$) and
  `y = 19` ($k = 828 \dots 1500$) beyond the self-contained $2^{32}$ / $2^{25}$
  C++17 horizon, would require external stopping-time tables not held in the
  library and is explicitly omitted here.
- **Ineffective constants on the $\nu$ branch.** Every clause using `L13583`
  inherits an ineffective constant from `L13533(c)`; the elementary $\beta = h$
  branches (`(a1)`, `(a2)` elementary, `(b1)`, `(c)`, `(e)`) are fully
  effective.

## What was on file and what is new

- **On file:** `L13583` established the local high-odd-count estimates with
  $\nu = 46363840400337/50000000000000$ (using `L13533(c)`); `L13628`
  established $N = \lceil s P \rceil$ and the periodic-state recurrence;
  `L13505(b)` established $\Delta_M \gg M^{-25/6}$; and `L8138` / `L526` posed
  the open unit-return and no-cycle targets.
- **New here:** the period-independent word count $y(3y + 1) 2^D$ and uniform
  improved bound $O((3y + 1) y^\beta 2^D (1 + \log_2 X)^6)$; distinct-depth
  density-1 clearance up to $1/h$ and $1/\nu$ plus uniform intermediate-window
  clearance $C < 3(1/\nu - 1)$; congruence rank collapse, the prime-$P$
  rational counterfamily, restricted-head pair count `(1)`, octave arc bound,
  and exact `3811/29` anchored run `18`; the unconditional all-cycle pair bound
  $O(M^{25\nu/6})$ and formal multiplicity obstruction; and the unconditional
  two-total core ($y \ge 2^{319}$ threshold, six $2^{32}$ empty-strip horizons,
  global first violation `(61, 34, 63)`, `(23, 35, 31)`, and the `14.106`-bit
  witness `(5, 582, 3743559068799)`).

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies $\lceil s r \rceil - s r > (360 r^{133/10})^{-1}$ in Clause `(c2)`.
- [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0)]]
  supplies the one-sided lower bound $\Delta_M \gg M^{-25/6}$ (`L13505(b)`) in
  Clause `(d)`.
- [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
  supplies the ineffective Subspace-theorem threshold underlying `L13583` in
  the $\nu$-branches of Clauses `(a2)`, `(b2)`, `(b3)`, and `(d)`.
- [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 (tier 0)]]
  supplies the local high-odd-count estimates `(2.1)–(2.2)` at
  $\nu = 46363840400337/50000000000000$ in Clauses `(a2)`, `(b2)`, `(b3)`, and
  `(d)`.
- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  supplies $N = \lceil s P \rceil$ (`L13628(1a)`) and the periodic-state
  recurrence (`L13628(2a)`) in Clause `(d)`.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/evidence/main.py
```

Default (full) mode compiles and executes the two C++17 assets
(`assets/census.cpp` and `assets/descent.cpp`) in a temporary directory to
certify the complete $2^{32}$ empty-strip horizons across all six endpoints
alongside all exact integer, `Fraction`, and 256-bit `flint.arb` checks in
under ten seconds. Pass `--quick` to compile-check the C++17 assets and run all
analytic, control, global-first-violation (`1,370` trials), and witness checks
in under two seconds.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Establish unbounded depths $k$ with $\omega_y(k) \ge \lceil y 2^{V_k} / 3^k \rceil$
  for every nonreturning odd unit $y \ge 2^{319}$, or close the multiplicity
  obstruction on all-cycle pairs toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and
  [[theory/models_computation/unit_return_trace/L8138_integer_light_subsequence/_index|L8138]].
