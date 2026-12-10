---
name: theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts
desc: |
  Joint Group-1/2 fine-piece marginal retention lemma, translated-interval
  d in {-1, 1, 5} parity lift and tilted-head local-to-global transfer
  giving unconditional log-free all-X natural density E_d(X, B) <<_d
  X B^(-0.0781) via L13632 + L13707(a), parametric 14-state guarded-clock
  and two-window negative-variation transfers, freely-placed return chord
  bound (24/13) S_12(theta) + (697/2304) m, and zero-import single-peak
  obstruction.
tags: []
sources: []
id: L13708
statement: |
  Let T_d(x) = x/2 (even), (3x + d)/2 (odd) be the shortcut map on Z_(>= 1)
  for d in {-1, 1, 5}, with F_d(x) = min_(j >= 0) T_d^j(x),
  E_d(X, B) = #{1 <= x <= X : F_d(x) > B}, alpha = log_2 3, theta = 1/alpha,
  and normalized odd-count profile B(j/h) = (alpha a_j(x) - j)/h (linearly
  interpolated), within the dual-spectral framework of L13528, L13531, L13533,
  L13537, L13609, and L13630-L13632 (ineffective onset via the finite-place
  Subspace Theorem).
  (a) JOINT GROUP-1/2 ALLOCATION, GENERAL LOCAL-TO-GLOBAL TRANSFER, AND
  UNCONDITIONAL L13632-BACKED ALL-X NATURAL DENSITY:
  (i) (Joint Group-1/2 marginal retention, unconditional given L13533)
  For horizon L > 1, budget B_0 = L - 1, selected arches of total length
  u in (0, B_0) placed in Group 1 with joint retention probability q = 1/12
  and omission weight t_A = 11/12, remaining fine length v = L - u, and cell
  weights c(p) = max(1, alpha p), r(p) = min(1, alpha p)/c(p), any separate
  Group-1/2 fine-piece allocations x_(1 k), x_(2 k) >= 0 with
  sum_k x_(g k) <= r(p), sum_(g, k) x_(g k) <= 1, and t_k = 1 - 1/k >= 1/12
  satisfying the three fine budgets
    E[sum_k c t_k x_(1 k)] <= (B_0 - t_A u)/v,
    E[sum_k c (t_k - q) x_(1 k)] <= t_A (B_0 - u)/v,
    E[sum_k c t_k x_(2 k)] <= B_0/v
  realize exact marginal retention 1 - t_k on every fine piece while meeting
  budget <= B_0 in every realization of both groups.
  (ii) (Local-to-global transfer for d in {-1, 1, 5})
  Any translated-interval parity bound on 2^h consecutive integers for T_1
  transfers to T_d (d in {-1, 1, 5}) with multiplicative loss <= |d|.
  Consequently, if for fixed L > 1, beta in (0, 1), C_* > 0, and reserve
  sigma_0 > 0 every translated interval of 2^h integers (h sufficiently large)
  has at most 2^((beta - sigma_0 + C_* d_0) h) starts (for d_0 >= 0) obeying
  min_[0, L] B >= -d_0, then for every d in {-1, 1, 5}: pairwise-distinct
  T_d-segments visit O_d(V^beta) integers <= V; full-floor 24 h-odd-source
  survivors in [2^h, 2^(h+1)) number O_d(2^(beta h)); for every fixed
  0 < c <= 1/16 with C_* L c < sigma_0, c-tilted heads in [2^(h-1), 2^h)
  number O_d(2^(beta h)); and by L13707(a) (which uses Vandehey-free
  entropy_route s02, s04, s08, and s14 Sections 14.1-14.3 only),
    E_d(X, B) <<_d X B^(-(1 - beta))   for all X, B >= 1.
  (iii) (Unconditional L13632-backed instance)
  Instantiating (ii) with L13632's archived dual-spectral bound at
  L = 44/25, p_0 = 15773/25000 < 1/alpha, nu = 5761472256199/6250000000000
  < 9219/10000 = beta (using c = 2^(-18) < (1 - alpha p_0)/2) yields
  unconditionally (relative to L13632 + L13707(a), ineffective onset) for
  all d in {-1, 1, 5} and all X, B >= 1:
    E_d(X, B) <<_d X B^(-781/10000) = X B^(-0.0781).
  (b) PARAMETRIC 14-STATE GUARDED-CLOCK TRANSFER (CONDITIONAL ON LOCAL HEAD
  INPUT): If the translated local head bound of (a)(ii) holds at L = 1.756,
  b_* = 1 - beta = 0.082506, and C_* = 0.587 with strict reserve sigma_0 > 0
  at d_0 = 0, then the 14-state light-drop-monotone clock (with exact integer
  recurrence X_0 = 10^9, X_(j+1) = max(0, ceil((522494 X_j - 18000 * 10^9) /
  587000)) summing to 5451578319 / 10^9 and clock coefficient 1.756 * 0.631,
  giving <= 15.512504 at s = 1 and <= 13.225748 at s = 0, both < 15.513 < 16)
  implies d_tau <= 1 - 0.082506 tau for every 0 < tau < 1 and, at half floor,
  N(H) <= C H^3 2^(0.958748 H) (asymptotic exponent 0.958747).
  (c) PARAMETRIC TWO-WINDOW NEGATIVE-VARIATION STOPPING TRANSFER (CONDITIONAL
  ON SCHEDULE INPUTS): Consider protected paths whose normalized total negative
  variation over the 4 h test is at most 1/K. Given any pair of variable-order
  affine schedules (C, M, m) and (C_0, M_0, m_0) obeying f <= C a - M s
  (s < 0), f <= C a - m s (s >= 0), a >= 1/2, and a >= 27/52 - s_+/2 (and
  similarly for (C_0, M_0, m_0)), cascading the two windows forces
  N_1 + N_2 >= (T - C + m b)/q + max(0, (T - C_0(1 + b))/M_0) (q = M - m).
  For Schedule I = (0.91011, 0.39710, 0.1129) followed by Schedule II =
  (0.908208, 0.45031, 0.034), this yields half-floor pullback < 0.95799 at
  K = 42 (T = 0.9159799); cascading Schedule II twice yields pullback < 0.955
  at K = 224 (T = 0.9099999), both with total duration < 4.
  (d) FREELY-PLACED RETURN CHORD BOUND AND ZERO-IMPORT SINGLE-PEAK OBSTRUCTION:
  (i) For any valid order-12 spectral bound S_12(theta) from L13630 + L13533,
  protected paths on [0, 24/13] returning to 0 at both ends with all positive
  excursions of length <= m obey head <= (24/13) S_12(theta) + (697/2304) m
  with freely placed return times; in particular, whenever S_12(theta) <=
  0.491970 (so (24/13) S_12(theta) < 0.908253), m = 1/175 gives half-floor
  pullback < 0.955.
  (ii) Wholly zero-import: on the single-peak profile B(t) = min(t, L - t)/4,
  every disjoint family of pieces of total length u and max piece length w
  incurs sum |Delta_j| >= (u - w)/4 despite zero endpoint drop and zero
  excursion excess.
  [map: shortcut T_d]
