---
name: theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion
desc: |
  Two-sided H1-only occupation shattered below 0.60 to
  O_orbit(X^(147/250)) = O_orbit(X^0.588) via 3-variable additive
  separation and the qualitative Subspace Theorem (within 0.0083 of the
  pd-maximality wall D_* = 0.579702...), elementary strip-collision
  occupation O_orbit(X^(1693/2500)), critical 10/7 crossing bounds
  (< 186/125 = 1.488 unrestricted with k_0 = (3 + 2 alpha)/5, < 0.794
  two-run, < 1 for 15-colored, < 0.336 monotone) via Evertse-Ferretti
  (2013) Thm 3.1, zero-import multi-plateau 2-adic Hankel Pade and
  changing-intercept pure-ramp exclusions (2^1920 > 3^1190), and
  qualitative-Subspace exclusion of all unbounded k-regular valuation
  tapes at slope 10/7.
tags: []
sources: []
id: L13727
statement: |
  Let alpha = log_2 3, sigma = alpha - 1, and v = 7 alpha / 10 - 1 =
  0.109473750504... . Clauses (a) and (b) concern divergent positive H1
  orbits of the standard shortcut Collatz map T (x -> (3 x + 1)/2 on odd,
  x/2 on even); Clauses (c) and (d) concern positive integer trajectories
  of the 3 x + b Syracuse map y_(j+1) = (3 y_j + b)/2^(e_j) (and equivalent
  shortcut map T_b) for b in {1, -1, 5}.
  (a) TWO-SIDED H1-ONLY OCCUPATION BELOW 0.60 AND ELEMENTARY STRIP
  OCCUPATION: on every fixed divergent positive H1 orbit of T,
  (i) using only the qualitative rational finite-place Subspace Theorem
  at S = {2, 3, infinity} (claims-checked Corvaja-Zannier 2005;
  independent of unresolved effective H_0 constants),
    #{s : x_s <= X} = O_orbit(X^(147/250))  (147/250 = 0.588);
  (ii) wholly zero-import (via primitive-line strip collision),
    #{s : x_s <= X} = O_orbit(X^(1693/2500))  (1693/2500 = 0.6772).
  (b) CRITICAL 10/7 CROSSING BOUNDS (EVERTSE-FERRETTI 2013 THM 3.1):
  using only claims-checked Evertse-Ferretti (2013, Ann. Math. 177,
  Thm 3.1), on any divergent positive H1 orbit of T:
  (i) at full saturation (S_B/B -> 10/7, P_B/B -> 1/28), unrestricted
  short-hop coalescing with exact clock rounding coefficient
  k_0 = (3 + 2 alpha)/5 yields C < 186/125 = 1.488; without velocity
  hypotheses, C >= 3/2 implies upper passing density > 1/28 + 10^(-8);
  slope 10/7 alone gives C < 4899/1000; general H1 gives C < 133/5;
  (ii) saturated two-run hops 2^[q_i] 1^[h_i] obey C < 0.794; saturated
  hops whose lengths partition into d nondecreasing subsequences obey
  C <= ln(4 d) ln(1 + 5 v / 2), giving C < 0.336 (d = 1) and C < 1
  (d <= 15), and excluding k_i = floor(exp(i / (2 ln(i + 2)))) with
  q_i = 3 k_i - floor(sqrt(k_i)), h_i = 4 k_i - 1 from Z_(> 0).
  (c) ZERO-IMPORT MULTI-PLATEAU HANKEL PADE AND CHANGING-INTERCEPT
  EXCLUSION: wholly zero-import, for b in {1, -1, 5}:
  (i) for 0 < theta < 1, H_i = floor(i^theta), 2^[3 i - H_i] 1^[4 i - 1],
  and n = floor(g sqrt(J)), any positive head following the next 2 n + 1
  hops obeys log_2(1 + y_J) >= [(14 - 7 alpha) g - (7 alpha / 6) g^3 + o(1)] J^(3/2)
  (coefficient 1.056139577443... at g = 1; 0.868887081131... at g = 17/16),
  and on canonical H_i = floor(sqrt(i)) the first 160 hops exclude
  every positive head <= 2^126075;
  (ii) on dyadic pair epochs I <= l < 2 I with H_(2 l) = H_0(I) and
  H_(2 l + 1) = H_1(I) (H_0, H_1 -> infinity independently, o(I)), no
  positive integer realizes the resulting 3 x + b tail (via 2^1920 > 3^1190).
  (d) EXCLUSION OF ALL UNBOUNDED k-REGULAR VALUATION TAPES AT SLOPE 10/7:
  using only the qualitative rational finite-place Subspace Theorem at
  S = {2, 3, infinity}, for every integer k >= 2 and b in {1, -1, 5},
  no nonrepeating positive 3 x + b orbit with S_j / j -> 10/7 has a
  k-regular raw valuation sequence (e_j).
  Full L527, unrestricted saturated crossing < 1, and exclusion of the
  canonical ramp H_i = floor(sqrt(i)) remain open.
  [map: shortcut T (Clauses (a)-(b)); Syracuse 3x+b / shortcut T_b, b in {1, -1, 5} (Clauses (c)-(d))]
