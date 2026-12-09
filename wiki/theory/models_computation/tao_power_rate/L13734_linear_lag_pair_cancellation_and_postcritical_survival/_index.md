---
name: theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival
desc: |
  Effective zero-Subspace-Theorem full-range shift-RMS word-state TV
  cancellation across all lambda < K_* - 1 with logarithmic defect sum
  O_K(p log(2k)) vs raw entropy asymp_K sqrt(k), pointwise linear-lag
  cancellation for lambda < (1/2) log_2 3 via Evertse-Schlickewei (2002)
  Theorem 3.1, exact sharp postcritical high-component survival
  k^(-1/2 - C^2/(2 C_*^2)) (nonsummable through C_* = 8.383067...),
  log-free O((1 + ell)^(-1/4)) fair gradient and TV = 1 local wall, and
  arbitrary-schedule fertile-head arrival kernel and moment criteria.
tags: []
sources: []
id: L13734
statement: |
  Use the shortcut map T_c(x) = x/2 (x even), (3x + c)/2 (x odd) on Z_(>= 1)
  (c in {+1, -1, +5}), sigma = log_2 3, alpha = sigma/2,
  K_* = (1 - alpha)^(-1) = 4.818841679306...,
  C_* = sigma sqrt(K_*) / (2 - sigma) = 8.383067881709...,
  H(C) = floor(K_* k + C sqrt(k ln k)), I_k = [2^k, 2^(k+1)) cap Z, and
  tau_b(x) = inf{j >= 0 : T_c^j(x) <= b} (+infinity on miss). Write
  X_t = T_c^t(n), Y_t = T_c^t(n + 1), A_t, B_t for their odd counts,
  d_t = A_t - B_t, I_t = 3^((-d_t)_+) X_t - 3^((d_t)_+) Y_t,
  s_t = (d_t, I_t) for the adjacent pair state (o = (0, 0)), F_q s for the
  one-step pair transition driven by first-endpoint parity q in {0, 1},
  h_j(s) for fair balanced-fusion survival, a_j = h_j(0, -1),
  Gamma_[M, M+2^k)(t) = E[d_t (-1)^(q_t(n))],
  D_(k, h, p) = (1/2) sum_(s != o) sum_(w in {0,1}^p)
      |Pr(s_h = s, W^X_(h:h+p) = w) - 2^(-p) Pr(s_h = s)|
  (epsilon^(ne o)_(k, h) = D_(k, h, 1)), U_(k, H) for the number of adjacent
  pairs (n, n+1) (n in I_k) not meeting and not both reaching 1 within H steps,
  and U^high_(k, H)(B) for the subset of U_(k, H) with at least one endpoint
  avoiding [1, B] through step H.
  (a) EFFECTIVE ZERO-SUBSPACE-THEOREM FULL-RANGE WORD-STATE TV CANCELLATION
  AND LOGARITHMIC DEFECT SUM: Relative to L1000 and the Vandehey-free
  entropy-route sections s02, s04, and s14.1 (Eqs. 72-73; zero L1150, zero
  s14.4 / L13549, zero Subspace Theorem):
  (a1) For c = +-1, every fixed 1 < K < K_*, and E = {s_(floor(delta k)) != o}
  (sufficiently small delta > 0), uniformly in the starting shift M of a
  length-2^k interval,
      H(s_h | E) asymp_K sqrt(k)   (k <= h <= K k),
      sum_(h = k)^(floor(K k)) (D_(k, h, p) / a_k)^2 <<_K p log(2k)   (1 <= p = o(k)).
  (a2) For c = +-1, 1 < K < K_*, k <= h <= K k, t = k - floor(rho_0 k),
  full-period shift lattice M_0 + 2^t v, and p log(2k) = o(k), uniformly in M_0,
      ||D_(k, h, p) / a_k||_(L^2_v) <<_K (p log(2k) / k)^(1/4),
  valid even for shift-dependent maximizing tests (and extending to c = +5
  with a_k = 1).
  (b) POINTWISE LINEAR-LAG CANCELLATION (SUBSPACE THEOREM):
  Relative to L1000, Vandehey-free s02/s04/s14.1, and Evertse-Schlickewei
  (2002) Theorem 3.1 (the quantitative absolute Subspace Theorem over Q at
  S = {inf, 2, 3}, implying Evertse Lecture Notes Ch. 9 Theorem 9.2), for
  c = +-1 and every fixed 0 < lambda < (1/2) log_2 3, uniformly over shifts M,
      sup_(M in Z) max_(0 <= m <= lambda k)
          ( |Gamma_[M, M+2^k)(k + m)| + epsilon^(ne o)_(k, k + m) / a_k ) -> 0
  as k -> infinity, with unfiltered nonbalanced state TV = o(a_k) (and on
  I_k, U_(k, k+m)/2^k = a_(k+m) + o(a_k) and signed defect S_(k, k+m) = o(a_k)).
  (c) EXACT SHARP POSTCRITICAL HIGH-COMPONENT SURVIVAL, LOG-FREE FAIR
  GRADIENT, AND GROWING VERIFIED POOLS (ZERO SUBSPACE THEOREM):
  (c1) For c = +-1, every fixed C >= 0, and sufficiently large fixed D = D(C),
  on every sufficiently large standard annulus I_k,
      2^(-k) U^high_(k, H(C))(k^D) asymp_C k^(-1/2 - C^2 / (2 C_*^2)).
  Full survival U_(k, H(C)) inherits the lower bound and is nonsummable across
  k through C = C_* (while U^high is summable for every C > C_*; for c = +5,
  pairs with 5 | n(n + 1) force full survival >= 2/5 - O(2^(-k))).
  (c2) For c = +-1, the uniform fair gradient obeys
      sup_s |h_ell(F_1 s) - h_ell(F_0 s)| << (1 + ell)^(-1/4),
  with diffusive lower bound >> ell^(-1/2) even at |d| asymp sqrt(ell).
  Conversely, for every c in {+1, -1, +5}, every j >= 1, and every d >= 2 j,
  the (j - 1)-step conditional state laws P^(j-1)(F_0(d, 0), .) and
  P^(j-1)(F_1(d, 0), .) (after j total steps from (d, 0)) have TV distance
  identically 1 (zero-import).
  (c3) For c = +-1, every state s, and every feasible j-bit left word w with
  j <= sqrt(L), |h_L(F_w s) - h_(L + j)(s)| << j/sqrt(1 + L)
  + (ln(2 + L)/(1 + L))^(1/4). Consequently, on a growing verified +1 pool
  [1, B_k] with T_k = max_(x <= B_k) tau_1(x), the post-entry signed defect
  from J = max(k, tau_(B_k)(n), tau_(B_k)(n+1)) onward on the active cohort
  J + T_k <= H - L_k is o(a_k) whenever T_k = o(sqrt(L_k)).
  (d) ARBITRARY-SCHEDULE EXACT KERNEL AND FERTILE-HEAD MOMENT CRITERIA:
  For 0 < theta <= 1/16, R = {odd z >= 1 : 3 nmid z, T_c^j z >= 2^(-theta j) z
  for all j >= 0}, F(z) = min_(j >= 0) T_c^j z, and mu = sum_(z in R) z^(-1) delta_z:
  assign each n = 2^g v in I_k (v odd) to w = v (if 3 nmid v) else odd w
  with 3 v + c = 2^e w, and then to the first minimizer z = T_c^i w in R of
  2^(theta j) T_c^j w with total lag r < (1 + theta^(-1))(k + 4); set
  A_(k z r) = #{n in I_k : assigned (z, r)} and
  Phi_H(z, T) = sum_(k >= 2) (z / (2^k sqrt(k))) sum_r A_(k z r) 1_{r + T > H_k}.
  (d1) For every c in {+1, -1, +5} and every finite integer schedule {H_k},
      sum_(k >= 2) k^(-1/2) Pr_(I_k)(tau_1(n) > H_k) = sum_(z in R) Phi_H(z, tau_1(z)) / z
  (zero-import). For c = +1, fixing C' > C_*, D sufficiently large for (c1),
  B_k = floor(k^D), b_k = H(C') + ceil(theta^(-1) log_2 B_k), any schedule
  H_k >= b_k (no upper cap on H_k), and W_H(T) = sum_(k >= 2 : H_k - b_k < T) k^(-1/2),
      int W_H(tau_1) d mu < infinity  ==>  sum_k 2^(-k) U_(k, H_k) < infinity
  (and hence universal reaching-one, the hypothesis of L315), with the scalar
  moment both necessary and sufficient for finiteness of the marginal kernel
  on polynomial H_k = floor(k^gamma) (gamma > 1: tau_1^(1/(2 gamma))),
  exponential H_k = floor(2^(c k)) (c > 0: sqrt(ln(2 + tau_1))), and
  constructed schedules for any prescribed unbounded slowly varying psi(tau_1).
  (d2) Unconditionally (zero-import at equality, all c in {+1, -1, +5}),
  int z^(delta_theta) d mu < infinity where delta_theta = 1 - H_2((1 - theta)/sigma)
  (delta_(1/16) = 0.024292...), giving
  int min(tau_(b(z))(z), z^q)^p d mu < infinity for any barrier function
  b(z) whenever q p <= delta_theta, alongside an explicit disjoint-chain
  static obstruction showing floor and occupation bounds alone cannot imply
  any positive power moment of unrestricted tau_(F(z))(z).
  [map: shortcut T_c]
status: proved
tier: 0
depends_on:
  - L315
  - L1000
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof|_proof]]: Complete proof of L13734: Vandehey-free multi-stage fairness partition and dual-partition logarithmic defect sum, effective full-range shift-RMS word-state TV cancellation (zero Subspace Theorem), pointwise linear-lag cancellation via Evertse-Schlickewei (2002) Theorem 3.1, sharp postcritical high-component survival order k^(-1/2 - C^2/(2 C_*^2)), dyadic maximal-Azuma log-free gradient O((1 + ell)^(-1/4)) and TV = 1 local wall, and arbitrary-schedule fertile-head arrival kernel and moment criteria.

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification suite for L13734 checking K_* - 1, C_*, delta_(1/16), reverse-gap max-atom <= (2/3)^r, exact fair gradient maxima for ell = 1..20, large-d coupling identity, TV = 1 local wall for j = 1..5, genuine theta = 1/16 fertile heads, exact marginal arrival-time kernel identity on actual tau_1, and recentering congruences.

