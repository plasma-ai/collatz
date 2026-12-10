---
name: theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality
desc: |
  Upper-relaxation cycle barrier and 278-phase frozen-height optimality:
  fixed-length impossibility of arbitrary positive gap; cyclic
  difference-inequality projection and sharp ramp thresholds (125/138,
  188/196); flat height-143/2 arbitrary-tolerance family and exact
  lower-product separation from L13578; plus the 278-phase countermodel
  (Lambda < 2^(-100), literal projected rise interval, and determinant-1
  optimality over the unrestricted frozen height sum).
tags: []
sources: []
id: L13764
statement: |
  In an integer-period numerical upper-relaxation profile of length m >= 1,
  each cyclic phase j in Z/mZ carries a positive rational height H_j and an
  integer rise kappa_j satisfying 2 <= kappa_j <= H_j, with total rise
  K := sum_(j=0)^(m-1) kappa_j, integer period P, positive logarithmic period
  gap Lambda := P ln 2 - K ln 3 > 0, and virtual minimum x_0 := 2^(H_0) - 1.
  Put theta := log_2 3.
  (a) FIXED-LENGTH IMPOSSIBILITY OF ARBITRARY TOLERANCE: For any fixed finite
  heights H_0, ..., H_(m-1), the set K_set of attainable integer rise totals K
  is a finite subset of [2m, sum_(j=0)^(m-1) floor(H_j)]. Whenever K_set is
  nonempty and P is free subject to Lambda > 0, the exact minimum positive gap
  is Lambda_min(K_set) = (ln 2) min_(K in K_set) (ceil(K theta) - K theta) > 0
  (strictly positive by unique factorization; in particular
  Lambda_min >= ln(1 + 3^(-max K_set))). Hence no fixed length m can realize
  arbitrarily small positive Lambda or arbitrarily large violation factors
  against 1 / (3 x_0 + 1). Moreover, 2^H - 1 > 2^(floor(H)) holds iff
  H > log_2(2^(floor(H)) + 1) (failing already at H = 101/100), and
  kappa_j <= H_j on H_(j+1) <= H_j + (theta - 1) kappa_j - 1 excludes
  geometric multiplier mu >= theta for every m >= 2.
  (b) CYCLIC DIFFERENCE-INEQUALITY PROJECTION AND SHARP RAMP THRESHOLDS:
  (b1) For fixed heights H_0, ..., H_(m-1), site bounds l_j <= kappa_j <= u_j,
  and cyclic upper-sum constraints sum_(t=0)^(w-1) kappa_((i+t) mod m) <= C,
  extended prefix sums S_(j+m) = S_j + K encode every constraint as a
  difference inequality S_((i+w) mod m) - S_i <= C - t K
  (t = floor((i + w) / m), reverse edges S_i - S_((i+1) mod m) <= -l_i +
  floor((i + 1) / m) K). An integer K is feasible iff t_gamma K <= C_gamma for
  every simple directed cycle gamma, giving an exact integer interval K_m with
  matching primal shortest-path integer rises and dual cycle/path certificates.
  (b2) For rationals H >= 2 and 1 < mu < theta with (theta - mu) H >= theta,
  heights H_j := H mu^j (0 <= j < m), fixed kappa_(m-1) = 2, and elementary
  step H_(j+1) <= H_j + (theta - 1) kappa_j - 1 (or with 117/200 in place of
  theta - 1), the rise box l_j := max(2, ceil(((mu - 1) H_j + 1) /
  (theta - 1))) <= floor(H_j) =: h_j (0 <= j < m - 1) is nonempty and attains
  exactly [A_m, B_m] = [2 + sum_(j < m-1) l_j, 2 + sum_(j < m-1) h_j]. For
  every tolerance eps in (0, ln 2) (delta := eps / ln 2), any convergent a/q
  of theta with q > 3 / delta guarantees a hit whenever B_m - A_m + 1 >= q
  (m >= m_q), and unimodular enumeration exhaustively certifies m < m_q. At
  H_0 = 143/2 = 71.5 and mu = 140117/100000 = 1.40117 (with either theta - 1
  or 117/200): Lambda < 1 / (3 x_0 + 1) first holds at m = 125 and holds for
  every m >= 138 (fails at m = 137; grid from m = 143 with
  q = 31150961018190238869556); Lambda < 2^(-100) first holds at m = 188 and
  holds for every m >= 196 (fails at m = 195; grid from m = 205 with
  q = 35270892459770675836042178475339).
  (c) FLAT HEIGHT-143/2 FAMILY AND EXACT SEPARATION FROM L13578:
  (c1) Under the length-m generalization of the 508 clock rows (evaluated at
  every cyclic start), 1,946 matrix guards (thresholds >= 20000), and 834 pair
  guards (threshold 500000000) in evidence/assets/c8_witness.json, setting
  H_j = 143/2 and kappa_j in [2, 15] (with kappa_(m-1) = 2) places every phase
  in source cofactor cells [76, 82] through [94, 100] (states 167-170), leaves
  all matrix and pair guards inactive, and passes all 508 clock rows because
  the minimum cap/width ratio among rows triggered at 143/2 is 106/7 > 15
  (at row (7, 80, 106), making 15 the sharp uniform integer rise cap). It
  attains every integer K in [2m, 15m - 13] (or [2m, 15m] without pinning
  kappa_(m-1) = 2), achieving arbitrarily small positive Lambda for large m;
  with kappa_(m-1) = 2, exact first admissible lengths are
  m = 13708814591559906418 (for Lambda < 1/(3 x_0 + 1),
  K_* = 205632218873398596256) and m = 25210373950641581713540246404 (for
  Lambda < 2^(-100), K_* = 378155609259623725703103696043).
  (c2) Every genuine positive rational shortcut cycle (with odd denominators
  and at least one odd state, including every (V2) cycle of L13578) has odd
  minimum x_min and satisfies Lambda = sum_(odd) ln(1 + 1/(3 x_i)) >=
  ln(1 + 1/(3 x_min)) >= 1 / (3 x_min + 1). Thus L13578 establishes sharpness
  of the upper height-sum ceiling within exact dynamics obeying this lower
  product cut, whereas upper-relaxation countermodels violate it.
  (d) 278-PHASE COUNTERMODEL, LITERAL PROJECTED INTERVAL, AND UNRESTRICTED
  FROZEN-HEIGHT OPTIMALITY:
  (d1) The frozen 278-phase rational profile in evidence/assets/c8_witness.json
  (H_0 = min_j H_j = 143/2, H_1 = 907/10 != mu H_0, max_j H_j =
  6.036442... * 10^33, kappa_277 = 2,
  K = 13440970859239502078545727538664847,
  P = 21303434785180428533047172490611389) passes all 278 profile conditions
  (phaseGood, H_j >= 143/2, 117/200 elementary step, incoming cap
  kappa_(j-1) <= 72 * 199^2 * H_j, local pair H_(j+2) <= 1.40117^2 H_j, local
  single H_(j+1) <= (23313/20000) * 1.40117 H_j), all 17,330 applicable
  comparisons of the 508 clock rows, all 1,284 applicable comparisons of the
  1,946 matrix cases, and all 525 applicable comparisons of the 834 pair cases.
  Its virtual minimum x_0 = 2^(143/2) - 1 lies in (2^71, 2^72), while its gap
  Lambda_U = P ln 2 - K ln 3 = 1.804594... * 10^(-35) lies in (2^(-116),
  2^(-115)) subset (0, 2^(-100)), violating 1 / (3 x_0 + 1) by a factor
  strictly in (5.531 * 10^12, 5.532 * 10^12). Its width-two clock row
  (2, 72, 84) falsifies the Clause (b2) geometric ramp at j = 0 (which forces
  kappa_0 >= 51, kappa_1 >= 71, hence kappa_0 + kappa_1 >= 122 > 84).
  (d2) With the 278 heights and cofactor cells fixed under the literal profile
  conditions (where incoming at j = 0 caps kappa_277 <= 203865948 and zero
  clock rows wrap past index 278), cyclic difference-inequality projection
  gives the exact attainable integer rise interval
  [13404889324064656160898841379619366, 13477052394414347996192613754199754]
  (pinning kappa_277 = 2 lowers only the upper endpoint by 203865946 to
  13477052394414347996192613550333808).
  (d3) The lower neighbor (p_d, q_d) = (25093273470630224375724752033753782,
  15832092847125917965674500891074695) satisfies P q_d - K p_d = 1,
  p_d ln 2 - q_d ln 3 < 0, and
  K + q_d = 29273063706365420044220228429739542 >
  26616654430342583437212071849902203 = sum_(j=0)^(277) floor(H_j).
  Consequently, (P, K) uniquely minimizes the positive integer-period gap
  P' ln 2 - K' ln 3 > 0 over ALL integer pairs with
  1 <= K' <= sum_(j=0)^(277) floor(H_j) — the entire unrestricted frozen
  height capacity, even after dropping every clock, matrix, pair, cofactor,
  incoming-cap, and final-rise constraint.
  [map: shortcut T (lower-product separation) and upper-relaxation profile]
