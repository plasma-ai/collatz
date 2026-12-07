---
name: theory/g1_tower/L13621_log_depth_partial_tube_exclusion
desc: |
  Unconditional zero-import partial-tube exclusion for Theorem A of the
  logarithmic-depth family (M_d = 2^(d - 6)) via the exact Kronecker/Weyl
  chain-entry limit C_chain = 2.507486475969... and Hoeffding-sharpened
  two-sided divisibility. Excludes full plateaus with linear spread
  Delta/d <= 1016/10000 (improving O(1) by a factor of d), partial tubes
  with delta >= 7504/10000 (tolerating 24.96% arbitrary wild corruption),
  and balanced-density tubes down to delta > 0.65372214... (34.62% corruption).
tags: []
sources: []
id: L13621
statement: |
  Let T(x) = x/2 for even x and T(x) = (3x + 1)/2 for odd x on Z_(>=1),
  and put alpha = log_2 3. Consider the logarithmic-depth family of
  words w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ... where
  d_j = floor(log_2(j + 1)) + 6 and g_j = floor((alpha - 1) d_j) - 2 + b_j
  with b_j in {0, 1}, so each depth d >= 6 is held for M_d = 2^(d - 6)
  consecutive blocks of length a + b_i (a = floor(alpha d) - 2). Define
  the exact Kronecker/Weyl chain-entry limit
  C_chain = sum_(j>=1) (2 + {1 - j alpha}) 2^(-j) = 2.507486475969... .
  Put R_d = ceil(3 M_d / (alpha d)). For a word w in the family, let
  P_(t,j) and F_(t,j) denote the past and future block-bit sums of length
  j at position t inside the depth-d plateau (0 <= t < M_d). Suppose
  there exist constants delta in (0, 1] and Delta* >= 0 and a sequence
  of depths d_m -> infinity with {alpha d_m} -> 1^- (automatically
  satisfied if the hypothesis holds for all large d) such that at each
  d = d_m there exist a slope rho_d in [0, 1] and a subset
  T_d subset {R_d, ..., M_d - R_d} of size |T_d| >= (delta - o(1)) M_d
  obeying |P_(t,j) - rho_d j| <= Delta_d (1 <= j <= R_d) and
  |F_(t,j) - rho_d j| <= Delta_d (0 <= j < R_d) for all t in T_d, with
  limsup_(m -> infinity) Delta_(d_m) / d_m <= Delta*.
  (a) ARBITRARY SLOPE AND WILD CORRUPTION: if
  Delta* < alpha delta / (3 - delta + C_chain) - 1/4, then w is not the
  shortcut-T parity word of any positive integer. In particular:
  (i) for full plateaus (delta = 1, arbitrary slope rho_d in [0, 1]),
  every word with linear spread Delta_d <= (1016/10000) d is excluded
  (exact limit alpha / (2 + C_chain) - 1/4 = 0.10162889...);
  (ii) for partial tubes with Delta_d = o(d) (Delta* = 0, arbitrary
  slope rho_d in [0, 1]), every word with delta >= 7504/10000 is
  excluded (exact limit (3 + C_chain)/(4 alpha + 1) = 0.75035409...,
  tolerating up to 24.96% arbitrary wild outlier positions).
  (b) BALANCED-DENSITY REFINEMENT: if in addition
  (1/|T_d|) sum_(t in T_d) b_t <= 1/2 + o(1) along d = d_m, then w is
  not the shortcut-T parity word of any positive integer whenever
  Delta* < 5 alpha delta / (4(3 - delta/2 + C_chain)) - 1/4,
  yielding Delta* < 0.14564822... at delta = 1 and
  delta > (3 + C_chain)/(5 alpha + 1/2) = 0.65372214... at Delta* = 0
  (tolerating up to 34.62% arbitrary wild corruption).
  Theorem A of the logarithmic-depth family for completely arbitrary
  choices of b_j remains open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g1_tower/L13621_log_depth_partial_tube_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_proof|_proof]]: Proof of L13621: exact Kronecker/Weyl chain-entry limit C_chain along
depths with {alpha d_m} -> 1^-, self-contained Hoeffding-sharpened
two-sided divisibility cutting row-sum overhead from 2 r log_2 M_d to
r log_2 M_d, monotonicity in subset bit density B_T, and certified
arbitrary-slope and balanced-density thresholds.

[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/evidence/_index|evidence/]]: Certified 133-bit flint.arb verification for L13621: rigorous
tail-bracketed C_chain = 2.507486475969... (J = 150, tail <= 3 * 2^(-150)),
full-plateau threshold > 1016/10000, partial-tube threshold < 7504/10000,
and balanced-density thresholds 0.14564822... and 0.65372214... .

***

**Unconditionally excludes every logarithmic-depth word (`M_d = 2^(d - 6)`)
whose plateaus along infinitely many depths with `{alpha d} -> 1^-` hold
either a full-plateau linear-spread tube `Delta_d <= (1016/10000) d`
(arbitrary slope) or a sublinear tube covering `>= 7504/10000` of the
plateau (tolerating `24.96%` arbitrary wild corruption, or `34.62%` when
tube bit density is `<= 1/2`), with zero corpus dependencies.**