***

**Establishes effective zero-Subspace-Theorem full-range shift-RMS
word-state TV cancellation $\|D_{k, h, p}/a_k\|_{L^2_v} \ll_K (p\log(2k)/k)^{1/4}$
across ALL $\lambda < K_* - 1 = 3.818841679306...$ via a self-contained
Vandehey-free multi-stage fairness partition and sharp logarithmic defect
sum $O_K(p\log(2k))$ (vs. raw entropy $\asymp_K \sqrt{k}$), pointwise
linear-lag cancellation for $\lambda < \frac{1}{2}\log_2 3$ via carded
Evertse–Schlickewei (2002) Theorem 3.1, exact sharp postcritical
high-component survival $2^{-k} U^{\mathrm{high}}_{k, H(C)}(k^D) \asymp_C k^{-1/2 - C^2/(2 C_*^2)}$
(nonsummable through $C_* = 8.383067881709...$), log-free uniform fair
gradient $O((1 + \ell)^{-1/4})$ with exact TV $= 1$ local wall, and
cap-free arbitrary-schedule fertile-head arrival kernel and moment criteria.**

## Statement

Use the shortcut map $T_c(x) = x/2$ ($x$ even), $(3x + c)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$ ($c \in \{+1, -1, +5\}$), $\sigma = \log_2 3$,
$\alpha = \sigma/2$, $K_* = (1 - \alpha)^{-1} = 4.818841679306...$,
$C_* = \sigma\sqrt{K_*}/(2 - \sigma) = 8.383067881709...$,
$H(C) = \lfloor K_* k + C\sqrt{k\ln k} \rfloor$,
$I_k = [2^k, 2^{k+1}) \cap \mathbb{Z}$, and
$\tau_b(x) = \inf\{j \ge 0 : T_c^j(x) \le b\}$ ($+\infty$ on miss). Write
$X_t = T_c^t(n)$, $Y_t = T_c^t(n+1)$, $A_t, B_t$ for their odd counts,
$d_t = A_t - B_t$, $I_t = 3^{(-d_t)_+} X_t - 3^{(d_t)_+} Y_t$,
$s_t = (d_t, I_t)$ for the adjacent pair state ($o = (0, 0)$), $F_q s$ for
the one-step transition driven by first-endpoint parity $q \in \{0, 1\}$,
$h_j(s)$ for fair balanced-fusion survival, $a_j = h_j(0, -1)$,
$\Gamma_{[M, M+2^k)}(t) = \mathbb{E}[d_t (-1)^{q_t(n)}]$,
$D_{k, h, p} = \frac{1}{2}\sum_{s \ne o}\sum_{w \in \{0, 1\}^p} |\Pr(s_h = s, W^X_{h:h+p} = w) - 2^{-p}\Pr(s_h = s)|$
($\epsilon^{\ne o}_{k, h} = D_{k, h, 1}$), $U_{k, H}$ for the count of
adjacent pairs $(n, n+1)$ ($n \in I_k$) not meeting and not both reaching $1$
within $H$ steps, and $U^{\mathrm{high}}_{k, H}(B)$ for the subset of
$U_{k, H}$ with at least one endpoint avoiding $[1, B]$ through step $H$.