status: proved
tier: 0
depends_on:
  - L13578
created: 2026-12-10T07:22:09Z
updated: 2026-12-10T07:22:09Z
---

# theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_proof|_proof]]: Proof of L13764: fixed-length positive-gap impossibility, cyclic difference-inequality projection duality, parametric geometric-ramp Weyl grid and exact thresholds (125/138 and 188/196), flat height-143/2 family and L13578 lower-product separation, literal 278-phase projected rise interval, and determinant-1 optimality over the unrestricted frozen height sum.

[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/evidence/_index|evidence/]]: Zero-assert exact Fraction and 800-bit flint.arb verification suite for L13764 certifying the frozen 278-phase rational countermodel (17,330 clock, 1,284 matrix, 525 pair checks), both literal and kappa_277 = 2 projected rise intervals, determinant-1 unrestricted frozen-height optimality, geometric-ramp thresholds 125/138 and 188/196, cyclic projection duality, and the flat height-143/2 family.

***

**No fixed-length integer-period upper-relaxation profile can realize arbitrarily small positive gap $\Lambda = P \ln 2 - K \ln 3 > 0$; cyclic difference-inequality projection and continued-fraction grids determine sharp parametric ramp thresholds (`125 / 138` for $\Lambda < 1/(3 x_0 + 1)$ and `188 / 196` for $\Lambda < 2^{-100}$ at $\mu = 1.40117, H_0 = 71.5$), a flat height-$143/2$ family achieves arbitrary tolerance as $m \to \infty$ in exact contrast to the lower product cut $\Lambda \ge 1/(3 x_{\min} + 1)$ satisfied by every genuine rational cycle of `L13578`, and the frozen 278-phase countermodel ($\Lambda < 2^{-100}$, violating $1/(3 x_0 + 1)$ by over $5.531 \times 10^{12}\times$ while passing all `17,330` clock, `1,284` matrix, and `525` pair checks) uniquely minimizes the positive integer-period gap over the entire unrestricted frozen height capacity $\sum_{j = 0}^{277} \lfloor H_j \rfloor$.**

