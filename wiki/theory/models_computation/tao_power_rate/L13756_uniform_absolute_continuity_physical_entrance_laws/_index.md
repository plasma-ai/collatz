---
name: theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws
desc: |
  Zero-import uniform absolute continuity of physical first-entrance laws for
  untimed 3x+1, 3x-1, 3x+5 (all D > 0) and timed 5x+1 via self-contained joint
  digit mixing (E1)-(E8); pointwise ceilings k^2/M and timed k^2/[M(log k)^B],
  good-set and collision bounds, ternary O_A(k^(-A)) descent, quinary e^(-c_0 k)
  nonentry, 96-row 4-map census; cofinal band equivalence via L13709 and timed
  converse via Tao Prop. 1.11.
tags: []
sources:
  - Terence Tao, Almost all orbits of the Collatz map attain almost bounded
    values, Forum Math. Pi 10 (2022), e12 (arXiv:1909.03562v7), Proposition 1.11
    (library/tao_2019_almost_all_orbits/proposition_1_11).
id: L13756
statement: |
  For each map T(x) = x/2 (x even), (a x + c)/2 (x odd) on Z_(>= 1) with
  (a, c) in {(3, 1), (3, -1), (3, 5), (5, 1)}, set R = 2^k, h = 5 k,
  M = floor(k^D) (fixed D > 0), I_M = (M/2, M] cap Z, sigma_M(n) = inf{t >= 0 :
  T^t(n) <= M} (+infinity on miss), and tau_1(n) = inf{t >= 0 : T^t(n) = 1}.
  Equip {1, ..., R - 1} with weight 1/R per integer, let mu be the positive-time
  timed first-entrance submeasure on I_M given by
    mu(S) := R^(-1) #{1 <= n < R : 1 <= sigma_M(n) <= h, T^(sigma_M(n))(n) in S},
  and let mu^infty be the untimed positive-time first-entrance submeasure
    mu^infty(S) := R^(-1) #{1 <= n < R : 1 <= sigma_M(n) < infinity, T^(sigma_M(n))(n) in S}.
  Let g_1, g_2, ... be i.i.d. geometric random variables with Pr(g_i = e) = 2^(-e)
  (e >= 1), L_j = sum_(i=1)^j g_i, Y_j = sum_(i=1)^j 3^(i - 1) 2^(-L_i) in Z_3,
  and rho_q(v) = 3^q Pr(Y_q = v mod 3^q).
  (a) UNIFORM ABSOLUTE CONTINUITY OF PHYSICAL FIRST-ENTRANCE LAWS (ZERO-IMPORT):
  (a1) Self-contained joint digit mixing: for 1 <= q <= j, 0 <= u <= C sqrt(j),
  and H = j + u, letting U_(q, H) denote uniform lifting of ternary digits
  q + 1, ..., H while fixing all other coordinates,
    ||L(L_j, Y_j mod 3^H) - U_(q, H) L(L_j, Y_j mod 3^q)||_1 <<_(A, C) q^(-A)   (E2),
    3^(-q) sum_(v mod 3^q) |rho_q(v) - rho_m(v mod 3^m)| <<_A m^(-A)   (m <= q) (E3).
  (a2) Theorem E (Uniform Absolute Continuity): for a = 3, c in {1, -1, 5}, there
  exist absolute constants C, c_0 > 0 such that for every fixed D > 0,
  delta in (0, 1], K >= 1, integer m >= 1, and A > 0,
    limsup_(k -> infinity) sup_(S subset I_M, |S| <= delta |I_M|) mu^infty(S)
      <= C exp(-c_0 K^2) + C K (3^m delta + C_A m^(-A))                         (E1).
  Consequently, uniform absolute continuity holds for every fixed D > 0:
    lim_(delta -> 0+) limsup_(k -> infinity)
      sup_(S subset I_M, |S| <= delta |I_M|) mu^infty(S) = 0                    (3)
  (hence also for mu) on all three ternary maps 3x+1, 3x-1, 3x+5, and for the
  timed submeasure mu (h = 5 k) on 5x+1.
  (b) POINTWISE CEILINGS, GOOD-SET/COLLISION BOUNDS, AND DESCENT/NONENTRY (ZERO-IMPORT):
  (b1) For all four maps, R > M >= 10 h, h >= 1, and every z in I_M,
    R^(-1) #{1 <= n < R : 1 <= sigma_M(n) <= h, T^(sigma_M(n))(n) = z}
      << h^2 / M + h^2 / R                                                      (1),
  so for h = 5 k, M = floor(k^D), D > 2,
    max_z mu(z) <<_D M^(-1 + 2/D),    sum_z mu(z)^2 <<_D M^(-1 + 2/D)           (2).
  For a = 3, c in {1, -1, 5}, every fixed D > 1, and every fixed B > 0, the
  timed submeasure mu satisfies
    max_z mu(z) <<_(B, D) k^2 / (M (log k)^B)                                   (E12).
  (b2) Ternary descent and quinary exponential nonentry: for a = 3,
  c in {1, -1, 5}, and every A > 0, there exists D_0(A) such that for every
  fixed D >= D_0(A),
    R^(-1) #{1 <= n < R : sigma_M(n) > 5 k} = O_A(k^(-A))                       (4).
  For (a, c) = (5, 1) and every fixed D > 0, there exists c_0 > 0 such that
    R^(-1) #{1 <= n < R : sigma_M(n) <= 5 k} << exp(-c_0 k)                     (5).
  (b3) Good-set ceiling, collision ratio, and reciprocal-sum tightness: for
  a = 3, c in {1, -1, 5}, A > 0, and fixed D >= D_0(A), deleting sources of
  mass O_A(k^(-A)) leaves a submeasure mu_g on which
    sum_(r < sigma_M(n)) 1 / T^r(n) <<_D (log k) / M,
    |j - (k - log_2 M) / (2 - log_2 3)| <<_(A, D) sqrt(k log k)                 (E9),
    M max_z mu_g(z) <<_(A, D) sqrt(k) (log k)^(3/2)                             (E10),
  and the full timed collision ratio obeys
    |I_M| sum_z mu(z)^2 <<_(A, D) sqrt(k) (log k)^(3/2) + k^(2 - A)             (E11)
  (giving <<_D sqrt(k) (log k)^(3/2) at A = 2). Moreover, for every fixed D > 0,
  M sum_(r < sigma_M(n)) 1 / T^r(n) is tight in probability on finite positive
  entries for all three ternary maps (and on timed entries for 5x+1).
  (b4) Exact 96-row four-map finite census: on the 96 distinct (map, k, M)
  combinations over k in {14, 16, 18, 20, 22} and M in {k^2, k^3, 64, 256, 1024}
  (verified in evidence/main.py), every row satisfies E + M + N = 2^k - 1 and
  the exact zero-residue formula, and the maximum observed ternary collision
  ratio |I_M| sum_z mu(z)^2 is 96872697 / 33554432 < 2.888 (attained at 3x-1,
  k = 16, M = 256).
  (c) ODD-PART BIJECTION, COFINAL BAND EQUIVALENCE, AND TIMED CONVERSE:
  (c1) Zero-import exact identities (all four maps): the map
  b_M(u) = 2^(floor(log_2(M/u))) u and odd-part extraction are inverse
  bijections between odd integers u <= M and I_M, matching first odd passage
  to M with shortcut entry at exact elapsed time t = s - v_2(b_M(u)); for
  every z in I_M with a | z, the exact count of positive-time timed entries at
  z is min(h, floor(log_2((R - 1)/z))). Setting
  Q_k := R^(-1) #{1 <= n < R : sigma_M(n) <= 5 k, tau_1(n) > 6 k} and
  S_k := {z in I_M : tau_1(z) > k}, one has Q_k <= M/R + mu(S_k) (7), so for
  fixed D >= D_0(A), cofinal |S_(k_i)| / |I_(M_(k_i))| -> 0 implies Q_(k_i) -> 0
  via (3).
  (c2) Cofinal band equivalence for 3x+1 (conditional on L13709): if some
  positive 3x+1 orbit misses 1, pick an odd ternary unit w on it; then
  black-box L13709(c1) (with d_w := c_ann / w and 2^(-J) <= d_w / 2) gives the
  doubling band lower bound
    #{z in I_M : tau_1(z) = infinity} >= d_w M / (2 J)                          (9)
  for all large integer M, while extracting odd witnesses from L13709/_proof.md
  Part (c1) Step 3 via b_X sharpens this to
    #{z in I_X : tau_1(z) = infinity} >> X / w   (X >= C_3 w)                   (E13).
  Hence, relative to L13709(c1), cofinal density 1 of eventual 1-hitting on
  half-annuli I_(M_i) is equivalent to universal 1-hitting of all positive
  integers under 3x+1.
  (c3) Timed converse for 3x+1 (conditional on Tao 2019 Proposition 1.11): if
  every positive 3x+1 orbit hits 1, then
    F := {n >= 1 : tau_1(n) > 5.7 log_2 n}                                      (10)
  has logarithmic density zero; consequently universal hitting implies both
  cofinal Q_(k_i) -> 0 and cofinal |S_(k_i)| / |I_(M_(k_i))| -> 0 along power
  pools M_i = floor(k_i^D).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13709
