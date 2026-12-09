---
name: theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions
desc: |
  Physical-shell obstructions to L13709(d)'s uncut 20-window moment
  (3x - 1 floor 4.937441899..., 3x + 5 cycle through 19 and hypothetical
  nontrivial 3x + 1 cycle floor 0.149576377... relative to Vandehey-free
  s02/s04/s08/s14.1-14.3,
  shifted 3x + 1 interval floor 4.847136556... via L13538(c), and k = 2
  interior wall >= 0.022280 > 0.0219245 via L13735(f)(2)) plus post-handoff
  singleton concentration witness v = 2^(h+1) - 1 asymp R^(1.892789...) for
  L13733(a)-(b).
tags: []
sources: []
id: L13741
statement: |
  For odd carry c in {1, -1, 5}, let T_c(n) = n/2 (n even) and (3n + c)/2
  (n odd) be the shortcut map, sigma = log_2 3, p = 1/sigma, eta = 1 - H_2(p)
  = 0.050044472811669..., K_* = (1 - sigma/2)^(-1) = 4.818841679306418...,
  and f(q) = q log_2(2 p) + (1 - q) log_2(2 (1 - p)). For L >= 1, B = 2^L,
  and an interval I of 2^L consecutive positive integers (default physical
  shell I_L = [B, 2 B)), write s_t^(c)(n) for the odd-step count among
  n, T_c(n), ..., T_c^(t-1)(n),
      F_t^(c)(n) = (2 p)^(s_t^(c)(n)) (2 (1 - p))^(t - s_t^(c)(n)),
      Delta_(k, L)^(c)(I) = (1 / L) log_2((1 / 2^L) sum_(n in I) F_(k L)^(c)(n)),
  and Delta_(k, L)^(c) = Delta_(k, L)^(c)(I_L), as in L13709(d) (where the
  20-window target is limsup_L Delta_(20, L) < 20 eta - 1 = 0.000889456233387...
  and the k = 2 target against L13632's nu_1 = 5761472256199 / 6250000000000
  is Delta_(2, L) < Delta(nu_1) = 0.021924506615178...).
  (a) PHYSICAL-SHELL OBSTRUCTIONS TO L13709(d)'S UNCUT MOMENT THRESHOLDS:
  (a1) Zero-import 3x - 1 obstruction: on T_(-1), the single physical start
  n = 2^L in I_L gives for every L >= 1
      Delta_(20, L)^(-1) >= log_2(1 - p) + 19 log_2(2 p) = 4.937441899093899...
  against target 0.000889456233387... (while the full-period average of the
  tilted moment equals 1 identically).
  (a2) Cycle-basin physical-shell obstruction (relative to author-recorded
  Vandehey-free entropy_route sections s02, s04, s08, and s14 Sections
  14.1-14.3, equations (74) and (79)-(83); Sections 14.4-14.8, Theorem 9.1,
  L13549, and Vandehey are NOT used): on T_5 (via the period-5 cycle
  19 -> 31 -> 49 -> 76 -> 38 -> 19 of odd density 3/5) AND on T_1 assuming
  the existence of any nontrivial positive 3x + 1 cycle (every odd vertex
  is >= 7, forcing odd density K/N >= 1 / log_2(22/7) = 0.6052987746... > 3/5),
  choosing a fixed fertile parent b = (2^e a - c)/3 > 2 c with c^(-1) b in
  the favorable depth-q ternary cylinder supplies >> (4/3)^d / sqrt(d)
  distinct starts x = (b - c Y)(4/3)^d in at most two dyadic shells
  L = d log_2(4/3) + O_b(1) that take 2 d = K_* L + O_b(1) half-odd shortcuts
  to b before entering the cycle, forcing
      limsup_(L -> inf) Delta_(20, L)^(c) >= K_* f(1/2) + (20 - K_*) f(3/5)
      = 0.149576377344424...
  (and >= K_* f(1/2) + (20 - K_*) f(1/log_2(22/7)) = 0.211804658845508...
  for any hypothetical nontrivial 3x + 1 cycle). Thus proving L13709(d1)'s
  uncut 20-window bound on T_1 relative to s02/s04/s08/s14.1-14.3 excludes
  every nontrivial positive 3x + 1 cycle as well as every divergent orbit.
  (a3) Zero-import shifted-interval and k = 2 interior obstructions: via
  L13538(c) at critical tilt z_* = p/(1 - p) and horizon 20 > K_*, for every
  eps > 0 and all sufficiently large L there exists a shifted interval I of
  2^L consecutive positive integers on T_1 itself with
      Delta_(20, L)^(1)(I) >= 20 log_2(2 p) - (K_* / 2) log_2(p / (1 - p)) - eps
      = 4.847136556165791... - eps.
  At k = 2, L13735(f)(2) establishes a continuous 2-phase marginal-window
  interior wall at z = z_* with formal loss >= 0.022280 > 0.021924506615178...
  = Delta(nu_1).
  (b) POST-HANDOFF LATE-LABEL CONCENTRATION WITNESS FOR L13733(a)-(b) (zero-import):
  At dyadic scale R = 2^k (k >= 1) and upper barrier H = R^3 in the L5444
  moving-scale schedule, set h = ceil(3 k / sigma) and v = 2^(h + 1) - 1. Then:
  (i) floor(log_2 v) = h and R^(3/sigma) < v < 4 R^(3/sigma) with
  3/sigma = 1.892789260714372..., strictly exceeding L13733(b2)'s original
  height cutoff c_w R^(alpha_*) (alpha_* = 1.4361165536...), modified cutoff
  c_w R^(3/2), and L13733(b3)'s occupation cutoff R^(37/25);
  (ii) the uncapped orbit from v executes h consecutive odd steps to
  T_1^h(v) = 2 * 3^h - 1 > 3^h >= R^3 = H, while the scheduled L5442 block
  (frozen at the first value >= H) exits by step h - 1, since
  T_1^(h-1)(v) = 4 * 3^(h-1) - 1 > 3^h >= H for h >= 2;
  (iii) no L5444 arithmetic cell (length b in {1, 2, 3, 4}, requiring 2^b >= 2
  occupied sites) extracts any mass from a singleton support {v}, so m incoming
  labels concentrated at v pay the exact positive quarter-power charge
      m (R^(3/4) - v^(1/4)) = m R^(3/4) (1 - O(R^(-(3/4)(1 - 1/sigma))))
  (full Theta(R^(7/4)) order when m asymp R) in one residual block despite
  every L5444/L13733(b1) cell contraction holding identically.
  [map: shortcut T_c for c in {1, -1, 5}]