## Statement

In an integer-period numerical upper-relaxation profile of length $m \ge 1$,
each cyclic phase $j \in \mathbb{Z}/m\mathbb{Z}$ carries a positive rational
height $H_j$ and integer rise $\kappa_j$ with $2 \le \kappa_j \le H_j$, total
rise $K := \sum_{j = 0}^{m - 1} \kappa_j$, integer period $P$, positive gap
$\Lambda := P \ln 2 - K \ln 3 > 0$, and virtual minimum
$x_0 := 2^{H_0} - 1$. Put $\theta := \log_2 3$.

- **(a) Fixed-length impossibility of arbitrary tolerance.** For any fixed
  finite heights $H_0, \dots, H_{m - 1}$, the set $\mathcal{K}$ of attainable
  integer totals is a finite subset of $[2m, \sum_{j = 0}^{m - 1} \lfloor H_j \rfloor]$.
  When $\mathcal{K} \ne \emptyset$ and $P$ is free subject to $\Lambda > 0$,
  the exact minimum positive gap is
  $\Lambda_{\min}(\mathcal{K}) = (\ln 2) \min_{K \in \mathcal{K}} (\lceil K \theta \rceil - K \theta) > 0$
  (with $\Lambda_{\min} \ge \ln(1 + 3^{-\max \mathcal{K}})$), so arbitrarily
  small positive tolerance at a fixed $m$ is impossible. Moreover,
  $2^H - 1 > 2^{\lfloor H \rfloor}$ holds iff
  $H > \log_2(2^{\lfloor H \rfloor} + 1)$ (failing at $H = 101/100$), and
  $\kappa_j \le H_j$ on $H_{j + 1} \le H_j + (\theta - 1)\kappa_j - 1$ rules
  out $\mu \ge \theta$ for all $m \ge 2$.