created: 2026-12-10T01:17:45Z
updated: 2026-12-10T01:17:45Z
---

# theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|_proof]]: Proof of L13756: zero-import joint digit mixing (E2)-(E3), interval block replacement (E4), scale descent (E5), maximal-Hoeffding anti-concentration (E6)-(E8), and uniform absolute continuity (E1); pointwise ceilings (1)-(2), ternary descent (4), quinary nonentry (5), good-set/collision (E9)-(E11), and timed ceiling (E12); odd-part bijection, black-box L13709(c1) doubling (9) vs Step 3 odd-witness bound (E13), and timed converse (10) via Tao Prop. 1.11.

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence/_index|evidence/]]: Zero-assert flint.arb and exact int/Fraction verification suite for L13756 checking all analytic thresholds, Z/3Z digit-information convolution, 4-map affine parity bijections, odd-part bijection, hand k=4 census, all 96 rows of the 4-map census (max ternary collision 96872697/33554432), and live k=14, M=196 full-orbit and exact rational reciprocal-sum replay.

***

**Proves zero-import uniform absolute continuity `(3)` of physical first-entrance
laws on polynomial pools $M = \lfloor k^D \rfloor$ for untimed $\mu^\infty$ on
$3x+1, 3x-1, 3x+5$ (all fixed $D > 0$) and timed $\mu$ on $5x+1$, together with
sharp zero-import pointwise, good-set, collision, descent, and nonentry bounds,
an exact 96-row four-map census, a cofinal band equivalence to full Collatz via
`L13709`, and a timed converse via Tao (2019) Proposition 1.11.**