status: proved
tier: 0
depends_on:
  - L5444
  - L13538
  - L13709
  - L13733
  - L13735
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_proof|_proof]]: Complete proof of L13741: physical-shell obstructions to L13709(d) on 3x - 1, 3x + 5, hypothetical nontrivial 3x + 1 cycles (via Vandehey-free s02/s04/s08/s14.1-14.3), shifted 3x + 1 intervals (L13538(c)), and k = 2 marginal-window walls (L13735(f)(2)), plus the zero-import post-handoff singleton concentration witness v = 2^(h+1) - 1 for L13733(a)-(b).

[[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb and exact integer verification for L13741 checking all numerical thresholds (0.000889456..., 4.937441899..., 0.149576377..., 0.211804658..., 4.847136556..., 0.021924506..., 1.892789260...), live replay of the 3x + 5 cycle 19 and 3x - 1 start 2^L, and exact integer verification of v = 2^(h+1) - 1 for k = 4..40.

***

**Establishes sharp physical-shell obstructions to `L13709(d)`'s uncut
20-window and 2-window tilted moment targets (proving that the uncut 20-window
bound would exclude every nontrivial $3x + 1$ cycle in addition to divergence,
fails on $3x - 1$, $3x + 5$, and shifted $3x + 1$ intervals, and meets a
$k = 2$ interior marginal-window floor above target) and constructs the
explicit post-handoff singleton concentration witness
$v = 2^{h+1} - 1 \asymp R^{1.892789...}$ for `L13733(a)`–`(b)`.**

## Statement

For odd carry $c \in \{1, -1, 5\}$, let $T_c(n) = n/2$ ($n$ even),
$(3 n + c)/2$ ($n$ odd), $\sigma := \log_2 3$, $p := 1/\sigma$,
$\eta := 1 - H_2(p) = 0.050044472811669...$,
$K_* := (1 - \sigma/2)^{-1} = 4.818841679306418...$, and
$f(q) := q\log_2(2 p) + (1 - q)\log_2(2(1 - p))$. For $L \ge 1$, $B = 2^L$,
and an interval $I$ of $2^L$ consecutive positive integers (with default
physical shell $I_L := [B, 2 B)$), define
$F_t^{(c)}(n) := (2 p)^{s_t^{(c)}(n)} (2(1 - p))^{t - s_t^{(c)}(n)}$,
$\Delta_{k, L}^{(c)}(I) := L^{-1} \log_2(2^{-L}\sum_{n \in I} F_{k L}^{(c)}(n))$,
and $\Delta_{k, L}^{(c)} := \Delta_{k, L}^{(c)}(I_L)$, matching
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(d)]]
(20-window threshold $20\eta - 1 = 0.000889456233387...$; $k = 2$ threshold
$\Delta(\nu_1) = 0.021924506615178...$ for `L13632`'s
$\nu_1 = 5761472256199 / 6250000000000$).