status: proved
tier: 0
depends_on: [L13528, L13531, L13533, L13537, L13609, L13630, L13631, L13632, L13707]
created: 2026-12-08T15:05:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_proof|_proof]]: Complete proof of L13708: joint Group-1/2 marginal retention lemma, translated-interval d in {-1, 1, 5} parity lift and tilted-head local-to-global transfer giving unconditional E_d(X, B) <<_d X B^(-0.0781) via L13632 + L13707(a), parametric 14-state guarded-clock transfer (< 15.513 < 16), parametric two-window negative-variation transfer (K = 42, 224), freely-placed return 697/2304 chord bound, and zero-import single-peak obstruction.

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/_index|evidence/]]: Exact rational and 110-dps mpmath.iv verification suite for L13708 checking
Group-1/2 marginal retention and budget inequalities, signed/translated
parity lift for d in {-1, 1, 5}, L13632-backed B^(-0.0781) tilted-head
margin and Nashida ratio (> 22,275x), exact 14-state guarded clock
recurrence (< 15.513 < 16, s = 0 bound <= 13.225748), two-window stopping
inequalities (K = 42, 224), 697/2304 chord bound, and single-peak
obstruction.

***

**Establishes the joint Group-1/2 fine-piece marginal retention lemma, the
translated-interval `d in {-1, 1, 5}` parity lift and tilted-head
local-to-global transfer yielding unconditional log-free all-`X` natural
density `E_d(X, B) <<_d X B^(-0.0781)` (`> 22,275x` Nashida's recorded `c'`)
via `L13632 + L13707(a)`, the parametric 14-state guarded-clock and two-window
negative-variation transfers, the freely-placed return bound
`(24/13) S_12(theta) + (697/2304) m`, and the zero-import single-peak
obstruction `sum |Delta_j| >= (u - w)/4`.**

## Statement

For the shortcut map $T_d(x) = x/2$ ($x$ even), $(3x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$ ($d \in \{-1, 1, 5\}$), put
$F_d(x) := \min_{j \ge 0} T_d^j(x)$,
$E_d(X, B) := \#\{1 \le x \le X : F_d(x) > B\}$, $\alpha := \log_2 3$,
$\theta := 1/\alpha$, and $B(j/h) := (\alpha a_j(x) - j)/h$ (linearly
interpolated), under the dual-spectral framework of `L13528`–`L13632`:

- **(a) Joint Group-1/2 allocation, general transfer, and unconditional `L13632`-backed density.**
  - *(i)* Placing selected arches of total length $u \in (0, B_0)$ ($B_0 = L - 1$)
    in Group 1 with joint retention $q = 1/12$, $t_A = 11/12$, and remaining
    fine length $v = L - u$, any separate fine-piece allocations
    $x_{1k}, x_{2k} \ge 0$ meeting the three fine budgets
    $\mathbb{E}\sum_k c t_k x_{1k} \le (B_0 - t_A u)/v$,
    $\mathbb{E}\sum_k c (t_k - q) x_{1k} \le t_A(B_0 - u)/v$, and
    $\mathbb{E}\sum_k c t_k x_{2k} \le B_0/v$ realize exact marginal retention
    $1 - t_k$ on every fine piece while meeting budget $\le B_0$ in every
    realization.
  - *(ii)* Every translated-interval parity bound for $T_1$ lifts to
    $T_d$ ($d \in \{-1, 1, 5\}$) with factor $\le |d|$. Any translated local
    head bound $\#\{z \in I : \min_{[0, L]} B \ge -d_0\} \le 2^{(\beta - \sigma_0 + C_* d_0) h}$
    with strict reserve $\sigma_0 > 0$ implies pairwise-distinct occupation
    $O_d(V^\beta)$, full-floor $24 h$-survivors $O_d(2^{\beta h})$,
    $c$-tilted head count $O_d(2^{\beta h})$ (directly via the $d_0$-dip bound
    whenever $C_* L c < \sigma_0$), and via `L13707(a)` (Vandehey-free
    `s02`, `s04`, `s08`, `s14.1–14.3`) log-free all-$X$ natural density
    $E_d(X, B) \ll_d X B^{-(1 - \beta)}$ for all $X, B \ge 1$.
  - *(iii)* Instantiating (ii) with `L13632`'s archived dual-spectral bound
    ($L = 44/25$, $p_0 = 15773/25000$, $\nu < 9219/10000 = \beta$) yields
    unconditionally (relative to `L13632` + `L13707(a)`)
    $E_d(X, B) \ll_d X B^{-781/10000}$ ($B^{-0.0781}$) for all
    $d \in \{-1, 1, 5\}$ and all $X, B \ge 1$.
- **(b) Parametric 14-state guarded-clock transfer (conditional on local head input).**
  If the translated local head bound of (a)(ii) holds at $L = 1.756$,
  $b_* = 1 - \beta = 0.082506$, $C_* = 0.587$ with strict reserve at $d_0 = 0$,
  then the exact 14-state light-drop-monotone clock (`< 15.513 < 16`, with
  $s = 1 \implies 15.512504$ and $s = 0 \implies 13.22574708\dots < 13.225748$)
  gives $d_\tau \le 1 - 0.082506\tau$ for every $0 < \tau < 1$ and
  $N(H) \le C H^3 2^{0.958748 H}$ (asymptotic exponent `0.958747`).
- **(c) Parametric two-window negative-variation stopping transfer (conditional on schedule inputs).**
  For protected paths whose normalized total negative variation over the $4 h$
  test is at most $1/K$, cascading any pair of affine variable-order schedules
  $(C, M, m)$ and $(C_0, M_0, m_0)$ forces
  $N_1 + N_2 \ge (T - C + m b)/q + \max(0, (T - C_0(1 + b))/M_0)$. At
  Schedule I `(0.91011, 0.39710, 0.1129)` + Schedule II
  `(0.908208, 0.45031, 0.034)` this gives pullback $< 0.95799$ at $K = 42$
  and (cascading Schedule II twice) $< 0.955$ at $K = 224$, both in total
  duration $< 4$.
- **(d) Freely-placed return chord bound and zero-import single-peak obstruction.**
  - *(i)* For any valid order-12 spectral bound $S_{12}(\theta)$ from
    `L13630` + `L13533`, protected paths on $[0, 24/13]$ returning to $0$ at
    both ends with all positive excursions of length $\le m$ obey
    $\text{head} \le \frac{24}{13} S_{12}(\theta) + \frac{697}{2304} m$
    (giving pullback $< 0.955$ at $m = 1/175$ whenever
    $S_{12}(\theta) \le 0.491970$).
  - *(ii)* Wholly zero-import: $B(t) = \min(t, L - t)/4$ forces
    $\sum |\Delta_j| \ge (u - w)/4$ on any disjoint piece family of total
    length $u$ and max piece $w$.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) cleanly separates the analytic and structural mechanisms from
heavy external spectral tables: part (i) proves the Group-1/2 marginal
retention lemma allowing Group 1 to concentrate higher-retention spectral
orders alongside selected arches; part (ii) proves the exact $2$-adic parity
lift extending translated-interval counts from $3x + 1$ to $3x - 1$ and
$3x + 5$ and routes $c$-tilted heads directly through the $d_0$-dip bound into
`L13707(a)` (not through full-floor survivors); and part (iii) instantiates
this immediately with `L13632`'s archived `9219/10000` bound to obtain
unconditional log-free $E_d(X, B) \ll_d X B^{-0.0781}$ ($> 22{,}275\times$
Nashida's recorded $c' = 3.5061397667\dots \times 10^{-6}$).

Clauses (b) and (c) record the exact algebraic transfers for the 14-state
light-drop-monotone guarded clock and two-window negative-variation stopping
(explicitly conditioned on their local-head / affine-schedule hypotheses).
Clause (d) proves the sharp `697/2304` freely-placed return chord bound and
the zero-import single-peak obstruction `min(t, L - t)/4`.

## Prior-art context

Tao (2019, Theorem 1.3) proved logarithmic density $1$ for almost all Collatz
orbits (Remark 1.16 discusses natural density), and four unrefereed 2026
preprints are catalogued in `wiki/problems/collatz/collatz_conjecture/claims/`
(Allikvere, Mazur, al-Jammas–Kolpakov–Luo, and Nashida, the last stating
$E(X, N_0) \le K N_0^{-c'} X$ with $c' = 3.5061397667\dots \times 10^{-6}$
and ineffective $K$). Clause (a)(iii) uses zero external preprints and lifts
the archived corpus-backed log-free all-$X$ saving to `0.0781`, more than
`22,275` times Nashida's recorded $c'$.

## What it does not give

- **Unconditional `0.917494` occupation, `0.082506` density, `0.958748`
  guarded count, protected `E_(2, 3) <= 0.978975`, ordered first-exit
  `0.072 h`, or unconditional `K = 42, 224`:** Those tighter numerical
  instances require 16 deeper Base-2/Base-3 spectral rows (including rational
  orders $37/4, 10/3, 17/5$ not yet proved in `L13630`/`L13631`) plus
  unarchived GMP dual-simplex (`27,190` boxes), depth-14 (`1 GiB`) DP, and
  1,600-cell scalar-hull C certifiers. They are deliberately excluded from
  unconditional claims in this card until those spectral rows and certifiers
  are archived and verified in the repository.
- **Effective onset:** Inherits ineffective onset from the finite-place
  Subspace Theorem in `L13533`–`L13632`.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
  proved the archived `9219/10000` (`0.921835... < 0.9219`) occupation bound
  for `3x+1`,
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]]
  proved `N(H) <= C H^c 2^(0.96446 H)`, and
  [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
  proved, relative to the entropy-route sections `s02`, `s04`, `s08` and
  `s14.1`–`14.3`, the log-free four-density equivalence and elementary
  `0.056032` power law.
- **New here:** Joint Group-1/2 marginal retention lemma, `d in {-1, 1, 5}`
  translated-interval parity lift and direct tilted-head local-to-global
  transfer yielding unconditional `E_d(X, B) <<_d X B^(-0.0781)` from
  `L13632 + L13707(a)`, parametric 14-state guarded-clock and two-window
  negative-variation transfers, `697/2304` freely-placed return chord bound,
  and zero-import single-peak obstruction.

## Standing

Proved, tier 0: author-recorded. No independent review is filed under the
verification contract, and no Lean declaration covers the claim. Clauses
(a)(i)–(iii) and (d)(i)–(ii) are unconditional relative to their listed
dependencies; Clauses (b) and (c) are explicitly stated and proved as
conditional/parametric transfers from their named local-head / schedule
hypotheses.

**Area frame.**
[[theory/spine_potential/_index|The spine_potential chapter frames dual-spectral occupation, natural-density, and guarded-count bounds]].

**Dependency roles.**

- [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]],
  [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]],
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]],
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]],
  [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]],
  [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]],
  [[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]],
  and
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
  supply the Tier-0 dual-spectral projection, guarded-clock, and archived
  `9219/10000` occupation framework (consuming claims-checked
  [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005)]]
  for ineffective finite-place separation).
- [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
  supplies the log-free inverse-packing density transfer in Clause (a)(ii)–(iii),
  which relies ONLY on the Vandehey-free author-recorded sections
  `entropy_route/{s02_offset_law_information,s04_adaptive_entropy_tail,s08_fixed_length_prefixes}`
  and `s14_joint_information_density` Sections 14.1–14.3 (equations (74)–(76)
  and (83); Sections 14.4–14.8 and Theorem 9.1 / `L13549` / Vandehey are **not**
  used).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Archive and independently certify rational-order spectral transfer
      operators (`L13630`/`L13631` extension) and the 27,190-box / depth-14
      certificates to discharge the hypotheses of Clauses (b) and (c)
      unconditionally.