- **(b) Cyclic difference-inequality projection and sharp geometric-ramp thresholds.**
  - **(b1) Exact cyclic clock projection.** For fixed heights, site bounds
    $l_j \le \kappa_j \le u_j$, and cyclic upper-sum constraints
    $\sum_{t = 0}^{w - 1} \kappa_{(i + t) \bmod m} \le C$, extended prefix
    sums $S_{j + m} = S_j + K$ reduce integer feasibility of $K$ to
    $t_\gamma K \le C_\gamma$ over all simple directed cycles $\gamma$ of the
    difference-constraint graph, producing an exact integer interval
    $\mathcal{K}_m$ with matching primal shortest-path rises and dual
    certificates.
  - **(b2) Parametric geometric ramp.** For rationals $H \ge 2$ and
    $1 < \mu < \theta$ with $(\theta - \mu) H \ge \theta$, heights
    $H_j := H \mu^j$, fixed $\kappa_{m - 1} = 2$, and elementary step
    $H_{j + 1} \le H_j + (\theta - 1)\kappa_j - 1$ (or coefficient $117/200$),
    the rise box
    $l_j := \max(2, \lceil ((\mu - 1) H_j + 1) / (\theta - 1) \rceil) \le \lfloor H_j \rfloor =: h_j$
    ($0 \le j < m - 1$) attains exactly
    $[A_m, B_m] = [2 + \sum_{j < m - 1} l_j,\, 2 + \sum_{j < m - 1} h_j]$.
    For $\varepsilon \in (0, \ln 2)$ ($\delta := \varepsilon / \ln 2$), a
    convergent $a/q$ of $\theta$ with $q > 3/\delta$ certifies all $m \ge m_q$
    ($B_m - A_m + 1 \ge q$), and unimodular enumeration exhaustively certifies
    $m < m_q$. At $H_0 = 143/2 = 71.5$ and $\mu = 140117/100000 = 1.40117$
    (under either $\theta - 1$ or $117/200$): $\Lambda < 1/(3 x_0 + 1)$ first
    hits at **$m = 125$** and holds for **all $m \ge 138$** (fails at $137$,
    grid from $143$ with $q = 31150961018190238869556$); $\Lambda < 2^{-100}$
    first hits at **$m = 188$** and holds for **all $m \ge 196$** (fails at
    $195$, grid from $205$ with $q = 35270892459770675836042178475339$).