- **(a) Effective zero-Subspace-Theorem full-range word-state TV cancellation.**
  Relative to
  [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]]
  and the Vandehey-free entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  and subsection `s14.1` (Eqs. 72–73) of
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  (zero `L1150`, zero `s14.4` / `L13549`, zero Subspace Theorem):
  - *(a1)* For $c = \pm 1$, every fixed $1 < K < K_*$, and
    $E = \{s_{\lfloor \delta k \rfloor} \ne o\}$ (sufficiently small
    $\delta > 0$), uniformly in the starting shift $M$ of a length-$2^k$
    interval,

    $$
    \mathrm{H}(s_h \mid E) \asymp_K \sqrt{k} \quad (k \le h \le K k),
    \qquad
    \sum_{h = k}^{\lfloor K k \rfloor} \left(\frac{D_{k, h, p}}{a_k}\right)^2
    \ll_K p\log(2 k) \quad (1 \le p = o(k)).
    $$

  - *(a2)* For $c = \pm 1$, $1 < K < K_*$, $k \le h \le K k$,
    $t = k - \lfloor \rho_0 k \rfloor$, full-period shift lattice
    $M_0 + 2^t v$, and $p\log(2 k) = o(k)$, uniformly in $M_0$,

    $$
    \|D_{k, h, p} / a_k\|_{L^2_v} \ll_K \left(\frac{p\log(2 k)}{k}\right)^{1/4},
    $$

    valid even for shift-dependent maximizing tests (and extending to
    $c = +5$ with $a_k = 1$).