status: proved
tier: 0
depends_on:
  - L1452
created: 2026-12-08T15:15:00Z
updated: 2026-12-08T21:50:00Z
---

# theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_proof|_proof]]: Complete proof of L13727: 3-variable additive separation and
qualitative Subspace Theorem giving H1 occupation O_orbit(X^0.588),
zero-import strip-collision occupation O_orbit(X^0.6772), short-hop
coalescing (< 1.488 with k_0 = (3 + 2 alpha)/5) and two-run/15-colored
(< 0.794, < 1) critical 10/7 crossings via Evertse-Ferretti Thm 3.1,
zero-import multi-plateau Hankel Pade and 4-species changing-intercept
pure-ramp exclusions, and qualitative-Subspace exclusion of all unbounded
k-regular valuation tapes at slope 10/7.

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence/_index|evidence/]]: Pure-Fraction and 110-dps mpmath.iv verification for L13727:
full LP dual inequality checks (< 0.588 and < 0.6772), 500-cell exact
Fraction coalescing bounds (< 186/125, < 3/2, < 4899/1000, < 133/5),
two-run (< 0.794) and d-colored (< 0.336, < 1) bounds, exact Fraction
multi-plateau Hankel and 4-species Pade valuations + live 160-hop
cylinder inversion (> 2^126075), and 8-regular control mean 10/7.

***

**Shatters two-sided `H1`-only orbit occupation below `0.60` to
`O_orbit(X^(147/250)) = O_orbit(X^0.588)` (within `0.0083` of the
`pd`-maximality wall `D_* = 0.579702...`) and elementary occupation to
`O_orbit(X^(1693/2500))`, sharpens critical `10/7` crossing bounds to
`< 186/125 = 1.488` unrestricted (`< 0.794` two-run, `< 1` for
`15`-colored monotone), proves zero-import multi-plateau `2`-adic
Hankel Padé and changing-intercept pure-ramp exclusions, and excludes
every unbounded `k`-regular valuation tape at slope `10/7`.**

## Statement

Set $\alpha := \log_2 3$, $\sigma := \alpha - 1$, and
$v := 7\alpha / 10 - 1 = 0.109473750504...$. Clauses (a)–(b) concern
divergent positive `H1` orbits of the standard shortcut Collatz map $T$
($b = 1$); Clauses (c)–(d) concern positive integer trajectories of the
$3 x + b$ Syracuse map $y_{j + 1} = (3 y_j + b) / 2^{e_j}$ (and equivalent
shortcut map $T_b$) for $b \in \{1, -1, 5\}$.

- **(a) Two-sided `H1` occupation below `0.60` and elementary strip
  occupation.** On every fixed divergent positive `H1` orbit of $T$:
  - *(i)* Using only the qualitative rational finite-place Subspace Theorem
    at $S = \{2, 3, \infty\}$,
    $\#\{s : x_s \le X\} = O_{\mathrm{orbit}}(X^{147/250}) = O_{\mathrm{orbit}}(X^{0.588})$.
  - *(ii)* Wholly zero-import,
    $\#\{s : x_s \le X\} = O_{\mathrm{orbit}}(X^{1693/2500}) = O_{\mathrm{orbit}}(X^{0.6772})$.
- **(b) Critical `10/7` crossing bounds.** On any divergent positive `H1`
  orbit of $T$, using claims-checked Evertse–Ferretti (2013, Theorem 3.1):
  - *(i)* At full saturation ($S_B / B \to 10/7, P_B / B \to 1/28$),
    unrestricted short-hop coalescing with exact clock-rounding coefficient
    $k_0 = (3 + 2\alpha) / 5$ yields $\mathcal{C} < 186/125 = 1.488$;
    without velocity hypotheses, $\mathcal{C} \ge 3/2$ implies upper passing
    density $> 1/28 + 10^{-8}$; exit slope $10/7$ alone gives
    $\mathcal{C} < 4899/1000$; general `H1` gives $\mathcal{C} < 133/5$.
  - *(ii)* Saturated two-run hops $2^{[q_i]} 1^{[h_i]}$ obey
    $\mathcal{C} < 0.794$; saturated $d$-colored nondecreasing hops obey
    $\mathcal{C} \le \ln(4 d)\ln(1 + 5 v / 2)$ ($< 0.336$ for $d = 1$,
    $< 1$ for $d \le 15$), excluding
    $k_i = \lfloor \exp(i / (2\ln(i + 2))) \rfloor$ with
    $q_i = 3 k_i - \lfloor \sqrt{k_i} \rfloor$ and $h_i = 4 k_i - 1$ from
    $\mathbb{Z}_{> 0}$.
