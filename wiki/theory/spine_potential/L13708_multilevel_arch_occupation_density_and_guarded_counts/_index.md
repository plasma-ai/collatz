---
name: theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts
desc: |
  Joint two-group fine-piece spectral allocation and depth-14 Base-2
  order-12 row shattering distinct-segment occupation below 0.9175 to
  O_d(V^0.917494), lifting log-free all-X natural density past 0.0825
  to E_d(X, B) <<_d X B^(-0.082506) (> 23,531x Nashida's recorded c'),
  establishing unified fixed-floor d_tau <= 1 - 0.082506 tau and
  unrestricted guarded count N(H) <= C H^3 2^(0.958748 H), shattering
  protected E_(2, 3) <= 0.978975, lowering ordered first-exit < 0.955
  to 0.072 h, and establishing two-window negative-variation thresholds
  (K = 42, 224) and freely-placed return bounds (b_0 + 697/2304 m).
tags: []
sources: []
id: L13708
statement: |
  Let T_d(x) = x/2 (even), (3x + d)/2 (odd) be the shortcut map for
  d in {-1, 1, 5}, with alpha = log_2 3 and standard dual-spectral
  framework of L13528, L13531, L13533, L13609, and L13630-L13632
  (ineffective onset via the finite-place Subspace Theorem).
  (a) LOCAL HEAD, OCCUPATION, AND LOG-FREE ALL-X NATURAL DENSITY:
  (i) With L = 1.756, on every translated interval of 2^h integers
  (h sufficiently large) and every d_0 >= 0, starts obeying
  min_[0, L] B >= -d_0 number at most 2^((0.917494 + 0.587 d_0) h),
  with strict exponential reserve at d_0 = 0.
  (ii) For d in {-1, 1, 5}, pairwise-distinct T_d-segments visit
  O_d(V^0.917494) integers <= V (superseding L13632's 0.9218), and
  full-floor 24 h-odd-source survivors in [2^h, 2^(h+1)) number
  O_d(2^(0.917494 h)).
  (iii) Combining (ii) with L13707's inverse-packing equivalence (which
  uses the author-recorded entropy_route/s02, s04, s08, s14 pages
  without invoking L13548's L13549 routing theorem), for all X, B >= 1,
    E_d(X, B) <<_d X B^(-0.082506).
  (b) UNIFIED FIXED-FLOOR AND UNRESTRICTED GUARDED COUNT: for every
  0 < tau < 1, d_tau <= 1 - 0.082506 tau; at half floor, the guarded
  count obeys N(H) <= C H^3 2^(0.958748 H) (asymptotic exponent
  0.958747, superseding L13537's 0.96446).
  (c) PROTECTED E_(2, 3) AND ORDERED FIRST-EXIT:
  (i) Half-floor-protected post-corner witnesses obey E_(2, 3) <= 0.978975.
  (ii) Protected h-bit running minima first reaching 2^(0.072 h) w
  within floor(24 h / 13) shortcuts have head <= 0.9099276075 and
  pullback <= 763971043/800000000 = 0.95496380375 < 0.955.
  (d) TWO-WINDOW NEGATIVE VARIATION, BALANCED ARCHES, AND OBSTRUCTION:
  (i) Cascading variable-order Schedules I and II lowers the 4 h
  negative-variation threshold to K = 42 (< 0.95799) and K = 224
  (< 0.955).
  (ii) Protected paths on [0, 24/13] returning to 0 at both ends with
  all positive excursions of length <= m obey head <= b_0 + (697/2304) m
  (b_0 < 0.908249415, giving pullback < 0.955 at m = 1/175 with freely
  placed return times); balanced 12-batch zero-gain arches achieve head
  < 0.917216, 0.915812, 0.914408 at u = 1/4, 1/2, 3/4.
  (iii) Wholly zero-import: on the single-peak profile
  B(t) = min(t, L - t)/4, every disjoint family of pieces of total
  length u and max piece w incurs sum |Delta_j| >= (u - w)/4 despite
  zero endpoint drop and zero excursion excess.
  Unrestricted occupation < 0.9170 and unrestricted half-floor guarded
  count < 0.9585 remain open.
  [map: shortcut T_d]
status: proved
tier: 0
depends_on: [L13528, L13531, L13533, L13537, L13609, L13630, L13631, L13632, L13707]
created: 2026-12-08T15:05:00Z
updated: 2026-12-08T15:11:51Z
---

# theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_proof|_proof]]: Complete proof of L13708: joint Group-1/2 fine-piece spectral
allocation and depth-14 Base-2 order-12 row yielding 0.917494
occupation and B^(-0.082506) log-free all-X natural density, 14-state
light-drop-monotone guarded clock (< 15.513 < 16), 8-case scalar
pretest schedule for protected E_(2, 3) <= 0.978975 and ordered
first-exit 0.072 h, two-window variable-order stopping (K = 42, 224),
balanced-batch 697/2304 chord bound, and zero-import single-peak
obstruction.

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/_index|evidence/]]: Exact rational and 110-dps mpmath interval verification for L13708:
depth-14 Base-2 saving to 0.917494, Nashida ratio (> 23,531x),
14-state unrestricted guarded clock (< 15.513 < 16), protected
E_(2, 3) clocks (< 3) and ordered first-exit pullback (< 0.955),
two-window stopping (K = 42, 224), and 697/2304 chord bound.

***