- **(c) Flat height-$143/2$ family and exact lower-product separation from `L13578`.**
  - **(c1) Flat family.** In the length-$m$ generalization of the `508` clock
    rows, `1,946` matrix guards (thresholds $\ge 20{,}000$), and `834` pair
    guards (threshold $5 \times 10^8$) in `evidence/assets/c8_witness.json`,
    constant $H_j = 143/2$ with $\kappa_j \in [2, 15]$ ($\kappa_{m - 1} = 2$)
    lies in cofactor states `167–170`, bypasses all matrix and pair guards, and
    passes all `508` clock rows because the minimum triggered cap/width ratio
    is $106/7 > 15$ (at row `(7, 80, 106)`, sharp for uniform integer caps).
    It attains every integer $K \in [2m, 15m - 13]$ (or $[2m, 15m]$ without
    pinning $\kappa_{m - 1} = 2$), giving arbitrary tolerance at large $m$;
    with $\kappa_{m - 1} = 2$, exact first lengths are
    `13708814591559906418` ($K_* = 205632218873398596256$) for
    $\Lambda < 1/(3 x_0 + 1)$ and `25210373950641581713540246404`
    ($K_* = 378155609259623725703103696043$) for $\Lambda < 2^{-100}$.
  - **(c2) Separation from `L13578`.** Every genuine positive rational
    shortcut cycle (with odd denominators and an odd state, including all
    `(V2)` cycles of
    [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]])
    has odd minimum $x_{\min}$ and obeys
    $\Lambda = \sum_{\text{odd}} \ln(1 + 1/(3 x_i)) \ge \ln(1 + 1/(3 x_{\min})) \ge 1/(3 x_{\min} + 1)$.
- **(d) 278-phase rational countermodel, literal projected interval, and unrestricted frozen-height optimality.**
  - **(d1) 278-phase witness and ramp falsification.** The frozen 278-phase
    profile in `evidence/assets/c8_witness.json` ($H_0 = 143/2$,
    $H_1 = 907/10 \ne \mu H_0$, $\max_j H_j = 6.036442... \times 10^{33}$,
    $\kappa_{277} = 2$, $K = 13440970859239502078545727538664847$,
    $P = 21303434785180428533047172490611389$) satisfies all `278` profile
    conditions (`phaseGood`, $H_j \ge 143/2$, `117/200` elementary step,
    incoming cap $\kappa_{j - 1} \le 72 \cdot 199^2 H_j$, local pair
    $1.40117^2$, local single $(23313/20000) \cdot 1.40117$), all `17,330`
    applicable clock comparisons, all `1,284` applicable matrix comparisons,
    and all `525` applicable pair comparisons. Its virtual minimum satisfies
    $2^{71} < x_0 = 2^{143/2} - 1 < 2^{72}$, and its positive period gap
    satisfies
    $2^{-116} < \Lambda_U = 1.804594... \times 10^{-35} < 2^{-115} < 2^{-100}$,
    violating $1/(3 x_0 + 1)$ by a factor strictly in
    $(5.531 \times 10^{12},\, 5.532 \times 10^{12})$. Simultaneously, its clock
    row `(2, 72, 84)` falsifies the `(b2)` geometric ramp at $j = 0$
    ($\kappa_0 \ge 51, \kappa_1 \ge 71 \implies \kappa_0 + \kappa_1 \ge 122 > 84$).
  - **(d2) Literal projected rise interval.** With the 278 heights and
    cofactor cells fixed under the literal profile conditions (where
    `incoming` at $j = 0$ caps $\kappa_{277} \le 203865948$ and zero clock
    rows wrap past index `278`), cyclic difference-inequality projection yields
    the exact attainable integer rise interval
    `[13404889324064656160898841379619366, 13477052394414347996192613754199754]`
    (additionally pinning $\kappa_{277} = 2$ lowers only the upper endpoint by
    `203,865,946` to `13477052394414347996192613550333808`).
  - **(d3) Unrestricted frozen-height optimality.** The lower neighbor
    $(p_d, q_d) = (25093273470630224375724752033753782, 15832092847125917965674500891074695)$
    satisfies $P q_d - K p_d = 1$, $p_d \ln 2 - q_d \ln 3 < 0$, and
    $K + q_d = 29273063706365420044220228429739542 > 26616654430342583437212071849902203 = \sum_{j = 0}^{277} \lfloor H_j \rfloor$.
    Hence $(P, K)$ uniquely attains the smallest positive integer-period gap
    over ALL integer pairs with $1 \le K' \le \sum_{j = 0}^{277} \lfloor H_j \rfloor$,
    even after discarding all clock, matrix, pair, cofactor, incoming-cap, and
    final-rise constraints.