- **(a) Physical-shell obstructions to `L13709(d)`'s uncut moment thresholds.**
  1. *(Zero-import $3x - 1$ obstruction)* On $T_{-1}$, the single physical
     start $n = 2^L \in I_L$ gives
     $\Delta_{20, L}^{(-1)} \ge \log_2(1 - p) + 19\log_2(2 p) = 4.937441899093899...$
     for every $L \ge 1$ against target $0.000889456233387...$ (while the
     full-period average of the tilted moment equals $1$ identically).
  2. *(Cycle-basin physical-shell obstruction, relative to Vandehey-free
     `entropy_route` sections
     [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
     [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
     [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
     and
     [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
     Sections 14.1–14.3, equations (74) and (79)–(83) only; Sections 14.4–14.8,
     Theorem 9.1, `L13549`, and Vandehey are not used)* On $T_5$ (via the
     period-$5$ cycle $19 \to 31 \to 49 \to 76 \to 38 \to 19$ of odd density
     $3/5$) and on $T_1$ assuming any hypothetical nontrivial positive
     $3x + 1$ cycle (every odd vertex is $\ge 7$, giving odd density
     $K/N \ge 1/\log_2(22/7) = 0.6052987746... > 3/5$), choosing a fixed
     fertile parent $b = (2^e a - c)/3 > 2 c$ with $c^{-1} b$ in the
     favorable depth-$q$ ternary cylinder supplies
     $\gg (4/3)^d / \sqrt{d}$ distinct starts $x = (b - c Y)(4/3)^d$ in at
     most two dyadic shells $L = d\log_2(4/3) + O_b(1)$ taking
     $2 d = K_* L + O_b(1)$ half-odd shortcuts to $b$ before entering the
     cycle, forcing
     $\limsup_{L \to \infty} \Delta_{20, L}^{(c)} \ge K_* f(1/2) + (20 - K_*) f(3/5) = 0.149576377344424...$
     (and $\ge K_* f(1/2) + (20 - K_*) f(1/\log_2(22/7)) = 0.211804658845508...$
     for any nontrivial $3x + 1$ cycle). Consequently, proving `L13709(d1)`'s
     uncut 20-window bound on $T_1$ (relative to `s02`/`s04`/`s08`/`s14.1`–`14.3`)
     excludes every nontrivial $3x + 1$ cycle as well as divergence.
  3. *(Zero-import shifted-interval and $k = 2$ interior obstructions)* By
     [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538(c)]]
     at critical tilt $z_* = p/(1 - p)$ and horizon $20 > K_*$, for every
     $\varepsilon > 0$ and all sufficiently large $L$ there exists a shifted
     interval $I$ of $2^L$ consecutive positive integers on $T_1$ with
     $\Delta_{20, L}^{(1)}(I) \ge 20\log_2(2 p) - (K_*/2)\log_2(p/(1 - p)) - \varepsilon = 4.847136556165791... - \varepsilon$.
     At $k = 2$,
     [[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|L13735(f)(2)]]
     gives a continuous $2$-phase marginal-window interior floor at $z = z_*$
     with formal loss $\ge 0.022280 > 0.021924506615178... = \Delta(\nu_1)$.

- **(b) Post-handoff late-label concentration witness for `L13733(a)`–`(b)` *(zero-import)*.**
  At dyadic scale $R = 2^k$ ($k \ge 1$) and upper barrier $H = R^3$ in the
  [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]]
  moving-scale schedule, put $h := \lceil 3 k / \sigma \rceil$ and
  $v := 2^{h + 1} - 1$. Then:
  (i) $\lfloor \log_2 v \rfloor = h$ and
  $R^{3/\sigma} < v < 4 R^{3/\sigma}$ with
  $3/\sigma = 1.892789260714372...$, strictly exceeding
  [[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733(b2)]]'s
  original height cutoff $c_w R^{\alpha_*}$ ($\alpha_* = 1.4361165536...$),
  modified cutoff $c_w R^{3/2}$, and `L13733(b3)`'s occupation cutoff
  $R^{37/25}$;
  (ii) the uncapped orbit from $v$ executes $h$ consecutive odd steps to
  $T_1^h(v) = 2 \cdot 3^h - 1 > 3^h \ge R^3 = H$, while the scheduled `L5442`
  block (frozen at the first value $\ge H$) exits by step $h - 1$, since
  $T_1^{h-1}(v) = 4 \cdot 3^{h-1} - 1 > 3^h \ge H$ for $h \ge 2$; and
  (iii) no `L5444` arithmetic cell ($b \in \{1, 2, 3, 4\}$, requiring
  $2^b \ge 2$ distinct occupied sites) extracts any mass from a singleton
  support $\{v\}$, so $m$ incoming labels concentrated at $v$ pay exact
  positive quarter-power charge
  $m(R^{3/4} - v^{1/4}) = m R^{3/4}(1 - O(R^{-(3/4)(1 - 1/\sigma)}))$
  (full $\Theta(R^{7/4})$ order when $m \asymp R$) in a single residual block
  despite all `L5444`/`L13733(b1)` cell contractions holding identically.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) locates the exact strength and obstructions of `L13709(d)`'s uncut
tilted shell moments. Because the $3x + 5$ cycle through $19$ (odd density
$3/5$) or a hypothetical nontrivial $3x + 1$ cycle pulls a $\gg L^{-1/2}$
fraction of a dyadic shell through a half-odd descent into the cycle (via the
Vandehey-free selected-density estimate telescoped from `s14` (79)–(82)), the
uncut 20-window moment $\Delta_{20, L}$ explodes to
$\ge 0.149576...$ (at least $168\times$ above `L13709(d1)`'s threshold
$0.000889...$); the $3x + 5$ cycle $5 \to 10 \to 5$ of odd density $1/2$ does
not give this floor. Meanwhile, shifted $3x + 1$ intervals hit $4.847136...$,
ruling out bounds uniform over shifts. Averaged bounds survive: for
$B = 2^L$, averaging $2^{L \Delta_{20, L}}$ over $B^{19}$ consecutive aligned
translates covers a full parity period and gives exactly $1$. Finally,
`L13735(f)(2)`
already seals $k = 2$ against marginal-window spectral bounds at
$0.022280 > 0.0219245...$.

Clause (b) isolates what `L13733(b)`'s height and clock cutoffs do not bound:
a single high residual state $v = 2^{h+1} - 1 \asymp R^{1.892789...}$ above
every localization cutoff escapes $H = R^3$ in one own-length block while
bypassing all `L5444` arithmetic cells on singleton support, charging the full
$\Theta(R^{7/4})$ order whenever $m \asymp R$ late labels concentrate there.

## What it does not give

- **No disproof of `L13709(d)`'s target on $3x + 1$ or of `L529`.** Clause
  (a2) shows that proving $\limsup \Delta_{20, L}^{(1)} < 0.000889...$ is as
  strong as excluding all nontrivial $3x + 1$ cycles as well as divergence;
  Clause (b) exhibits a single-point residual charge mechanism without
  claiming that $m \asymp R$ labels actually reach $v = 2^{h+1} - 1$ on $T_1$.

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Clauses (a1), (a3), and (b)
are wholly zero-import given `L5444`, `L13538(c)`, `L13709(d)`, `L13733`, and
`L13735(f)(2)`; Clause (a2) is relative to the author-recorded Vandehey-free
`entropy_route` sections `s02`, `s04`, `s08`, and `s14` Sections 14.1–14.3
(equations (74) and (79)–(83) only; Sections 14.4–14.8, Theorem 9.1, `L13549`,
and Vandehey are not used).

**Dependency roles.**

- [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709]]:
  supplies the uncut tilted dyadic-shell functional $\Delta_{k, L}$ and its
  $k = 2, 20$ thresholds (Clause (d)).
- [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538]]:
  Clause (c) (zero-import) supplies the shifted-interval merged-endpoint lower
  bound in Clause (a3).
- [[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|L13735]]:
  Clause (f)(2) (zero-import) supplies the $k = 2$ critical-shell
  marginal-window interior wall $\ge 0.022280$ in Clause (a3).
- [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]]
  and
  [[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733]]:
  supply the adaptive-cell schedule and post-handoff height/clock localization
  audited in Clause (b).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/evidence/main.py
```

Both full and `--quick` runs complete in under one second.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Bound incoming late-label multiplicity onto high residual atoms in the
      moving-scale hub schedule toward `L529`.