## Statement

For each shortcut map $T(x) = x/2$ ($x$ even) and $T(x) = (a x + c)/2$ ($x$ odd)
on $\mathbb{Z}_{\ge 1}$ with $(a, c) \in \{(3, 1), (3, -1), (3, 5), (5, 1)\}$,
set $R = 2^k$, $h = 5 k$, $M = \lfloor k^D \rfloor$ (fixed $D > 0$),
$I_M = (M/2, M] \cap \mathbb{Z}$, $\sigma_M(n) = \inf\{t \ge 0 : T^t(n) \le M\}$
($+\infty$ on miss), and $\tau_1(n) = \inf\{t \ge 0 : T^t(n) = 1\}$. Equip
$\{1, \dots, R - 1\}$ with weight $1/R$ per integer, let $\mu$ denote the
positive-time timed first-entrance submeasure on $I_M$,

$$
\mu(S) := \frac{1}{R}\#\{1 \le n < R : 1 \le \sigma_M(n) \le h,\; T^{\sigma_M(n)}(n) \in S\},
$$

and let $\mu^\infty$ denote the untimed positive-time first-entrance submeasure
(replacing $\sigma_M(n) \le h$ by $\sigma_M(n) < \infty$). Let
$g_1, g_2, \dots$ be i.i.d. geometric random variables with
$\Pr(g_i = e) = 2^{-e}$ ($e \ge 1$), $L_j = \sum_{i=1}^j g_i$,
$Y_j = \sum_{i=1}^j 3^{i-1} 2^{-L_i} \in \mathbb{Z}_3$, and
$\rho_q(v) = 3^q \Pr(Y_q \equiv v \bmod 3^q)$.

