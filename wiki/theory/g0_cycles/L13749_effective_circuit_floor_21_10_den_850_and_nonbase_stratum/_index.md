---
name: theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum
desc: |
  Four cycle-structure and denominator-spine theorems: effective circuit floor
  m > (21/10) ln K unconditionally for m >= 92 (and all nontrivial cycles
  conditional on Hercher Thm 23); subset concentration, bounded-descent < 26.4%,
  entropy/variance bounds, and F_1 > (2n)^802; nonbase stratum maxima through
  (260, 164) and global q = 5 scan <= 2^24; and unconditional linear DEN > 850,
  g < 1250 at (22619, 14271), and homogeneous phase-block integrals.
tags: []
sources:
  - Christian Hercher, There are no Collatz m-cycles with m <= 91,
    arXiv:2201.00406v3 (2023; J. Integer Seq. 26 (2023), Article 23.3.5),
    Theorem 23 (library/hercher_2023_no_mcycles_91/_index; conditional Clause
    (a2) only).
id: L13749
statement: |
  Use the shortcut map T(x) = x/2 (even numerator), (3x + 1)/2 (odd numerator)
  on positive rationals with odd denominator, put theta := log_2 3,
  beta := theta - 1 = log_2(3/2), L := ln 2, Z := 2^24 = 16,777,216, and
  W := 23 Z / 16 = 24,117,248. For a cycle of least period n, odd-step weight
  K, g := gcd(n, K), reduced cell (p, k) := (n/g, K/g), and m circuits with
  odd-run lengths a_i >= 1, odd-run heads x_i, and even-gap lengths b_i >= 1
  (1 <= i <= m), put h := log_2(x_min + 1), eta := n - K theta, X := 2^p,
  Y := 3^k, F_1 := X - Y, Delta := X^g - Y^g, L_nb := Delta / F_1, and
  q := Delta / gcd(Delta, rho(w)). Call a positive rational cycle (V2) when
  x_i + 1 >= 2^(a_i) at every head (automatic for positive integer cycles),
  and saturated when all cyclic substrings of its parity word of length
  floor(log_2 max x) + 1 are distinct.
  (a) EFFECTIVE CIRCUIT-COUNT FLOOR m > (21/10) ln K:
  (a1) Unconditionally (from L328 and L13510(a)), every nontrivial positive
  integer T-cycle with m >= 92 circuits in one least period satisfies
  m > (21/10) ln K.
  (a2) Conditional on Hercher (2023) Theorem 23 (that no nontrivial positive
  integer T-cycle has m <= 91 circuits), every nontrivial positive integer
  T-cycle satisfies m > (21/10) ln K.
  (b) SUBSET CONCENTRATION, BOUNDED-DESCENT FLOOR, ENTROPY/VARIANCE, AND
  CONDUCTOR THRESHOLD:
  (b1) On any positive (V2) cycle, every subset J of r >= 1 circuits with
  M := sum_(i in J) a_i satisfies M <= (1 - theta^(-r))(K + h/beta), and if
  b_i <= B for all i not in J (B >= 1), then
    M <= (1 - theta^(-r))[(1 - beta/B) K + h/beta + B^(-1) sum_(i in J) b_i].
  (b2) Every nontrivial positive integer T-cycle with b_i in {1, 2} for all i
  satisfies max_i a_i < (264/1000) K (already from L13628(1a)'s K >= 12,276,
  giving the exact rational ceiling 259866256/986385125 = 0.263453... < 0.264;
  sharpened under L13745(b)'s K >= 14,271 to 7242108549/27520434250 = 0.263153...).
  (b3) On any nontrivial positive integer T-cycle (K >= 2), the run-weight
  entropy H := -sum_(i=1)^m (a_i/K) log_2(a_i/K) is bounded below by the
  entropy of the majorizing vector v_j = P_j - P_(j-1) with
  P_j = min(1, (1 + c)(1 - theta^(-j))), c = (8 + 15 log_2 K)/(beta K), whose
  K -> infinity limit is -log_2(1 - theta^(-1)) + (log_2 theta)/beta = 2.573915...;
  if b_i <= B for all i and K >= 2, then
  H >= ((m - 1)/K) log_2 K > (beta/B - 1/K) log_2 K. If a_i <= A for all i and
  d_A := min_(1 <= j <= A) ||beta j|| > 0 (or b_i <= B and
  d'_B := min_(1 <= l <= B) beta ||l/beta|| > 0), then
  sqrt(Var(b)) + beta sqrt(Var(a)) >= sqrt(max(0, d_A^2 - (eta/m)^2)) (resp.
  with d'_B). The greedy (V2) family of L13578(b) with s = floor(m/25) attains
  the leading fraction 1 - theta^(-r) for every fixed r >= 1 and converges to
  the geometric entropy limit while x_min -> infinity and K -> infinity.
  (b4) Using L13745(b) (p >= 22,619), L13628(1a) (0 < eta < 1), and L328,
  every nontrivial positive integer T-cycle satisfies F_1 > (2 n)^802 (hence
  p / log_2(2 n) > 802), with exact borderline pairs (22619, 14271) (G = 6569,
  greatest e = 803), (23673, 14936) (G = 11207, e = 816), and (24727, 15601)
  (G = 38096, e = 802). Using L13740(d1) alone (p >= 19,457, without L13745)
  already yields F_1 > (2 n)^726 (borderline (19457, 12276), G = 2931, e = 726).
  (c) NONBASE-CANCELLATION STRATUM IDENTITY, MULTIPLICITY CAP, EXACT MAXIMA,
  AND GLOBAL q = 5 SCAN: Splitting a binary word w in W(n, K) into g blocks of
  width p, weights k_t, and carries c_t with e_0 = 0, e_(t+1) = e_t + k_t - k,
  E = max_(1 <= i <= g) e_i, f_t = 3^(E - e_(t+1)) c_t, and S_0 = sum f_t
  gives 3^E rho(w) = sum_(t=0)^(g-1) f_t X^t Y^(g-1-t). On the nonbase-cancellation
  stratum L_nb | rho(w) (equivalently q | F_1), writing W_0 = rho(w)/L_nb gives
  x_0 = W_0 / F_1, S_0 = g 3^E W_0 (mod F_1), exact base gcd
  d := gcd(F_1, S_0) = F_1 gcd(q, g) / q, and finite multiplicity cap
  g < (X/3)(1 + ln(g k)) < X(p + k + 2) for every primitive cycle on the
  stratum. Exhaustively over the stratum, the exact maxima of d across
  (primitive, saturated, (V2), saturated+(V2)) cycles are:
  (81, 51): (14303, 14303, 355, 355) [attained at 258481/14303];
  (108, 68): (355, 355, 71, 71) [911773/71515];
  (135, 85): (355, 355, 5, 5) [75851531/5077565];
  (130, 82): (24704292946849, 24704292946849, 24704292946849, 24704292946849)
  [1694275/17021]; and
  (260, 164): (851872170581, 851872170581, 44835377399, 44835377399)
  [952033685/9378571].
  Globally across all rays, every primitive positive rational T-cycle with
  q = 5 and x_min <= 2^24 (22,369,622 odd numerators a <= 5 * 2^24 with
  gcd(a, 15) = 1) is one of (a, n, K) in {(1, 3, 1), (19, 5, 3), (23, 5, 3),
  (187, 27, 17), (347, 27, 17)}, all with g = 1.
  (d) UNCONDITIONAL DEN > 850, MULTIPLICITY EXCLUSIONS, AND HOMOGENEOUS
  PHASE-BLOCK INTEGRALS:
  (d1) From L13628(1a) (x > Z) and L13745(a)-(b) (odd descent below Z on
  [17 Z / 16, 23 Z / 16], k >= 14,271, p >= 22,619), odd-donor lifting
  (2y - 1)/3 or (4y - 1)/3 fills the gap (Z, 17 Z / 16) for odd units mod 3
  and confirms x_i > W = 24,117,248 for every cycle state. Unit packing
  R(p, k) := 3 Z (p L - k ln 3) / k < K^(-1) sum Z/x_i <= U(K) := (Z/K)(2/W +
  (1/3) ln(1 + 3 K / W)) together with the 16-step parity word count forces
  unconditionally: g < 1250 for 14271 <= k < 14936 (in particular at
  (22619, 14271)), g < 5000 for 14936 <= k < 15601, and g < 11000 (g < 24000
  by unit packing alone) for 15601 <= k < 47468.
  (d2) Unconditionally, from (d1) for k < 47,468, L13628(1a) (eta < 1) for
  k >= 47,468, and L328 on the tail k >= 190,537 (where p >= 301,994
  gives > 1157.227 > 850 without L13505(b)), every nontrivial positive integer
  T-cycle satisfies p / log_2(2 g p) > 850. Hence any proved denominator floor
  log_2 q(w) >= c (n/g) - C log_2(2 n) on primitive positive-window words with
  C/c <= 850 unconditionally excludes all nontrivial positive integer T-cycles.
  (d3) In the homogeneous real-phase relaxation with integer e_i >= 1 and any
  measurable hole set H subset [1, 2), the m-step optimal block integral is
    L int_0^1 F_m^0(t) dt = 1/2 - (1/2) int_H du/u^2
                                - (1/2)(1 - 1/m) int_P du/u^2,
  where P := ([1, 4/3) cap (2/3) H) \ H, yielding exact values 1/2 (empty H),
  295/782 (H_B = [17/16, 23/16]), 1/4 + 1/(8 m) (H_T = [4/3, 2]),
  163/636 + 1/(8 m) (H_* = [4/3, 53/36] U [3/2, 2]), and 1/4 (full octave).
  At finite Z with additive +1, the exact affine optimum differs from the
  homogeneous value by at most (m - 1) V^+ / (6 Z L) (< 1.9 * 10^(-7) for
  m <= 16 at Z = 2^24 on empty and H_B) and within m / (3 Z L) (< 5 * 10^(-7))
  on H_T and H_*. Under ordinary-length verification cost, for every target
  cyclic integral I_* in (1/(4 L), 3/(8 L)), [4/3, b] U [3/2, 2] with
  b = (1/6 + 2 I_* L)^(-1) is uniquely cost-optimal; at b = 53/36 (cost 23/36
  octave, 77/144 new beyond H_B), 163/(636 L) + 4 k / (3 Z L) + 2/k < 0.371525
  < 0.372092 < R(22619, 14271). Finally, for any fixed r-edge odd-to-odd
  exponent word (D = 3^r, H_e = 2^(sum e_j), carry b with H_e x_(i+r) = D x_i
  + sigma b, sigma in {+1, -1}) on odd numerators over odd q coprime to 3,
  distinct visits from interval I to J are bounded by the count of integers
  n in I cap (H_e J - sigma q b)/D with n = (H_e - sigma q b) D^(-1) (mod 2 H_e)
  and 3 not dividing n. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L3
  - L328
  - L13510
  - L13578
  - L13628
  - L13740
  - L13745
created: 2026-12-10T01:14:03Z
updated: 2026-12-10T20:15:39Z
---

# theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_proof|_proof]]: Proof of L13749: effective circuit-count floor m > (21/10) ln K for m >= 92
(and conditional full-cycle clause), arbitrary-subset concentration and
bounded-descent < 26.4% bound, conductor floor F_1 > (2n)^802, nonbase-cancellation
stratum identity and exact maxima up to (260, 164), unconditional DEN > 850,
and exact homogeneous phase-block integrals.

[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, 256-bit/1000-bit flint.arb, and C11
verification suite for L13749 covering the 11 two-run cutoffs (409,346,813
pairs), bounded-descent < 26.4% and F_1 > (2n)^802 / (2n)^726 scans,
nonbase stratum maxima up to (260, 164) and global q = 5 scan (22,369,622
seeds), DEN > 850 (L328 tail), and homogeneous phase-block integrals.

***

**Every nontrivial positive integer $T$-cycle with $m \ge 92$ circuits satisfies $m > (21/10)\ln K$ unconditionally (and all nontrivial positive cycles satisfy it conditional on Hercher's Theorem 23); arbitrary subsets of $r$ circuits satisfy sharp concentration bounds forcing $\max_i a_i < 0.264 K$ under bounded descents $b_i \in \{1, 2\}$ and $F_1 > (2n)^{802}$ for the base conductor factor; on the full nonbase-cancellation stratum $d = F_1 \gcd(q, g)/q$ attains exact saturated-`(V2)` maximum $44{,}835{,}377{,}399$ at composite cell $(260, 164)$ while no primitive $q = 5$ cycle with $x_{\min} \le 2^{24}$ has $g > 1$; and unit packing plus a $16$-step parity count force $g < 1250$ at $(22619, 14271)$ and lift the unconditional linear `DEN` threshold to $> 850$ alongside exact homogeneous phase-block integrals.**

## Statement

Use the shortcut map $T(x) = x/2$ (even numerator), $(3x + 1)/2$ (odd numerator)
on positive rationals with odd denominator, and put $\theta := \log_2 3$,
$\beta := \theta - 1 = \log_2(3/2)$, $L := \ln 2$, $Z := 2^{24} = 16{,}777{,}216$,
and $W := 23 Z / 16 = 24{,}117{,}248$. For a cycle of least period $n$, odd-step
count $K$, $g := \gcd(n, K)$, reduced coprime cell $(p, k) := (n/g, K/g)$, and
$m$ circuits with odd-run lengths $a_i \ge 1$, heads $x_i$, and even-gap lengths
$b_i \ge 1$, put $h := \log_2(x_{\min} + 1)$, $\eta := n - K\theta$, $X := 2^p$,
$Y := 3^k$, $F_1 := X - Y$, $\Delta := X^g - Y^g$, $L_{\mathrm{nb}} := \Delta / F_1$,
and $q := \Delta / \gcd(\Delta, \rho(w))$. Call a positive rational cycle `(V2)`
when $x_i + 1 \ge 2^{a_i}$ at every head, and saturated when all cyclic
substrings of its parity word of length $\lfloor \log_2 \max x \rfloor + 1$ are
distinct.

- **(a) Effective circuit-count floor $m > (21/10)\ln K$.**
  - **(a1) Unconditional ($m \ge 92$):** Every nontrivial positive integer
    $T$-cycle with $m \ge 92$ circuits satisfies $m > (21/10)\ln K$, using only
    [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] and the
    unconditional two-run cutoffs of
    [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (a)]].
  - **(a2) Full-cycle conditional clause:** Conditional on
    [[../library/hercher_2023_no_mcycles_91/_index|Hercher (2023), Theorem 23]]
    (no nontrivial positive integer $T$-cycle has $m \le 91$ circuits), every
    nontrivial positive integer $T$-cycle satisfies $m > (21/10)\ln K$.
- **(b) Subset concentration, bounded-descent floor, entropy/variance, and conductor threshold.**
  - **(b1) Arbitrary-subset concentration:** On any positive `(V2)` cycle, every
    subset $J$ of $r \ge 1$ circuits ($M := \sum_{i \in J} a_i$) satisfies
    $M \le (1 - \theta^{-r})(K + h/\beta)$, and if $b_i \le B$ for all
    $i \notin J$ ($B \ge 1$), then
    $M \le (1 - \theta^{-r})\bigl[(1 - \beta/B) K + h/\beta + B^{-1} \sum_{i \in J} b_i\bigr]$.
  - **(b2) Bounded-descent `< 26.4%` floor:** Every nontrivial positive integer
    $T$-cycle with $b_i \in \{1, 2\}$ for all $i$ satisfies
    $\max_i a_i < (264/1000) K$. Already from
    [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
    ($K \ge 12{,}276$), the exact rational ceiling is
    $259866256 / 986385125 = 0.263453... < 0.264$ (sharpened to
    $7242108549 / 27520434250 = 0.263153...$ under
    [[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (b)]]'s
    $K \ge 14{,}271$).
  - **(b3) Entropy, variance, and sharpness barrier:** For any nontrivial
    positive integer $T$-cycle ($K \ge 2$), the run-weight entropy
    $H := -\sum_{i = 1}^m (a_i/K) \log_2(a_i/K)$ is bounded below by the
    majorizing vector $v_j = P_j - P_{j - 1}$ ($P_j = \min(1, (1 + c)(1 - \theta^{-j}))$,
    $c = (8 + 15\log_2 K)/(\beta K)$), which tends to
    $-\log_2(1 - \theta^{-1}) + (\log_2 \theta)/\beta = 2.573915...$ as
    $K \to \infty$; if $b_i \le B$ for all $i$ and $K \ge 2$, then
    $H \ge ((m - 1)/K)\log_2 K > (\beta/B - 1/K)\log_2 K$. Under $a_i \le A$
    with $d_A := \min_{1 \le j \le A} \|\beta j\| > 0$ (or $b_i \le B$ with
    $d'_B := \min_{1 \le l \le B} \beta \|l/\beta\| > 0$),
    $\sqrt{\operatorname{Var}(b)} + \beta \sqrt{\operatorname{Var}(a)} \ge \sqrt{\max(0, d_A^2 - (\eta/m)^2)}$
    (respectively with $d'_B$). The greedy `(V2)` family of
    [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (b)]]
    with $s = \lfloor m/25 \rfloor$ attains the leading fraction
    $1 - \theta^{-r}$ for every fixed $r \ge 1$ and converges to the geometric
    entropy limit while $x_{\min} \to \infty$ and $K \to \infty$.
  - **(b4) Base-factor conductor floor:** From `L13745(b)` ($p \ge 22{,}619$),
    `L13628(1a)`, and `L328`, every nontrivial positive integer $T$-cycle
    satisfies $F_1 > (2n)^{802}$ (hence $p / \log_2(2n) > 802$), with exact
    borderline pairs $(22619, 14271)$ ($G = 6569$, $e = 803$), $(23673, 14936)$
    ($G = 11207$, $e = 816$), and $(24727, 15601)$ ($G = 38096$, $e = 802$).
    Using
    [[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (d1)]]
    alone ($p \ge 19{,}457$) already gives $F_1 > (2n)^{726}$ (borderline
    $(19457, 12276)$, $G = 2931$, $e = 726$).
- **(c) Nonbase-cancellation stratum identity, multiplicity cap, exact maxima, and global $q = 5$ scan.**
  Splitting $w \in W(n, K)$ into $g$ blocks of width $p$, weights $k_t$, and
  carries $c_t$ ($e_0 = 0$, $e_{t + 1} = e_t + k_t - k$, $E = \max e_i$,
  $f_t = 3^{E - e_{t + 1}} c_t$, $S_0 = \sum f_t$) yields
  $3^E \rho(w) = \sum_{t = 0}^{g - 1} f_t X^t Y^{g - 1 - t}$. On the full
  nonbase-cancellation stratum $L_{\mathrm{nb}} \mid \rho(w)$ ($q \mid F_1$),
  $x_0 = W_0 / F_1$ ($W_0 = \rho(w)/L_{\mathrm{nb}}$),
  $S_0 \equiv g 3^E W_0 \pmod{F_1}$, exact base gcd
  $d := \gcd(F_1, S_0) = F_1 \gcd(q, g) / q$, and finite multiplicity cap
  $g < (X/3)(1 + \ln(g k)) < X(p + k + 2)$ for every primitive cycle on the
  stratum. Exhaustive maxima of $d$ across `(primitive, saturated, (V2), saturated+(V2))`
  are `(14303, 14303, 355, 355)` at $(81, 51)$ (`258481/14303`),
  `(355, 355, 71, 71)` at $(108, 68)$ (`911773/71515`), `(355, 355, 5, 5)` at
  $(135, 85)$ (`75851531/5077565`), all `24,704,292,946,849` at $(130, 82)$
  (`1694275/17021`), and `(851872170581, 851872170581, 44835377399, 44835377399)`
  at $(260, 164)$ (`952033685/9378571`). Across all rays, every primitive
  positive rational $T$-cycle with $q = 5$ and $x_{\min} \le 2^{24}$
  (`22,369,622` odd numerators $a \le 5 \cdot 2^{24}$ coprime to $15$) lies in
  $\{(1, 3, 1), (19, 5, 3), (23, 5, 3), (187, 27, 17), (347, 27, 17)\}$ (all
  $g = 1$).
- **(d) Unconditional `DEN > 850`, multiplicity exclusions, and homogeneous phase-block integrals.**
  - **(d1) Donor fill & multiplicity caps:** Using `L13628(1a)` and
    `L13745(a)–(b)`, odd-donor lifting $(2y - 1)/3$ or $(4y - 1)/3$ covers all
    odd units in $(Z, 17 Z / 16)$, confirming $x_i > W = 24{,}117{,}248$.
    Distinct odd-unit packing
    $R(p, k) := 3 Z (p L - k \ln 3)/k < K^{-1} \sum Z/x_i \le U(K) := (Z/K)(2/W + \frac{1}{3}\ln(1 + 3K/W))$
    and the $16$-step parity word count force unconditionally $g < 1250$ for
    $14271 \le k < 14936$ (including $(22619, 14271)$), $g < 5000$ for
    $14936 \le k < 15601$, and $g < 11000$ ($g < 24000$ by unit packing alone)
    for $15601 \le k < 47468$.
  - **(d2) Unconditional linear `DEN > 850`:** Combining `(d1)` with
    `L13628(1a)` ($\eta < 1$), using $(301994, 190537)$ on
    $47468 \le k < 190537$ and `L328` on $k \ge 190537$ ($p \ge 301994$
    gives $1157.227... > 850$, needing no `L13505(b)`) proves
    $p / \log_2(2 g p) > 850$ unconditionally for every nontrivial positive
    integer $T$-cycle.
  - **(d3) Homogeneous phase-block integrals, finite-$Z$ drift, optimal two-band design, and $r$-edge progression count:**
    For any measurable hole set $H \subseteq [1, 2)$ in the homogeneous
    real-phase relaxation,
    $L \int_0^1 F_m^0(t)\, dt = \frac{1}{2} - \frac{1}{2}\int_H du/u^2 - \frac{1}{2}(1 - 1/m)\int_P du/u^2$
    with $P := ([1, 4/3) \cap \frac{2}{3} H) \setminus H$, giving exact values
    $1/2$ (empty), $295/782$ ($H_B = [17/16, 23/16]$), $1/4 + 1/(8m)$
    ($H_T = [4/3, 2]$), $163/636 + 1/(8m)$ ($H_* = [4/3, 53/36] \cup [3/2, 2]$),
    and $1/4$ (full octave). Finite-$Z$ additive drift changes the affine
    optimum by at most $(m - 1) V^+ / (6 Z L)$ ($< 1.9 \times 10^{-7}$ for
    $m \le 16$ at $Z = 2^{24}$ on empty and $H_B$) and within $m / (3 Z L)$
    ($< 5 \times 10^{-7}$) on $H_T, H_*$. Under ordinary-length verification
    cost, $[4/3, b] \cup [3/2, 2]$ with $b = (1/6 + 2 I_* L)^{-1}$ is uniquely
    cost-optimal for any target cyclic integral $I_* \in (1/(4L), 3/(8L))$; at
    $b = 53/36$ (cost $23/36$ octave, $77/144$ new beyond $H_B$),
    $163/(636 L) + 4k/(3ZL) + 2/k < 0.371525 < 0.372092 < R(22619, 14271)$.
    For any fixed $r$-edge odd-to-odd exponent word ($D = 3^r$,
    $H_e = 2^{\sum e_j}$, $H_e x_{i + r} = D x_i + \sigma b$, $\sigma = \pm 1$)
    over odd $q$ coprime to $3$, distinct visits from $I$ to $J$ are bounded
    by $\#\{n \in I \cap (H_e J - \sigma q b)/D : n \equiv (H_e - \sigma q b) D^{-1} \pmod{2 H_e},\ 3 \nmid n\}$.

The complete proof is on [the proof page](_proof.md).

## What it says

1. **Zero positive exceptions in the Brox range.** Brox (2000) Theorem 1.1
   ([[../library/brox_2000_cycles_few_descents/theorem_1_1|context reference]])
   proved finiteness of cycles with $m < 2\ln K$ (including negative integers).
   Clause `(a1)` proves unconditionally that no positive integer $T$-cycle with
   $m \ge 92$ satisfies $m \le (21/10)\ln K$ by feeding `L13510(a)`'s eleven
   two-run cutoffs into the global `L328` + continued-fraction height trap;
   Clause `(a2)` isolates Hercher's Theorem 23 strictly to $m \le 91$.
2. **Subset concentration separates bounded-descent and unrestricted `(V2)` cycles.**
   Clause `(b)` bounds the share of any $r$ circuits regardless of spacing,
   forcing $\max_i a_i < 0.264 K$ and growing entropy
   $H > (\beta/B - 1/K)\log_2 K$ under bounded descents, while showing via
   `L13578(b)` that `(V2)` plus $x_{\min} \to \infty$ alone cannot force
   unrestricted entropy above the geometric limit $2.573915...$.
3. **Large composite base gcds survive `(V2)` and saturation, while `DEN` and conductor floors climb.**
   Clause `(c)` proves that composite multiplicity $g = 4$ at $(260, 164)$ still
   admits a saturated-`(V2)` primitive rational cycle with $d = 44{,}835{,}377{,}399$
   (full prime cancellation alongside both nonbase factors), while Clause `(b4)`
   certifies $F_1 > (2n)^{802}$ directly for the base conductor factor and
   Clause `(d)` pushes the unconditional linear `DEN` threshold from `535.20`
   (`L13745(c)`) to `> 850` from `(d1)`, `L13628(1a)` and `L328` (without
   `L13505(b)` and without any fresh descent computation beyond `L13745`).

## What it does not give

- **No proof of `L526` or any general denominator floor `DEN(c, C)`.** Clauses
  `(b4)` and `(d2)` improve acceptance thresholds, but do not bound $d$ from
  above on arbitrary primitive window words;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] remains open.
- **No exclusion of `(22619, 14271)` or certification of larger cutoffs.**
  Clause `(d1)` restricts multiplicity at $(22619, 14271)$ to $g < 1250$, and
  Clause `(d3)` proves the analytic cost-optimality and cyclic cap of $H_*$,
  but **no descent verification** on $H_*$ or on any cutoff above $23 \cdot 2^{20}$
  is claimed or executed here.
- **Hercher Theorem 23 is strictly conditional in `(a2)`.** Clause `(a1)` and
  Clauses `(b)`–`(d)` are completely independent of Hercher (2023).

## What was on file and what is new

- **On file:** `L13510(a)` gave the eleven two-run cutoffs through $2^{12832}$
  (used there only for $92 \le m \le 98$); `L13578(b)` constructed the greedy
  `(V2)` rational cycle family; `L13628(1a)` gave $x_{\min} \ge 2^{24}$,
  $K \ge 12{,}276$, and $\eta < 0.99254$; `L13740(d1)` gave $p \ge 19{,}457$ and
  linear `DEN` thresholds $95.19$ / $465.1$; and `L13745` raised the
  unconditional floor to $k \ge 14{,}271$ ($p \ge 22{,}619$), $x > 24{,}117{,}248$,
  and `DEN` thresholds $109.00$ / $535.20$.
- **New here:** the effective floor $m > (21/10)\ln K$ for all $m \ge 92$
  (unconditional) and all nontrivial positive cycles (conditional on Hercher
  Theorem 23); arbitrary-subset concentration `(1)`–`(2)`, the bounded-descent
  `< 26.4%` exclusion, entropy/variance floors, and the `L13578(b)` sharpness
  barrier; the direct conductor floor $F_1 > (2n)^{802}$ (and `L13740(d1)`
  baseline $(2n)^{726}$); the nonbase-cancellation identity, finite multiplicity
  cap $g < X(p + k + 2)$, exact exhaustive stratum maxima through $(260, 164)$
  ($d = 44{,}835{,}377{,}399$), and the global $q = 5$ scan $\le 2^{24}$; and
  unit-packing + $16$-step parity multiplicity exclusions ($g < 1250$ at
  $(22619, 14271)$), unconditional `DEN > 850` without `L13505(b)`, exact
  homogeneous phase-block integrals `(1)`, finite-$Z$ drift bounds, optimal
  two-band design $H_*$, and $r$-edge progression counts `(3)`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] supplies the
  cycle product identity $\Lambda = \sum_{\text{odd}} \ln(1 + 1/(3 x))$ used in
  Clauses `(a)`, `(b)`, `(c)`, and `(d)`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies the effective irrationality measure $|\theta - p/k| > (360 k^{143/10})^{-1}$
  in Clauses `(a1)`, `(b2)`, `(b3)`, `(b4)`, and `(d2)`.
- [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0)]]
  supplies the unconditional eleven-cutoff two-run bound `L13510(a)` in Clause
  `(a1)` (also independently re-verified by `evidence/assets/pair_sieve.c`).
- [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (tier 0)]]
  supplies the greedy `(V2)` rational cycle construction `L13578(b)` for the
  Clause `(b3)` sharpness barrier.
- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  supplies the unconditional bounds $x_{\min} \ge 2^{24}$, $K \ge 12{,}276$, and
  $\eta < 0.99254 < 1$ in Clauses `(b2)`, `(b4)`, `(d1)`, and `(d2)`.
- [[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (tier 0)]]
  supplies the baseline reduced-cell floor $p \ge 19{,}457$ (`L13740(d1)`) for
  the $(2n)^{726}$ comparison in Clause `(b4)` and the `L328` tail monotonicity
  structure in Clause `(d2)`.
- [[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (tier 0)]]
  supplies the unconditional reduced-cell floor $k \ge 14{,}271, p \ge 22{,}619$
  and odd-seed descent on $[17 Z / 16, 23 Z / 16]$ in Clauses `(b4)`, `(d1)`,
  and `(d2)`.
- [[../library/hercher_2023_no_mcycles_91/_index|Hercher (2023), Theorem 23]]
  (held in the library at read status *claims checked*) is consumed strictly as
  an explicit conditional hypothesis in Clause `(a2)` only.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/evidence/main.py
```

Default (full) mode compiles and runs the three C11 assets in a temporary
directory (all `409,346,813` two-run pairs, all `22,369,622` $q = 5$ seeds
$\le 2^{24}$, and exhaustive stratum maxima across all five composite cells
through $(260, 164)$) alongside exact integer, `Fraction`, and `flint.arb`
verification in about thirty seconds. Pass `--quick` for a sub-second check
of all analytic inequalities, all ten stratum witnesses, the full global $q = 5$
scan, the first five two-run cutoffs, and the $(130, 82)$ stratum scan.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Eliminate multiplicity $1 \le g \le 1249$ at $(22619, 14271)$ or certify
  the cost-optimal two-band design $H_* = [4Z/3, 53Z/36] \cup [3Z/2, 2Z]$ to
  push the unconditional reduced-cell floor past $(22619, 14271)$.
- [ ] Establish an unconditional denominator floor within the `DEN > 850` or
  $F_1 > (2n)^{802}$ acceptance thresholds toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