## Statement

Consider the logarithmic-depth family `w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ...`
with `d_j = floor(log_2(j + 1)) + 6`,
`g_j = floor((alpha - 1) d_j) - 2 + b_j` (`b_j in {0, 1}`,
`alpha = log_2 3`), holding depth `d >= 6` for `M_d = 2^(d - 6)`
blocks. Define the exact Kronecker/Weyl chain-entry limit
`C_chain = sum_(j>=1) (2 + {1 - j alpha}) 2^(-j) = 2.507486475969...`
and put `R_d = ceil(3 M_d / (alpha d))`. Suppose along a sequence
`d_m -> infinity` with `{alpha d_m} -> 1^-` there exist `rho_d in [0, 1]`
and `T_d subset {R_d, ..., M_d - R_d}` of size `|T_d| >= (delta - o(1)) M_d`
with `|P_(t,j) - rho_d j| <= Delta_d` (`1 <= j <= R_d`),
`|F_(t,j) - rho_d j| <= Delta_d` (`0 <= j < R_d`), and
`limsup Delta_(d_m) / d_m <= Delta*`.

- **(a) Arbitrary slope and arbitrary wild corruption.** Whenever
  `Delta* < alpha delta / (3 - delta + C_chain) - 1/4`, `w` is not the
  parity word of any positive integer. In particular:
  - **Full plateau (`delta = 1`, arbitrary slope):** excludes every
    linear-spread plateau with `Delta_d <= (1016/10000) d` (exact limit
    `alpha / (2 + C_chain) - 1/4 = 0.10162889...`);
  - **Partial tube (`Delta_d = o(d)`, arbitrary slope):** excludes every
    word with `delta >= 7504/10000` (exact limit
    `(3 + C_chain)/(4 alpha + 1) = 0.75035409...`, tolerating up to
    `24.96%` arbitrary wild outlier positions).
- **(b) Balanced-density refinement.** If additionally
  `(1/|T_d|) sum_(t in T_d) b_t <= 1/2 + o(1)` along `d = d_m`, the
  exclusion widens to
  `Delta* < 5 alpha delta / (4(3 - delta/2 + C_chain)) - 1/4`, giving
  `Delta* < 0.14564822...` at `delta = 1` and
  `delta > 0.65372214...` at `Delta* = 0` (tolerating up to `34.62%`
  arbitrary wild corruption).

The complete proof is on [the proof page](_proof.md).

## What it says

Two quantitative sharpenings combine to break through the exponential
plateau length `M_d = 2^(d - 6)` of
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|the logarithmic-depth case of L527]]
without importing any external theorem:

1. Along depths with `{alpha d_m} -> 1^-`, the chain-entry height bound
   tightens from `3 M_d` to `(C_chain + o(1)) M_d` with
   `C_chain = 2.507486475969...`, while the plateau's own growth rate
   rises toward `2 + {alpha d_m} -> 3`.
2. Replacing naive box pigeonhole by a Hoeffding concentration step
   inside two-sided divisibility halves the `2 r log_2 M_d` row-sum
   entropy overhead to `r log_2 M_d + O(r sqrt(d))` (`~ r d`).

Together these push the allowed spread on an entire `2^(d - 6)`-block
plateau from bounded (`O(1)` in `L13487`) to linear in `d`
(`0.10162889... d`), and even when `Delta_d = o(d)`, allow up to
`24.96%` (or `34.62%` at balanced density) of the plateau positions to
be completely arbitrary wild bits outside the tube.

## What it does not give

- **No settlement of `log_depth_case` Theorem A for irregular words.**
  A random plateau of length `M_d = 2^(d - 6)` wanders by
  `~ sqrt(M_d) = 2^((d - 6)/2)` from every line, far larger than
  `0.1016 d`, so generic irregular words remain open.

## What was on file and what is new

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1)]]
and
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0)]]
covered bounded-spread or paired plateaus;
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|excluded_word_classes]]
recorded unfiled reports on locally balanced factors. This card gives a
zero-import tier-0 exclusion that lifts full-plateau spread from `O(1)`
to `0.10162889... d` across all slopes and introduces the first
partial-tube exclusion tolerating up to `24.96%` (`34.62%` balanced)
completely unrestricted wild outlier positions.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
every step is self-contained. No independent review is filed under the
verification contract, and no Lean declaration covers the claim.

**Area frame.**
[[theory/g1_tower/_index|The g1_tower chapter frames exclusions for Theorem A of the logarithmic-depth family]].

**Comparison-only references.**
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]],
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487]],
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513]], and
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|log_depth_case]]
provide context; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13621_log_depth_partial_tube_exclusion/evidence/main.py
```

Both default and `--quick` runs complete in under one second and certify
the tail-bracketed value `C_chain = 2.507486475969...` and all four
arbitrary-slope and balanced-density thresholds in 133-bit `flint.arb`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend partial-tube exclusions beyond single-slope tubes toward
      general irregular words in `log_depth_case` Theorem A