- **(b) Pointwise linear-lag cancellation (published Subspace Theorem).**
  Relative to `L1000`, Vandehey-free `s02`/`s04`/`s14.1`, and carded
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1|Evertse–Schlickewei (2002), Theorem 3.1]]
  (implying the qualitative $p$-adic Subspace Theorem over $\mathbb{Q}$ at
  $S = \{\infty, 2, 3\}$, i.e., Schlickewei 1977 / Evertse Lecture Notes
  Ch. 9, Theorem 9.2), for $c = \pm 1$ and every fixed
  $0 < \lambda < \frac{1}{2}\log_2 3$, uniformly in the shift $M$ and
  $0 \le m \le \lambda k$,

  $$
  \sup_{M \in \mathbb{Z}} \max_{0 \le m \le \lambda k}
    \left(\bigl|\Gamma_{[M, M+2^k)}(k + m)\bigr| + \frac{\epsilon^{\ne o}_{k, k + m}}{a_k}\right)
  \longrightarrow 0 \qquad (k \to \infty),
  $$

  with unfiltered nonbalanced state TV $= o(a_k)$ (and on $I_k$,
  $U_{k, k+m}/2^k = a_{k+m} + o(a_k)$ and signed defect $S_{k, k+m} = o(a_k)$).

- **(c) Postcritical high-component survival, log-free fair gradient, and growing verified pools (zero Subspace Theorem).**
  - *(c1)* For $c = \pm 1$, every fixed $C \ge 0$, and sufficiently large
    fixed $D = D(C)$, on every sufficiently large standard annulus $I_k$,

    $$
    2^{-k} U^{\mathrm{high}}_{k, H(C)}(k^D) \asymp_C k^{-1/2 - C^2/(2 C_*^2)}.
    $$

    Full survival $U_{k, H(C)}$ inherits the lower bound and is nonsummable
    across $k$ through $C = C_*$ (whereas $U^{\mathrm{high}}$ is summable
    for every $C > C_*$; for $c = +5$, pairs with $5 \mid n(n + 1)$ force
    full survival $\ge 2/5 - O(2^{-k})$).

  - *(c2)* For $c = \pm 1$,
    $\sup_s |h_\ell(F_1 s) - h_\ell(F_0 s)| \ll (1 + \ell)^{-1/4}$
    (diffusive lower bound $\gg \ell^{-1/2}$ even at $|d| \asymp \sqrt{\ell}$).
    Conversely, for all $c \in \{+1, -1, +5\}$, every $j \ge 1$, and every
    $d \ge 2 j$, the $(j - 1)$-step conditional state laws
    $P^{j - 1}(F_0(d, 0), \cdot)$ and $P^{j - 1}(F_1(d, 0), \cdot)$ (after
    $j$ total steps from $(d, 0)$) have TV distance identically $1$
    (zero-import).
  - *(c3)* For $c = \pm 1$, every state $s$, and every feasible $j$-bit left
    word $w$ with $j \le \sqrt{L}$,
    $|h_L(F_w s) - h_{L + j}(s)| \ll j/\sqrt{1 + L} + (\ln(2 + L)/(1 + L))^{1/4}$.
    Consequently, on a growing verified $+1$ pool $[1, B_k]$ with
    $T_k = \max_{x \le B_k} \tau_1(x)$, the post-entry signed defect from
    $J = \max(k, \tau_{B_k}(n), \tau_{B_k}(n+1))$ onward on the active
    cohort $J + T_k \le H - L_k$ is $o(a_k)$ whenever $T_k = o(\sqrt{L_k})$.