- **(a) Uniform absolute continuity of physical first-entrance laws (zero-import).**
  - *(a1) Self-contained joint digit mixing:* Let $\mathcal{U}_{q, H}$ denote
    uniform lifting of ternary digits $q + 1, \dots, H$ while leaving all other
    coordinates unchanged. For $1 \le q \le j$, $0 \le u \le C\sqrt{j}$, and
    $H = j + u$,

    $$
    \bigl\|\mathcal{L}(L_j, Y_j \bmod 3^H) - \mathcal{U}_{q, H}\mathcal{L}(L_j, Y_j \bmod 3^q)\bigr\|_1 \ll_{A, C} q^{-A} \tag{E2}
    $$

    and for every $1 \le m \le q$,

    $$
    3^{-q} \sum_{v \bmod 3^q} \bigl|\rho_q(v) - \rho_m(v \bmod 3^m)\bigr| \ll_A m^{-A}. \tag{E3}
    $$

  - *(a2) Theorem E (Uniform Absolute Continuity):* For $a = 3$ and
    $c \in \{1, -1, 5\}$, there exist absolute constants $C, c_0 > 0$ such that
    for every fixed $D > 0$, $\delta \in (0, 1]$, $K \ge 1$, integer $m \ge 1$,
    and $A > 0$,

    $$
    \limsup_{k \to \infty}\ \sup_{S \subset I_M,\; |S| \le \delta |I_M|} \mu^\infty(S)
    \;\le\; C e^{-c_0 K^2} + C K (3^m \delta + C_A m^{-A}). \tag{E1}
    $$

    Consequently, for every fixed $D > 0$,

    $$
    \lim_{\delta \downarrow 0}\ \limsup_{k \to \infty}\
    \sup_{S \subset I_M,\; |S| \le \delta |I_M|} \mu^\infty(S) = 0 \tag{3}
    $$

    (hence also for the timed submeasure $\mu$) on all three ternary maps
    $3x+1, 3x-1, 3x+5$; on $5x+1$, `(3)` holds for the **timed** submeasure
    $\mu$ ($h = 5 k$) by `(5)` below.