**Decouples fine-piece spectral allocation across two arch groups and
incorporates a depth-14 Base-2 order-12 spectral row to shatter
distinct-segment occupation below `0.9175` to `O_d(V^0.917494)`, lift
log-free all-`X` natural density past `0.0825` to
`E_d(X, B) <<_d X B^(-0.082506)` (`> 23,531x` Nashida's recorded `c'`),
sharpen unrestricted guarded counts to `N(H) <= C H^3 2^(0.958748 H)`
(`d_tau <= 1 - 0.082506 tau`), lower protected `E_(2, 3)` below `0.979`
to `<= 0.978975`, and establish ordered first-exit (`0.072 h`),
two-window (`K = 42, 224`), and freely-placed return (`b_0 + 697/2304 m`)
bounds.**

## Statement

For the shortcut map `T_d` (`d in {-1, 1, 5}`) under the dual-spectral
framework of `L13528`–`L13632`:

- **(a) Local head, occupation, and log-free all-`X` natural density.**
  At horizon `L = 1.756`, translated `2^h`-intervals have at most
  `2^((0.917494 + 0.587 d_0) h)` starts obeying `min_[0, L] B >= -d_0`
  (strict reserve at `d_0 = 0`). Pairwise-distinct `T_d`-segments visit
  `O_d(V^0.917494)` integers `<= V`, full-floor `24 h`-survivors in
  `[2^h, 2^(h+1))` number `O_d(2^(0.917494 h))`, and via `L13707`'s
  inverse-packing equivalence, `E_d(X, B) <<_d X B^(-0.082506)` for all
  `X, B >= 1`.
- **(b) Unified fixed-floor and unrestricted guarded count.** For every
  `0 < tau < 1`, `d_tau <= 1 - 0.082506 tau`; at half floor,
  `N(H) <= C H^3 2^(0.958748 H)` (asymptotic exponent `0.958747`).
- **(c) Protected `E_(2, 3)` and ordered first-exit.** Half-floor-protected
  post-corner witnesses obey `E_(2, 3) <= 0.978975`, and protected
  `h`-bit running minima first reaching `2^(0.072 h) w` within
  `floor(24 h / 13)` shortcuts have head `<= 0.9099276075` and pullback
  `<= 763971043/800000000 = 0.95496380375 < 0.955`.
- **(d) Two-window negative variation, balanced arches, and obstruction.**
  Two-window variable-order stopping achieves `< 0.95799` at `K = 42`
  and `< 0.955` at `K = 224`. Balanced 12-batch zero-gain arches reach
  head `< 0.917216, 0.915812, 0.914408` at `u = 1/4, 1/2, 3/4`.
  Protected paths on `[0, 24/13]` returning to `0` at both ends with
  all positive excursions of length `<= m` obey
  `head <= b_0 + (697/2304) m` (`< 0.955` at `m = 1/175`). Wholly
  zero-import, `B(t) = min(t, L - t)/4` forces
  `sum |Delta_j| >= (u - w)/4` on any disjoint piece family of total
  length `u` and max piece `w`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) upgrades the dual-spectral occupation and natural-density
chain in two ways: decoupling fine-piece fractions `x_(1 k), x_(2 k)`
between Group 1 (carrying all selected arches) and Group 2 lets Group 1
concentrate higher-retention spectral orders, while a depth-14 Base-2
order-12 spectral row (`3692184807 / 10^9`) trims the flat cost past
`0.9175` to `0.917494`, driving the log-free all-`X` natural-density
saving past `0.0825` to `0.082506`.

Clauses (b) and (c) propagate the `0.082506` head saving uniformly
across all fixed floors `0 < tau < 1` via a 14-state light-drop-monotone
clock (`< 15.513 < 16`), pushing unrestricted guarded counts to
`0.958748` (`0.958747` asymptotic), protected `E_(2, 3)` below `0.979`
to `<= 0.978975`, and ordered first-exit `< 0.955` down to `0.072 h`.

Clause (d) sharpens two-window negative-variation stopping to `K = 42`
and `K = 224`, proves the freely-placed return bound `b_0 + (697/2304) m`
via a sharp positive-part chord inequality, and pinpoints the
single-peak geometry `min(t, L - t)/4` as the obstruction to naive
universal arch balancing.

## Prior-art context

Tao (2019, Remark 1.16) noted fine-scale affine mixing toward natural
density `1`, and four unrefereed 2026 preprints are catalogued in
`wiki/problems/collatz/collatz_conjecture/claims/` (Allikvere, Mazur,
al-Jammas–Kolpakov–Luo, and Nashida, the last stating
`E(X, N_0) <= K N_0^(-c') X` with `c' = 3.5061397667... * 10^(-6)` and
ineffective `K`). This card uses zero external preprints and lifts the
in-corpus log-free all-`X` saving to `0.082506`, more than `23,531`
times Nashida's recorded `c'`.

## What it does not give

- **Effective onset.** The dual-spectral chain inherits ineffective
  onset from the finite-place Subspace Theorem in `L13533`–`L13632`.
- **Occupation `< 0.9170` or unrestricted guarded `< 0.9585`.** Both
  remain open; the single-peak profile `min(t, L - t)/4` blocks naive
  universal arch balancing.

## What was on file and what is new

This card supersedes
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
(`0.9218 -> 0.917494`) and
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]]
(`0.96446 -> 0.958748`), and upgrades `L13707`'s elementary power-law
density exponent to the dual-spectral `0.082506` saving.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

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
  supply the Tier-0 dual-spectral projection, guarded-clock, and
  occupation framework (consuming claims-checked
  [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005)]]
  for ineffective finite-place separation).
- [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
  supplies the log-free inverse-packing density transfer in Clause
  (a)(iii), which relies on the author-recorded research pages
  `wiki/research/g2_divergence/positive_density_constant/entropy_route/{s02_offset_law_information,s04_adaptive_entropy_tail,s08_fixed_length_prefixes,s14_joint_information_density}.md`
  (reviewed inside the snapshot of `L13548`, without invoking
  `L13548`'s `L13549` routing theorem).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extract additional structure from single-peak profiles
      `min(t, L - t)/4` to push occupation below `0.9170`