- **(d) Arbitrary-schedule exact kernel and fertile-head moment criteria.**
  For $0 < \theta \le 1/16$,
  $R = \{\text{odd } z \ge 1 : 3 \nmid z,\; T_c^j z \ge 2^{-\theta j} z\;\forall j \ge 0\}$,
  $F(z) = \min_{j \ge 0} T_c^j z$, and $\mu = \sum_{z \in R} z^{-1}\delta_z$:
  assign each $n = 2^g v \in I_k$ ($v$ odd) to $w = v$ if $3 \nmid v$, else
  to odd $w$ with $3 v + c = 2^e w$, and then to the first minimizer
  $z = T_c^i w \in R$ of $2^{\theta j} T_c^j w$ with total lag
  $r < (1 + \theta^{-1})(k + 4)$; set
  $A_{k z r} = \#\{n \in I_k : \text{assigned }(z, r)\}$ and
  $\Phi_H(z, T) = \sum_{k \ge 2} \frac{z}{2^k\sqrt{k}}\sum_r A_{k z r}\mathbf{1}_{\{r + T > H_k\}}$.
  - *(d1)* For every $c \in \{+1, -1, +5\}$ and every finite integer
    schedule $\{H_k\}$,

    $$
    \sum_{k \ge 2} k^{-1/2}\Pr_{I_k}(\tau_1(n) > H_k)
    = \sum_{z \in R} \frac{\Phi_H(z, \tau_1(z))}{z}
    $$

    (zero-import). For $c = +1$, fixing $C' > C_*$, $D$ sufficiently large
    for (c1), $B_k = \lfloor k^D \rfloor$,
    $b_k = H(C') + \lceil \theta^{-1}\log_2 B_k \rceil$, any schedule
    $H_k \ge b_k$ (no upper cap on $H_k$), and
    $W_H(T) = \sum_{k \ge 2 : H_k - b_k < T} k^{-1/2}$,

    $$
    \int W_H(\tau_1)\, d\mu < \infty
    \;\Longrightarrow\;
    \sum_k 2^{-k} U_{k, H_k} < \infty
    $$

    (and hence universal reaching-one of all positive integers, the
    hypothesis of the equivalence
    [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).
    The scalar moment is both necessary and sufficient for finiteness of the
    marginal arrival kernel on polynomial $H_k = \lfloor k^\gamma \rfloor$
    ($\gamma > 1$: $\int \tau_1^{1/(2\gamma)}\, d\mu < \infty$), exponential
    $H_k = \lfloor 2^{c k} \rfloor$ ($c > 0$: $\int \sqrt{\ln(2 + \tau_1)}\, d\mu < \infty$),
    and constructed schedules for any prescribed nondecreasing unbounded
    slowly varying $\psi(\tau_1)$.

  - *(d2)* Unconditionally (zero-import at equality, all $c \in \{+1, -1, +5\}$),
    $\int z^{\delta_\theta}\, d\mu < \infty$ where
    $\delta_\theta = 1 - H_2((1 - \theta)/\sigma)$
    ($\delta_{1/16} = 0.024292...$), giving
    $\int \min(\tau_{b(z)}(z), z^q)^p\, d\mu < \infty$ for any barrier
    function $b(z)$ whenever $q p \le \delta_\theta$, alongside an explicit
    disjoint-chain static obstruction showing floor and occupation bounds
    alone cannot imply any positive power moment of unrestricted
    $\tau_{F(z)}(z)$.

The complete proof is on [the proof page](_proof.md).

## What it says

Resolves the subcritical pair-kernel cancellation problem across the entire
subcritical range $\lambda < K_* - 1 = 3.818841...$ effectively and without
the Subspace Theorem or conditional `L1150` (Clause (a)), slashing the
time-averaged word-state TV defect sum from $O_K(\sqrt{k})$ to
$O_K(p\log(2 k))$ despite the sharp $\asymp_K \sqrt{k}$ raw state entropy.
Clause (b) establishes shift-uniform pointwise linear-lag cancellation for
$\lambda < \frac{1}{2}\log_2 3$ via carded Evertse–Schlickewei (2002)
Theorem 3.1. Clauses (c)–(d) pin exact postcritical high-component survival
$k^{-1/2 - C^2/(2 C_*^2)}$, remove the logarithmic factor from the uniform
fair gradient, and provide an exact arbitrary-schedule fertile-head arrival
kernel and cap-free scalar moment criterion for pair-survival summability.

## What it does not give

- Critical and postcritical signed-defect cancellation between
  $(1 + \lambda) k$ and verified-pool entry remains open, as does any
  positive power moment of unrestricted $T_F = \tau_{F(z)}(z)$.
- In Clause (d1), when $W_H(\infty) = \infty$, finiteness of
  $\int W_H(\tau_1)\, d\mu$ already requires $\tau_1(z) < \infty$ for every
  $z \in R$ (equivalent via head assignment to universal reaching-one); the
  criterion does not supply that premise, but converts any such scalar moment
  into quantitative pair-survival summability $\sum_k 2^{-k} U_{k, H_k} < \infty$
  across arbitrary unbounded schedules.

## What was on file and what is new

- **On file:** `L1000` and `L315` established the fair pair-absorption model
  and the reaching-one equivalence, while Vandehey-free `s02`, `s04`, and
  `s14.1` (Eqs. 72–73) supplied the offset-law information inequalities.
- **New here:** self-contained Vandehey-free multi-stage fairness partition
  (avoiding conditional `L1150`), effective zero-Subspace-Theorem full-range
  shift-RMS word-state TV cancellation across all $\lambda < K_* - 1$,
  logarithmic defect sum $O_K(p\log(2k))$ vs. sharp $\sqrt{k}$ entropy,
  pointwise linear-lag cancellation ($\lambda < \frac{1}{2}\log_2 3$), sharp
  postcritical high-component survival $k^{-1/2 - C^2/(2 C_*^2)}$, log-free
  $O((1 + \ell)^{-1/4})$ gradient and exact TV $= 1$ local wall, and
  arbitrary-schedule fertile-head arrival kernel and moment criteria.

## Standing

Proved, tier 0 (author-recorded). Zero Alpöge premises, zero conditional
`L1150` imports, and zero `s14.4` / `L13548` / `L13549` (Vandehey) imports.
Clauses (a), (c), and (d) are **zero-Subspace-Theorem** (with Clause (c2)'s
TV $= 1$ wall, Clause (d1)'s arrival kernel, and Clause (d2)'s
$\delta_\theta$ equality 100% zero-import); only Clause (b) uses carded
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1|Evertse–Schlickewei (2002), Theorem 3.1]].

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Narrow the uniform fair-gradient exponent from $[1/4, 1/2]$ and
  attack the critical-to-pool signed defect gap.