- **(b) Pointwise ceilings, good-set/collision bounds, descent/nonentry, and exact census (zero-import).**
  - *(b1) Pointwise ceilings:* For all four maps, $R > M \ge 10 h$, $h \ge 1$,
    and every $z \in I_M$,

    $$
    \frac{1}{R}\#\{1 \le n < R : 1 \le \sigma_M(n) \le h,\; T^{\sigma_M(n)}(n) = z\}
    \;\ll\; \frac{h^2}{M} + \frac{h^2}{R}, \tag{1}
    $$

    giving $\max_z \mu(z) \ll_D M^{-1 + 2/D}$ and
    $\sum_z \mu(z)^2 \ll_D M^{-1 + 2/D}$ `(2)` for $h = 5 k$,
    $M = \lfloor k^D \rfloor$, $D > 2$. For $a = 3$, $c \in \{1, -1, 5\}$,
    every fixed $D > 1$, and every fixed $B > 0$, the **timed** submeasure
    $\mu$ ($1 \le \sigma_M \le 5 k$) satisfies

    $$
    \max_z \mu(z) \ll_{B, D} \frac{k^2}{M (\log k)^B}. \tag{E12}
    $$

  - *(b2) Ternary descent and quinary exponential nonentry:* For $a = 3$,
    $c \in \{1, -1, 5\}$, and every $A > 0$, there exists $D_0(A)$ such that
    for every fixed $D \ge D_0(A)$,

    $$
    \frac{1}{R}\#\{1 \le n < R : \sigma_M(n) > 5 k\} = O_A(k^{-A}). \tag{4}
    $$

    For $(a, c) = (5, 1)$ and every fixed $D > 0$, there exists $c_0 > 0$ such
    that

    $$
    \frac{1}{R}\#\{1 \le n < R : \sigma_M(n) \le 5 k\} \ll e^{-c_0 k}. \tag{5}
    $$

  - *(b3) Good-set ceiling, full collision bound, and reciprocal-sum tightness:*
    For $a = 3$, $c \in \{1, -1, 5\}$, $A > 0$, and fixed $D \ge D_0(A)$,
    deleting sources of mass $O_A(k^{-A})$ leaves a submeasure $\mu_g$ on which
    every positive entrance satisfies

    $$
    \sum_{r < \sigma_M(n)} \frac{1}{T^r(n)} \ll_D \frac{\log k}{M}, \qquad
    \left|j - \frac{k - \log_2 M}{2 - \log_2 3}\right| \ll_{A, D} \sqrt{k\log k}, \tag{E9}
    $$

    yielding $M\max_z \mu_g(z) \ll_{A, D} \sqrt{k}(\log k)^{3/2}$ `(E10)` and
    for the full timed collision ratio

    $$
    |I_M| \sum_z \mu(z)^2 \ll_{A, D} \sqrt{k}(\log k)^{3/2} + k^{2 - A} \tag{E11}
    $$

    (giving $\ll_D \sqrt{k}(\log k)^{3/2}$ at $A = 2$). Moreover, for every
    fixed $D > 0$, $M\sum_{r < \sigma_M(n)} 1/T^r(n)$ is tight in probability
    on finite positive entries for all three ternary maps (and on timed entries
    for $5x+1$).

  - *(b4) Exact 96-row four-map census:* Across all 96 distinct $(a, c, k, M)$
    rows over $k \in \{14, 16, 18, 20, 22\}$ and
    $M \in \{k^2, k^3, 64, 256, 1024\}$ (archived in
    [evidence/assets/census_summary.json](evidence/assets/census_summary.json)
    and checked in [evidence/main.py](evidence/main.py)), every row satisfies
    $E + M + N = 2^k - 1$ and the exact zero-residue count, and the maximum
    observed ternary collision ratio $|I_M|\sum_z \mu(z)^2$ is
    $96872697/33554432 < 2.888$ (attained at $3x - 1, k = 16, M = 256$).