The complete proof is on [the proof page](_proof.md).

## What it says

This claim characterizes the exact power and structural barrier of pure
upper-envelope clock/matrix/pair relaxations in cycle-length lower-bound
engines:

1. **Why upper-only numerical relaxations cannot close $x_{\min} \in (2^{71}, 2^{72})$ alone.**
   The 278-phase witness in Clause `(d1)` satisfies every local rise,
   cofactor-cell, incoming-cap, clock-row, lifted-matrix, and pair-determinant
   upper bound yet violates the elementary lower product cut
   $\Lambda \ge 1/(3 x_0 + 1)$ by more than $5.531 \times 10^{12}\times$ (and
   the flat family `(c1)` achieves arbitrary violation factors at large $m$).
   Any cycle exclusion engine must keep lower product cuts or arithmetic
   valuation coupling active alongside upper height envelopes.
2. **Exact sharpness of both the geometric ramp and the frozen 278-phase heights.**
   Clause `(a)` rules out tolerance-free fixed-length violation thresholds,
   while Clause `(b)` isolates the exact controlling resource: the attainable
   integer rise interval $\mathcal{K}_m$. On the frozen 278 heights of `(d)`,
   not only is the literal projected interval determined exactly (with no
   silent $\kappa_{277} = 2$ restriction), but the determinant-$1$ lower
   neighbor `(d3)` proves that $(P, K)$ uniquely achieves the smallest possible
   positive integer-period gap over the **entire** unrestricted capacity
   $\sum_{j = 0}^{277} \lfloor H_j \rfloor$.
3. **Clean structural separation from `L13578`.**
   Clause `(c2)` shows that the `(V2)` positive rational cycles of
   [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
   obey $\Lambda \ge 1/(3 x_{\min} + 1)$ identically, so `L13578` obstructs
   tightening upper height sums within exact rational dynamics, whereas
   Clause `(d)` exhibits numerical profiles outside the lower product cut.

## What it does not give

- **No construction of a genuine Collatz cycle and no refutation of `L526`.**
  The 278-phase profile and flat height-$143/2$ family are purely numerical
  upper-relaxation points that violate the exact lower product cut `(c2)`;
  they do not model integer Collatz orbits and do not obstruct cycle exclusion
  engines that retain lower product cuts or marked-population convolutions.
- **No universal lower bound on variable-length table engines.** Clause `(d3)`
  certifies optimality at the frozen 278 rational heights; optimizing a
  smallest feasible length across arbitrary variable-height schedules is a
  separate problem.

## What was on file and what is new

- **On file:**
  [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
  established sharpness and asymptotic exactness of Simons–de Weger's ceiling
  on genuine `(V2)` rational cycles.
- **New here:** the fixed-length impossibility theorem `(a)`, exact cyclic
  difference-inequality projection and sharp parametric geometric-ramp
  thresholds `125 / 138` and `188 / 196` `(b)`, the flat height-$143/2$
  arbitrary-tolerance family and explicit lower-product separation from
  `L13578` `(c)`, and the self-contained verification of the 278-phase
  countermodel with its literal projected rise interval and unrestricted
  frozen-height determinant-$1$ optimality certificate `(d)`.

**The search behind "new".** Checked `wiki/lemmas.md` and `wiki/theory/g0_cycles/`
for `upper-relaxation`, `278-phase`, `13440970859239502078545727538664847`, and
`frozen-height`; no existing claim card records the upper-relaxation barrier or
frozen-height optimality theorem.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (tier 0)]]
  provides the `(V2)` positive rational cycle family contrasted in Clause
  `(c2)` via the lower product cut $\Lambda \ge 1/(3 x_{\min} + 1)$.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/evidence/main.py
```

Both default and `--quick` modes finish in under two seconds using exact
`Fraction` arithmetic, 800-bit `flint.arb` enclosures, and the frozen witness
asset `evidence/assets/c8_witness.json`.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Keep lower product cuts and arithmetic valuation coupling explicitly
  present in all cycle-length lower-bound relaxations toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
