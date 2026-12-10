---
name: theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity
desc: |
  Single-profile one-circuit ceilings (F_(9/4)(1) <= 1,730,067,152 and
  F_(12/5)(1) <= 563,360,458 via Evertse-Ferretti Thm 8.1), two-circuit
  crossing ceiling F_(12/5)(2) <= 19,571,569,585,630 (< 1.96 * 10^13)
  surviving arbitrary ternary carry cancellation, cycle dominance threshold
  slashed from ln m >= 45 to ln m >= 23 (m >= 9,547,073,247), and sharp
  double-spike valley rigidity (alpha + beta > 1 for 2^b <= z^eta, critical-line
  sharpness, and alpha > 1 for unrestricted b).
tags: []
sources:
  - J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative
    Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, Definitions and
    Theorems 3.1, 3.3, and 8.1 (p. 540)
    (library/evertse_ferretti_2013_quantitative_subspace/_index, definitions,
    theorem_3_1, theorem_3_3).
  - P. Corvaja and U. Zannier, On the length of the continued fraction for
    values of quotients of power sums, J. Theor. Nombres Bordeaux 17 (2005),
    737-748, Subspace Theorem, p. 741
    (library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem).
id: L13750
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the positive
  integers, put theta := log_2 3, d := theta - 1 = log_2(3/2),
  lambda := ln theta, and h(x) := log_2(x + 1). A circuit starts at the first
  odd term x (a valley) of a maximal odd run of length a = v_2(x + 1), reaches
  peak y = 3^a u - 1 (u = (x + 1)/2^a odd), and ends after b = v_2(y) >= 1 even
  steps at the next valley z = y / 2^b. On any finite segment of consecutive
  valley starts with initial height h_* and any ratio B > theta, let t_j^(B) be
  the least valley index with h(x_i) >= B^j h_* (when reached), and let
  F_B(r) := #{j >= 0 : t_(j+1)^(B) is defined and t_(j+1)^(B) - t_j^(B) <= r}.
  (a) ONE- AND TWO-CIRCUIT FAST-CROSSING CEILINGS: Uniformly over every finite
  segment of consecutive integer valley starts:
  (a1) By lifting the exponent v_3(2^b - 1) (0 for odd b, 1 + v_3(b/2) for even
  b), each ratio B > theta reduces to a single fixed rank-2 exponent system.
  Via Evertse-Ferretti (2013) Theorem 3.3:
    F_(9/4)(1) <= 2,962,160,865,076,388 < 3 * 10^15,
    F_(12/5)(1) <= 510,883,186,522,805 < 5.2 * 10^14.
  Via the semistable rank-2 Evertse-Ferretti (2013) Theorem 8.1 (p. 540):
    F_(9/4)(1) <= 1,730,067,152,
    F_(12/5)(1) <= 563,360,458.
  (a2) Eliminating an optional skipped intermediate odd run of length e between
  selected runs i < j (odd depths a, c', total shortcut steps G from exit i to
  start j) gives A = 3^(a + e) u_i, A + V = 2^G (x_j + 1) = 2^N u_j (N = G + c')
  with odd V = 2^(g_0) - 1 (adjacent) or
  V = 3^e (2^(g_0) - 1) + 2^(g_0 + e) (2^(g_1) - 1) (one skipped run,
  V / 2^G <= (3/2)^e). Factoring gcd(A, V) = 3^mu g' and setting
  (X, Y) = (A/gcd, V/gcd), H = max(X, Y), exact 3^(2 mu) cancellation in the
  S = {infinity, 2, 3} product yields
    P H^2 = 2^(-N) X Y |X|_3 |Y|_3
          = (2^(-N) u_i V) / (3^(v_3(u_i) + v_3(V)) (g')^2) <= 2^(-sigma),
  with sigma := a + c' - h_i - d e, surviving arbitrary tied ternary carry
  cancellation. Choosing the optimal 2-of-3 anchored runs at B = 12/5
  (U >= 2^20, 465 fixed profiles with eps = 127/2000 sharing a single initial
  scale count n_c = 32,025,590,349) gives, via Evertse-Ferretti (2013)
  Theorem 8.1 (D = 688,861,061, n_0 = 16, n_I = 61):
    F_(12/5)(2) <= 19,571,569,585,630 < 1.96 * 10^13,
  so 3 J <= M + 19,572,132,946,088 for J completed (12/5)-levels on M circuits
  (and F_(12/5)(2) <= 134,784,102,667,454,170,126 via Theorem 3.3 alone).
  (b) CYCLE SUB-EXPONENTIAL DOMINANCE THRESHOLD ln m >= 23: Combining r-circuit
  single-profile anchoring (B > theta^r, B >= gamma theta^(r - 1), r in {1..4})
  with L3 and L328, every nontrivial positive integer T-cycle with K >= 2 odd
  steps, S shortcut steps, and m circuits in one least period satisfies
  ln K < m ln(log_2 3) (and S < 2 K) whenever:
  (b1) via Evertse-Ferretti (2013) Theorem 8.1: m >= 9,547,073,247 (attained at
  r = 4, gamma = 2.342, B = 9.324902, F_B(4) <= 299,809,026; ln m = 22.9795...
  < 23; and already m >= 9,553,172,188 at r = 1, B = 2.348, F_B(1) <=
  756,104,008; ln m = 22.9801... < 23), in particular for all ln m >= 23;
  (b2) via Evertse-Ferretti (2013) Theorem 3.3 alone:
  m >= 8,451,179,317,364,063 (at r = 1, B = 2.370, F_B(1) <=
  570,315,895,189,174; ln m < 36.68);
  (b3) via the mixed B = 12/5 two-circuit count F_(12/5)(1) + F_(12/5)(2):
  m >= 33,849,003,145,144 (ln m < 32).
  (c) SHARP DOUBLE-SPIKE VALLEY RIGIDITY: For nonnegative reals alpha, beta and
  positive odd integer destination valleys z with incoming even gap b >= 1,
  consider the simultaneous-spike conditions
    2^(v_2(z + 1)) >= z^alpha,      3^(v_3(2^b z + 1)) >= z^beta.
  (c1) Fixed gap b: any two distinct qualifying odd integers z < w at the same
  b satisfy 2^(min(v_2(z+1), v_2(w+1))) * 3^(min(v_3(2^b z + 1), v_3(2^b w + 1)))
  divides w - z, hence w - z >= z^(alpha + beta); whenever alpha + beta > 1,
  only finitely many z qualify (via Evertse-Ferretti Theorem 3.1; at
  alpha = beta = 3/5, at most 338,048,105,508,788,526 satisfy
  z >= max(2^(b/12), 2^10)).
  (c2) Polynomially bounded gaps 2^b <= z^eta (fixed eta > 0): there are only
  finitely many qualifying pairs (z, b) whenever alpha + beta > 1 (by the 3D
  Subspace Theorem on the unimodular lift (2^b z, 2^b, 1)).
  (c3) Critical-line sharpness (alpha + beta <= 1): for every fixed eta > 0 and
  all alpha, beta >= 0 with alpha + beta <= 1, there are infinitely many genuine
  one-circuit positive integer destination valleys z (each with an actual
  positive integer predecessor circuit 2 x -> x -> 2^b z -> z) satisfying both
  spike inequalities and 2^b <= z^eta (verified on finite witnesses
  (alpha, beta, z, b) = (1/2, 1/2, 362495, 2), (2/5, 3/5, 1542655, 3), and
  (4/5, 1/5, 1572863, 4) with 2^(4 b) <= z).
  (c4) Unrestricted gaps b >= 1: the set of distinct qualifying positive odd
  integers z is finite if and only if alpha > 1 (for alpha <= 1 and any finite
  beta >= 0, since 2 is a primitive root mod 3^r, z = 2^(2k + 1) - 1 yields
  infinitely many genuine integer destinations). [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L3
  - L328
created: 2026-12-10T01:21:00Z
updated: 2026-12-10T01:21:00Z
---

# theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_proof|_proof]]: Proof of L13750: LTE single-profile collapse and semistable EF Theorem 8.1 one-circuit counts, exact 3^(2 mu) cancellation and 465-profile two-circuit crossing bound F_(12/5)(2) <= 19,571,569,585,630, r-circuit anchoring lowering the cycle dominance threshold to ln m >= 23 (m >= 9,547,073,247), and sharp double-spike valley rigidity across fixed, polynomially bounded, and unrestricted incoming gaps.

[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 160-digit flint.arb verification suite for L13750 certifying all EF 3.1/3.3/8.1 crossing bounds (including F_(12/5)(2) <= 19,571,569,585,630), all r = 1..4 cycle thresholds down to m >= 9,547,073,247 (ln m < 23), exact 3^(2 mu) cancellation across 18 hostile controls, and all double-spike valley rigidity counts, recurrences, and witnesses.

***

**Exact lifting-the-exponent collapses `L13627`'s 242 one-circuit profiles to one, exact $3^{2\mu}$ cancellation survives arbitrary ternary carry ties to yield $F_{12/5}(2) \le 19{,}571{,}569{,}585{,}630$ ($< 1.96 \times 10^{13}$) via Evertse–Ferretti Theorem 8.1, $r$-circuit anchoring slashes the cycle sub-exponential dominance threshold from $\ln m \ge 45$ down to $\ln m \ge 23$ ($m \ge 9{,}547{,}073{,}247$), and double-spike valley rigidity pins exact finiteness regions $\alpha + \beta > 1$ for $2^b \le z^\eta$ (sharp on the critical line $\alpha + \beta = 1$) and $\alpha > 1$ for unrestricted incoming gaps.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on the
positive integers, and put $\theta := \log_2 3$, $d := \theta - 1 = \log_2(3/2)$,
$\lambda := \ln \theta$, and $h(x) := \log_2(x + 1)$. A circuit begins at a
valley $x$, runs $a = v_2(x + 1)$ odd steps to peak $y = 3^a u - 1$
($u = (x + 1)/2^a$ odd), and descends $b = v_2(y) \ge 1$ even steps to the
next valley $z = y/2^b$. On any finite segment of consecutive integer valley
starts with initial height $h_*$ and any $B > \theta$, let $t_j^{(B)}$ be the
least valley index with $h(x_i) \ge B^j h_*$ (when reached), and set
$F_B(r) := \#\{j \ge 0 : t_{j + 1}^{(B)} \text{ is defined and } t_{j + 1}^{(B)} - t_j^{(B)} \le r\}$.

- **(a) One- and two-circuit fast-crossing ceilings.** Uniformly over every
  finite segment of consecutive integer valley starts:
  - **(a1) Single-profile one-circuit counts:** By the exact lifting identity
    $v_3(2^b - 1) = 0$ ($b$ odd), $1 + v_3(b/2)$ ($b$ even), each $B > \theta$
    reduces to a single rank-2 system. Via
    [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_3|Evertse–Ferretti (2013) Theorem 3.3]],
    $F_{9/4}(1) \le 2{,}962{,}160{,}865{,}076{,}388 < 3 \cdot 10^{15}$ and
    $F_{12/5}(1) \le 510{,}883{,}186{,}522{,}805 < 5.2 \cdot 10^{14}$. Via the
    semistable rank-2
    [[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse–Ferretti (2013) Theorem 8.1 (p. 540)]],
    $F_{9/4}(1) \le 1{,}730{,}067{,}152$ and
    $F_{12/5}(1) \le 563{,}360{,}458$.
  - **(a2) Two-circuit crossing count surviving arbitrary ternary cancellation:**
    For selected runs $i < j$ separated by at most one skipped run of odd depth
    $e$ ($A = 3^{a + e} u_i$, $A + V = 2^G (x_j + 1) = 2^N u_j$, $N = G + c'$,
    odd $V = 2^{g_0} - 1$ or $3^e(2^{g_0} - 1) + 2^{g_0 + e}(2^{g_1} - 1)$ with
    $V / 2^G \le (3/2)^e$, $\gcd(A, V) = 3^\mu g'$, $(X, Y) = (A/\gcd, V/\gcd)$),
    exact $3^{2\mu}$ cancellation in the $S = \{\infty, 2, 3\}$ product gives
    $P H^2 = 2^{-N} X Y |X|_3 |Y|_3 = \frac{2^{-N} u_i V}{3^{v_3(u_i) + v_3(V)} (g')^2} \le 2^{-\sigma}$
    ($\sigma := a + c' - h_i - d e$), valid under arbitrary tied ternary carry
    cancellation. Optimal 2-of-3 run selection at $B = 12/5$ ($U \ge 2^{20}$,
    $465$ profiles with $\epsilon = 127/2000$ sharing a single initial count
    $n_c = 32{,}025{,}590{,}349$) yields, via Evertse–Ferretti Theorem 8.1
    ($D = 688{,}861{,}061, n_0 = 16, n_I = 61$),
    $F_{12/5}(2) \le 19{,}571{,}569{,}585{,}630 < 1.96 \cdot 10^{13}$, hence
    $3 J \le M + 19{,}572{,}132{,}946{,}088$ for $J$ completed $(12/5)$-levels
    on $M$ circuits (and $F_{12/5}(2) \le 134{,}784{,}102{,}667{,}454{,}170{,}126$
    via Theorem 3.3 alone).
- **(b) Cycle sub-exponential dominance threshold $\ln m \ge 23$.** Combining
  $r$-circuit single-profile anchoring ($B > \theta^r$, $B \ge \gamma \theta^{r - 1}$,
  $r \in \{1, 2, 3, 4\}$) with
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] and
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], every
  nontrivial positive integer $T$-cycle with $K \ge 2$ odd steps, $S$ shortcut
  steps, and $m$ circuits in one least period satisfies $\ln K < m \ln(\log_2 3)$
  (and $S < 2 K$) whenever:
  - **(b1) via Evertse–Ferretti Theorem 8.1:** $m \ge 9{,}547{,}073{,}247$
    ($r = 4, \gamma = 2.342, B = 9.324902, F_B(4) \le 299{,}809{,}026$,
    $\ln m = 22.9795... < 23$; already $m \ge 9{,}553{,}172{,}188$ at
    $r = 1, B = 2.348, F_B(1) \le 756{,}104{,}008$, $\ln m = 22.9801... < 23$),
    in particular whenever $\ln m \ge 23$;
  - **(b2) via Evertse–Ferretti Theorem 3.3 alone:**
    $m \ge 8{,}451{,}179{,}317{,}364{,}063$ ($r = 1, B = 2.370$,
    $F_B(1) \le 570{,}315{,}895{,}189{,}174$, $\ln m = 36.6730... < 36.68$);
  - **(b3) via the mixed $B = 12/5$ two-circuit count:**
    $m \ge 33{,}849{,}003{,}145{,}144$ ($\ln m = 31.1529... < 32$).
- **(c) Sharp double-spike valley rigidity.** For nonnegative reals
  $\alpha, \beta$ and positive odd integer destination valleys $z$ with incoming
  even gap $b \ge 1$, consider $2^{v_2(z + 1)} \ge z^\alpha$ and
  $3^{v_3(2^b z + 1)} \ge z^\beta$:
  - **(c1) Fixed gap $b$:** Any two distinct qualifying odd integers $z < w$ at
    the same $b$ satisfy
    $2^{\min(v_2(z + 1), v_2(w + 1))} 3^{\min(v_3(2^b z + 1), v_3(2^b w + 1))} \mid (w - z)$,
    hence $w - z \ge z^{\alpha + \beta}$. Whenever $\alpha + \beta > 1$, only
    finitely many $z$ qualify via
    [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse–Ferretti Theorem 3.1]]
    (at $\alpha = \beta = 3/5$, at most $338{,}048{,}105{,}508{,}788{,}526$
    satisfy $z \ge \max(2^{b/12}, 2^{10})$).
  - **(c2) Polynomially bounded gaps $2^b \le z^\eta$ ($\eta > 0$):** There are
    only finitely many qualifying pairs $(z, b)$ whenever $\alpha + \beta > 1$
    (via the 3D
    [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Subspace Theorem]]
    on $(2^b z, 2^b, 1)$).
  - **(c3) Critical-line sharpness ($\alpha + \beta \le 1$):** For every fixed
    $\eta > 0$ and all $\alpha, \beta \ge 0$ with $\alpha + \beta \le 1$, there
    exist infinitely many genuine one-circuit positive integer destination
    valleys $z$ (with actual integer predecessor circuits
    $2 x \to x \to 2^b z \to z$) satisfying both spike inequalities and
    $2^b \le z^\eta$ (concrete witnesses $(1/2, 1/2, 362495, 2)$,
    $(2/5, 3/5, 1542655, 3)$, $(4/5, 1/5, 1572863, 4)$ with $2^{4b} \le z$).
  - **(c4) Unrestricted gaps $b \ge 1$:** The set of distinct qualifying $z$ is
    finite if and only if $\alpha > 1$ (for $\alpha \le 1$ and any finite
    $\beta \ge 0$, $2$ being a primitive root modulo $3^r$ yields infinitely
    many destinations $z = 2^{2k + 1} - 1$).

The complete proof is on [the proof page](_proof.md).

## What it says

1. **Twenty-two logarithmic orders cut from the `L13627` cycle threshold.**
   In
   [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627 (c2)]],
   sub-exponential dominance $\ln K < m \ln(\log_2 3)$ took effect at
   $\ln m \ge 45$ ($m > 3.49 \times 10^{19}$). Eliminating the 242-profile grid
   via exact LTE, switching to the semistable rank-2 Evertse–Ferretti Theorem
   8.1, and anchoring $r = 4$ circuits drops the threshold by more than
   $3.6 \times 10^9\times$ in $m$ down to $m \ge 9{,}547{,}073{,}247$
   ($\ln m \ge 23$).
2. **Exact $3^{2\mu}$ cancellation overcomes tied ternary carry cancellation.**
   When an intermediate run is skipped in a two-circuit crossing, the two terms
   of $V = 3^e(2^{g_0} - 1) + 2^{g_0 + e}(2^{g_1} - 1)$ can tie in $3$-adic
   valuation and cancel to arbitrary extra order (realized on `241 -> 181 -> 17`
   and on `L13737`'s witness arc `1777 -> 1333 -> 125`). Because the common
   $3^\mu$ factor cancels identically in $X Y |X|_3 |Y|_3$, the rank-2
   Subspace product survives every carry tie and caps
   $F_{12/5}(2) \le 19{,}571{,}569{,}585{,}630$.
3. **Exact phase boundary for simultaneous 2-adic/3-adic valley spikes.**
   Clause `(c)` resolves the exact finiteness frontier for simultaneous valley
   spikes: $\alpha + \beta > 1$ for fixed or polynomially bounded incoming gaps
   $2^b \le z^\eta$ (with the critical line $\alpha + \beta = 1$ genuinely
   populated by true one-circuit integer destinations), and $\alpha > 1$ once
   $b$ is unrestricted.

## What it does not give

- **No proof of `L526` or `L527`, and no asymptotic improvement over `L13627(c1)`.**
  Clause `(b)` cuts the finite-range dominance threshold to $m \ge 9.55 \times 10^9$,
  leaving a gap above small-$m$ exclusions ($m \le 91$ or $m \le 98$) and
  leaving `L13627(c1)`'s asymptotic $m / \ln m$ order unchanged;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remain open.
- **No height of the last exceptional point.** Evertse–Ferretti Theorems 3.1,
  3.3, and 8.1 bound the *count* of exceptional scales/intervals without
  locating them, and Clauses `(c2)`–`(c3)` use the qualitative Subspace Theorem.
- **No implication from `H1` to double spikes.** Clause `(c)` bounds how often
  double spikes can occur on an integer orbit; deriving double spikes from
  `L527`'s `H1` hypothesis remains open.

## What was on file and what is new

- **On file:** `L13627` proved $F_{9/4}(1) < 2.18 \times 10^{18}$ via 242
  profiles and Evertse–Ferretti Theorem 3.1, giving $\ln K < m \ln(\log_2 3)$
  for $\ln m \ge 45$.
- **New here:** exact LTE collapse to a single profile per ratio; Evertse–Ferretti
  Theorem 3.3 and Theorem 8.1 one-circuit ceilings down to
  $F_{9/4}(1) \le 1{,}730{,}067{,}152$ and $F_{12/5}(1) \le 563{,}360{,}458$;
  exact $3^{2\mu}$ cancellation and 465-profile two-circuit ceiling
  $F_{12/5}(2) \le 19{,}571{,}569{,}585{,}630$; $r$-circuit anchoring lowering
  the cycle threshold to $m \ge 9{,}547{,}073{,}247$ ($\ln m \ge 23$); and the
  complete fixed-, polynomial-, critical-line-, and unrestricted-gap double-spike
  valley rigidity classification.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] supplies
  the positive-cycle inequality $0 < S - K\theta < K / (3 x_* \ln 2)$ in Clause
  `(b)`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies $S - K\theta > (360 K^{133/10})^{-1}$ (yielding $h_* < 22 \log_2 K$
  for $K \ge 2$) in Clause `(b)`. Clauses `(a)` and `(c)` do not use `L328`.
- [[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse and Ferretti (2013)]]
  (held at read status *claims checked; proof not verified*; conventions on
  [[../library/evertse_ferretti_2013_quantitative_subspace/definitions|definitions]],
  [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1]],
  [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_3|Theorem 3.3]],
  and journal Theorem 8.1, p. 540, equations `(8.1)–(8.11)`, which does not yet
  have a separate library subcard and is stated verbatim in [the proof page](_proof.md)
  with every hypothesis checked) supplies all quantitative subspace and
  interval counts in Clauses `(a)`, `(b)`, and `(c1)`.
- [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005), Subspace Theorem (p. 741)]]
  (held at read status *claims checked*) supplies the qualitative rational
  Subspace Theorem in Clauses `(c2)` and `(c3)`.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/evidence/main.py
```

Both default (full) and `--quick` modes finish in under two seconds using exact
Python integers, `Fraction`, and certified 160-digit `flint.arb` ball
arithmetic.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1, and add a dedicated `theorem_8_1.md` result page under
  `library/evertse_ferretti_2013_quantitative_subspace/`.
- [ ] Close the remaining circuit-count gap between small-$m$ exclusions and
  $m \ge 9{,}547{,}073{,}247$, or establish double-spike triggers along
  divergent orbits toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