- **(c) Odd-part bijection, cofinal band equivalence, and timed converse.**
  - *(c1) Zero-import exact identities (all four maps):* The map
    $b_M(u) = 2^{\lfloor \log_2(M/u) \rfloor} u$ and odd-part extraction are
    inverse bijections between odd integers $u \le M$ and $I_M$, matching the
    first odd passage to $M$ with the shortcut entrance $z = b_M(u)$ at exact
    elapsed time $t = s - v_2(b_M(u))$. For every $z \in I_M$ with $a \mid z$,
    only pure-even prefixes enter at $z$, giving exact count
    $\min(h, \lfloor \log_2((R - 1)/z) \rfloor)$. Setting
    $Q_k := R^{-1}\#\{1 \le n < R : \sigma_M(n) \le 5 k,\; \tau_1(n) > 6 k\}$
    and $S_k := \{z \in I_M : \tau_1(z) > k\}$, one has
    $Q_k \le M/R + \mu(S_k)$ `(7)`, so for fixed $D \ge D_0(A)$, cofinal
    $|S_{k_i}|/|I_{M_{k_i}}| \to 0$ forces $Q_{k_i} \to 0$ by `(3)`.
  - *(c2) Cofinal band equivalence for $3x+1$ (conditional on `L13709`):* If
    some positive $3x+1$ orbit misses $1$, let $w$ be an odd ternary unit on
    it. Using only the frontmatter statement of
    [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
    with $d_w := c_{\mathrm{ann}}/w$ and $2^{-J} \le d_w/2$, doubling gives

    $$
    \#\{z \in I_M : \tau_1(z) = \infty\} \ge \frac{d_w M}{2 J} \tag{9}
    $$

    for all large integer $M$. Extracting from
    [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof|L13709/_proof.md]]
    Part (c1) Step 3 that its constructed witnesses are **odd** and applying
    $b_X$ sharpens `(9)` to

    $$
    \#\{z \in I_X : \tau_1(z) = \infty\} \gg \frac{X}{w} \qquad (X \ge C_3 w). \tag{E13}
    $$

    Consequently, relative to `L13709(c1)`, cofinal density $1$ of eventual
    $1$-hitting on half-annuli $I_{M_i}$ is equivalent to universal $1$-hitting
    of all positive integers under $3x+1$.

  - *(c3) Timed converse for $3x+1$ (conditional on Tao 2019 Proposition 1.11):*
    If every positive $3x+1$ orbit hits $1$, then

    $$
    F := \{n \ge 1 : \tau_1(n) > 5.7\log_2 n\} \tag{10}
    $$

    has logarithmic density zero; hence universal hitting implies both cofinal
    $Q_{k_i} \to 0$ and cofinal $|S_{k_i}|/|I_{M_{k_i}}| \to 0$ along power
    pools $M_i = \lfloor k_i^D \rfloor$.

The complete proof is on [the proof page](_proof.md).

## What it says

Theorem E (`(E1)` and `(3)`) establishes unconditionally — with zero external
or internal corpus imports — that physical first-entrance laws on polynomial
pools $M = \lfloor k^D \rfloor$ cannot concentrate on density-zero subsets of
the entrance band $I_M = (M/2, M]$ for any fixed $D > 0$ across all three
ternary maps $3x+1, 3x-1, 3x+5$, even after removing the time deadline $5k$.
The proof builds self-contained joint total-and-offset digit mixing `(E2)`–`(E3)`,
propagates uniform arithmetic progressions down from dyadic scales through
matched blocks `(E4)`–`(E5)` without multiplying upper density bounds, and uses
a maximal Hoeffding martingale bound plus reverse-gap anti-concentration
`(E6)`–`(E8)` to cancel the $\sqrt{\log M}$ crossing-time window.

On the exact 96-row four-map census ($k \in \{14, 16, 18, 20, 22\}$,
$M \in \{k^2, k^3, 64, 256, 1024\}$), the cubic-pool collision ratios
$|I_M|\sum_z \mu(z)^2$ (truncated down to three decimals) are:

| Map, $M = k^3$ | $k = 14$ | $k = 16$ | $k = 18$ | $k = 20$ | $k = 22$ |
|---|---:|---:|---:|---:|---:|
| $3x + 1$ | $1.642...$ | $2.344...$ | $2.633...$ | $2.745...$ | $2.795...$ |
| $3x - 1$ | $1.681...$ | $2.410...$ | $2.671...$ | $2.844...$ | $2.869...$ |
| $3x + 5$ | $1.599...$ | $2.356...$ | $2.648...$ | $2.748...$ | $2.805...$ |
| $5x + 1$ | $0.387...$ | $0.295...$ | $0.187...$ | $0.100...$ | $0.050...$ |

At $k = 14, M = 196$, the exact rational reciprocal-sum counts for
$U = M\sum_{r < \sigma_M} 1/T^r(n)$ over positive timed entries are:

| Map | Entries | $U > 4$ | $U > 8$ | $U > 16$ | $\lceil \max U \rceil$ |
|---|---:|---:|---:|---:|---:|
| $3x + 1$ | 15704 | 5047 | 1049 | 0 | 11 |
| $3x - 1$ | 15651 | 6113 | 796 | 0 | 13 |
| $3x + 5$ | 14947 | 4621 | 457 | 0 | 15 |
| $5x + 1$ | 4491 | 983 | 3 | 0 | 9 |