- **(c) Zero-import multi-plateau Hankel Padé and changing-intercept
  exclusion.** Wholly zero-import, for $b \in \{1, -1, 5\}$:
  - *(i)* For $0 < \theta < 1$, $H_i = \lfloor i^\theta \rfloor$,
    $2^{[3 i - H_i]} 1^{[4 i - 1]}$, and $n = \lfloor g\sqrt{J} \rfloor$,
    any positive head following the next $2 n + 1$ hops satisfies
    $\log_2(1 + y_J) \ge [(14 - 7\alpha) g - (7\alpha / 6) g^3 + o(1)] J^{3/2}$
    ($1.056139577443...$ at $g = 1$, $0.868887081131...$ at $g = 17/16$),
    and on canonical $H_i = \lfloor \sqrt{i} \rfloor$ the first 160 hops
    exclude every positive head $\le 2^{126075}$.
  - *(ii)* On dyadic pair epochs $I \le l < 2 I$ with
    $H_{2 l} = H_0(I)$ and $H_{2 l + 1} = H_1(I)$ ($H_0, H_1 \to \infty$
    independently, $o(I)$), no positive integer realizes the resulting
    $3 x + b$ tail (via $2^{1920} > 3^{1190}$).
- **(d) Unbounded `k`-regular valuation exclusion at slope `10/7`.**
  Using only the qualitative rational finite-place Subspace Theorem at
  $S = \{2, 3, \infty\}$, for every $k \ge 2$ and $b \in \{1, -1, 5\}$, no
  nonrepeating positive $3 x + b$ orbit with $S_j / j \to 10/7$ has a
  $k$-regular raw valuation sequence $(e_j)$.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) couples incoming and outgoing carries via a 3-variable additive
separation lemma (`(X, X - Y, Y - Z')` at `infinity`), pushing two-sided
`H1` occupation below `0.60` to `0.588` (within `0.0083` of the formal
`pd`-maximality wall `D_* = 0.579702...`), while a zero-import
strip-collision dichotomy lowers elementary occupation to
`1693/2500 = 0.6772`.

Clause (b) coalesces short hops into following hops with exact clock
rounding coefficient `k_0 = (3 + 2 alpha) / 5` to break `1.5`
unrestrictedly (`< 186/125 = 1.488`) and breaks `1` cleanly on both
saturated two-run hops (`< 0.794`) and `15`-colored nondecreasing hops
(`< 1`).

Clause (c) extends `2`-adic Hankel Padé across arbitrarily many moving
square boundaries with an exact valuation formula, and excludes all
changing-intercept pure ramps on dyadic pair epochs (`2^1920 > 3^1190`).

Clause (d) extends finite-alphabet automatic exclusions at slope `10/7`
to all unbounded `k`-regular valuation sequences by bounding distinct
`k`-kernel basis tuples via Markov's inequality on bounded Cesàro means
and absorbing sublinear `o(t)` multiplier discrepancies into a
polynomial-growth sequence-coefficient basis `T_m subset T_(m+1)`.

## What it does not give

- **Full `L527` or unrestricted saturated crossing `< 1`.** Unchanged
  native ledgers hit the simplex volume floor $\ln R\ln(4 / M) > 1$.
- **Exclusion of the canonical square-root ramp $H_i = \lfloor \sqrt{i} \rfloor$.**
  At $n \asymp J$, multi-plateau Hankel Padé hits a cubic $7 n^3 / 6$
  ternary denominator.
- **Occupation or crossing bounds for $b \in \{-1, 5\}$.** Clauses (a) and
  (b) are proved for the standard shortcut Collatz map $T$ ($b = 1$).

## What was on file and what is new

[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]
established fixed-term run concentration on `H1` orbits via Evertse
(1984). This card shatters two-sided `H1` occupation to `0.588`
(elementary `0.6772`), pushes critical `10/7` crossings to `< 1.488`
unrestricted and `< 0.794` / `< 1` on structured classes, proves
multi-plateau Hankel Padé and changing-intercept exclusions, and
excludes all unbounded `k`-regular valuation tapes at slope `10/7`.

## Standing

Proved, tier 0: author-recorded, with zero Tier-0 dual-spectral
dependencies. No independent review is filed under the verification
contract, and no Lean declaration covers the claim.

**Area frame.**
[[theory/g1_tower/_index|The g1_tower chapter frames H1-orbit occupation, critical-slope crossings, and structured valuation exclusions]].

**Dependency roles.**

- [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]
  supplies the base `H1` anchor/toll and run-concentration setting.
- External peer-reviewed theorems (both *claims checked* in `library/`):
  - [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse-Ferretti (2013, Theorem 3.1)]]
    for the quantitative subspace bounds in Clause (b).
  - [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005, Subspace Theorem)]]
    for the qualitative rational finite-place Subspace Theorem at
    `S = {2, 3, infinity}` in Clauses (a)(i) and (d) (explicitly
    independent of `corollary_3_2.md`'s unresolved numerical `H_0`).
- Clauses (a)(ii) and (c) are wholly zero-import elementary.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Break past `D_* = 0.579702...` by exploiting backward arithmetic
      correlations inside incoming ternary histories