## What it does not give

- Does not prove uniform boundedness of the ternary collision ratio
  $|I_M|\sum_z \mu(z)^2$: the dominating model density $\rho_q$ in `(E8)` has
  unbounded second moment as $q \to \infty$ by
  [[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159]]
  (comparison only; unbounded energy of an upper majorant does not decide the
  energy of the physical first-entrance law).
- Does not establish uniform absolute continuity for the **untimed** quinary
  law $\mu^\infty$ on $5x+1$; on $5x+1$ Clause (a2) covers only the timed
  submeasure $\mu$ ($h = 5 k$) via `(5)`.
- Does not prove the unweighted cofinal band hypothesis
  $|S_{k_i}|/|I_{M_{k_i}}| \to 0$ for $3x+1$, which remains open and equivalent
  to universal $1$-hitting relative to `L13709(c1)`.

## What was on file and what is new

- **On file:**
  [[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao (2019), Proposition 1.11]]
  and
  [[../library/tao_2019_almost_all_orbits/proposition_1_14|Proposition 1.14]]
  gave logarithmic-window odd passage transport and Syracuse-offset fine-digit
  mixing;
  [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734]]
  (Step 0.1) extended joint digit information to linear excess digits;
  [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
  supplied the Vandehey-free linear annular boxed predecessor floor.
- **New here:** fully self-contained zero-import proof of `(E2)`–`(E3)`,
  block-replacement descent `(E4)`–`(E5)`, anti-concentration `(E6)`–`(E8)`,
  and Theorem E (`(E1)`, UAC `(3)`) for physical untimed $\mu^\infty$ on all
  three ternary maps and timed $\mu$ on $5x+1$; pointwise ceilings `(1)`–`(2)`
  and timed `(E12)`; elementary ternary descent `(4)` and quinary exponential
  nonentry `(5)`; good-set/collision bounds `(E9)`–`(E11)` and reciprocal-sum
  tightness; the exact 96-row four-map census; the black-box `(9)` vs odd-witness
  `(E13)` cofinal band equivalence; and the timed converse `(10)`.

## Standing

Proved, tier 0 (author-recorded). Clauses (a), (b), and (c1) are **zero-import**
(zero external citations, zero private-corpus dependencies).

**Dependency roles.**

- [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709]]
  (proved, tier 0, author-recorded Vandehey-free `entropy_route`): Clause (c2)
  uses only the frontmatter statement of `L13709(c1)` for the black-box doubling
  band lower bound `(9)`, and explicitly reaches into
  [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof|L13709/_proof.md]]
  Part (c1) Step 3 (which constructs $\gg X/w$ distinct **odd** starts for
  $X \ge C_3 w$) for the sharpened bound `(E13)`.
- [[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao (2019), Proposition 1.11]]:
  used solely in Clause (c3) for the timed converse `(10)` (log-window
  stabilization $\|K_i \nu_{i+1} - \nu_i\|_{\mathrm{TV}} \ll (\log x_i)^{-c'}$).
- `L1159` and `L13734` are cited for comparison and context only (not consumed
  in any proof step). Zero Lau, Vandehey, Inselmann, or Allikvere inputs are
  used anywhere.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/evidence/main.py --quick
```

## Roadmap

- [ ] Commission independent adversarial verification of Clauses (a)–(c) for
  tier-1 promotion, and independently review `L13709(c1)` on which Clause (c2)
  depends.
- [ ] Decide whether the physical ternary collision ratio
  $|I_M|\sum_z \mu(z)^2$ stays bounded as $k \to \infty$ (improving `(E11)`'s
  $\sqrt{k}(\log k)^{3/2}$ ceiling).
- [ ] Target open unweighted band density $|S_{k_i}|/|I_{M_{k_i}}| \to 0$ on
  a cofinal sequence for $3x+1$, which via Clause (c2) settles universal
  $1$-hitting ([[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).
