---
name: theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts
desc: |
  Independent certified verification of the four-track span-215
  construction and clean-record counts of fixed_lag (b)-(c), primitive
  (B_12, B_17) factorization with minimal starts (2167070, 626262302),
  exhaustive 11,124 x 565,353 proof of uniqueness of (x = 6 mod 8,
  {0, 78, 94, 126}) among simultaneous self-returning clusters of size
  >= 4, and exact sites-vs-steps resolution for 120-site (< 2^136) vs
  121-site (> 2^136) word counts.
tags: []
sources: []
id: L13618
statement: |
  Let alpha = log_2 3. A clean list of length m is
  (a_0(phi), ..., a_(m-1)(phi)) with
  a_i(phi) = floor(phi + (i + 1) alpha) - floor(phi + i alpha) in {1, 2}
  (phi in [0, 1)). For v in Z_(>=1), put t(v) = 2^(v_2(v)). A track
  along (a_i) is a positive integer sequence v_0, ..., v_m satisfying
  2^(a_i) v_(i+1) = 3 v_i + t(v_i), t(v_i) <= 4, and
  2^(a_i) t(v_(i+1)) > t(v_i) at every step (equivalently, labels
  b_i = 2 - v_2(v_i) in {0, 1, 2} satisfy b_(i+1) < b_i + a_i).
  (a) INDEPENDENT VERIFICATION OF FOUR-TRACK SPAN-215 FACTS: every one
  of the 221 clean lists of length 220 contains the length-55 phase-0
  marker; the 331 clean lists of length 330 produce exactly two return
  blocks between successive marker ends, rb_53 (length 53, advance sum
  84) and rb_94 (length 94, advance sum 149); the starts
  x_53 = 142518420527169830614274334 and
  x_94 = 1876894381148901367651929822455455704122724638 (both congruent
  to 6 mod 8) carry offsets (0, 78, 94, 126) in strict increasing order
  within maximum span 215 back to y congruent to 6 mod 8 with offsets
  (0, 78, 94, 126) and at least 2 residues mod 4 at every step; and the
  6-block join rb_53^5 rb_94 (359 steps) yields 1,440 pairwise distinct
  odd values within span 215.
  (b) PRIMITIVE (B_12, B_17) FACTORIZATION AND EXHAUSTIVE UNIQUENESS:
  put B_12 = (1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2) (length 12, sum 19,
  3^12 - 2^19 = 7153) and B_17 = B_12 (1, 2, 2, 1, 2) (length 17,
  sum 27, 2^27 - 3^17 = 5077565). Then rb_53 = B_12^3 B_17 and
  rb_94 = B_12^2 B_17 B_12^3 B_17, so every clean tape is a
  concatenation of B_12 and B_17. For the offset cluster (0, 78, 94, 126)
  with y_0 congruent to x_0 mod 8, the minimal starts on B_12 and B_17
  are x_12 = 2167070 and x_17 = 626262302 (both congruent to 6 mod 8,
  span 215, at least 2 residues mod 4 at every step). Moreover,
  exhaustive enumeration of all 11,124 self-loop (b_0 = b_12) legal
  words of B_12 and all 565,353 self-loop (b_0 = b_17) legal words of
  B_17 establishes that B_12 admits self-returning clusters up to size 6,
  B_17 caps at size 4, and (x_0 congruent to 6 mod 8, {0, 78, 94, 126})
  is the unique simultaneous self-returning offset cluster of size >= 4
  on (B_12, B_17).
  (c) EXACT BRIDGE COUNT AND SITES-VS-STEPS RESOLUTION: over all 121
  clean lists of length 120 (120 advances, 121 sites), the exact minimum
  number of bridges (b_0 = b_120 = 1) is
  12527248470280220602622019860835545288547 = 2^(133.202193...) > 2^133
  (maximum 23639196005814174198989492844045843174288 = 2^(134.118304...)).
  For 120 sites (119 advances, across all 120 clean lists) — and
  identically for 120 advances with fixed initial label b_0 — the exact
  maximum word count is 2^(135.491149...) < 2^136, confirming
  delta_w = 136/(120 alpha), gamma_1 = 1/4 - delta_w/8 = 0.1606182849...,
  and gamma_2 = (47/72) delta_b - 1/4 = 0.2064747557... > gamma_1. By
  contrast, for 120 advances with free initial label (121 sites), every
  clean list has between 2^(136.224950...) and 2^(136.788045...) words
  (> 2^136).
  [map: odd map O]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_proof|_proof]]: Proof of L13618: certified Sturmian cut separation, primitive
(B_12, B_17) factorization, Diophantine congruence and backward 2-adic
ultrametric induction showing self-loop necessity and automatic
intermediate track validity, exhaustive 11,124 x 565,353 cluster
classification, and exact 119-step vs 120-step word and bridge counts.

[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/evidence/_index|evidence/]]: Certified 133-bit flint.arb Sturmian cut enumeration and exact Python
integer verification for L13618: all five finite facts of fixed_lag (b),
(B_12, B_17) minimal starts (2167070, 626262302), exhaustive 11,124 x
565,353 cluster uniqueness, and exact 119-step / 120-step word and
bridge counts.

***

**Independently certifies all finite facts and clean-record counts of
`fixed_lag` (b)–(c), factors every clean tape into primitive blocks
`(B_12, B_17)` with minimal 7- and 9-digit starts, proves exhaustively
that `(x_0 = 6 mod 8, {0, 78, 94, 126})` is the unique simultaneous
self-returning offset cluster of size `>= 4`, and resolves the 120-site
versus 121-site word-count convention.**

## Statement

Let `alpha = log_2 3`. A clean list of length `m` is
`(a_0(phi), ..., a_(m-1)(phi))` with
`a_i(phi) = floor(phi + (i + 1) alpha) - floor(phi + i alpha)`
(`phi in [0, 1)`). A track along `(a_i)` is a sequence of positive
integers `v_0, ..., v_m` obeying `2^(a_i) v_(i+1) = 3 v_i + t(v_i)`,
`t(v_i) = 2^(v_2(v_i)) <= 4`, and `2^(a_i) t(v_(i+1)) > t(v_i)`
(labels `b_i = 2 - v_2(v_i) in {0, 1, 2}` with `b_(i+1) < b_i + a_i`).

- **(a) Certified verification of four-track span-215 facts.** Every one
  of the `221` clean lists of length `220` contains the
  length-`55` phase-`0` marker; the `331` clean lists of length `330`
  yield exactly two return blocks `rb_53` (`(53, 84)`) and `rb_94`
  (`(94, 149)`); the reported 27- and 46-digit starts `x_53`, `x_94` (`= 6 mod 8`) carry
  offsets `(0, 78, 94, 126)` in strict order within span `215` back to
  `y = 6 mod 8` with offsets `(0, 78, 94, 126)` and `>= 2` residues
  mod `4` at every position; and the 6-block CRT join `rb_53^5 rb_94`
  (`359` steps) yields `1,440` pairwise distinct odd values within span
  `215`.
- **(b) Primitive `(B_12, B_17)` factorization and exhaustive
  uniqueness.** With `B_12 = (1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2)`
  (length `12`, sum `19`, `3^12 - 2^19 = 7153`) and
  `B_17 = B_12 (1, 2, 2, 1, 2)` (length `17`, sum `27`,
  `2^27 - 3^17 = 5077565`), `rb_53 = B_12^3 B_17` and
  `rb_94 = B_12^2 B_17 B_12^3 B_17`. Minimal starts for
  `(0, 78, 94, 126)` on `B_12` and `B_17` are `x_12 = 2,167,070` and
  `x_17 = 626,262,302`. Exhaustive enumeration of all `11,124` self-loop
  legal words of `B_12` (max cluster size `6`) and all `565,353`
  self-loop legal words of `B_17` (max cluster size `4`) proves that
  `(x_0 = 6 mod 8, {0, 78, 94, 126})` is the unique simultaneous
  self-returning offset cluster (`y_0 = x_0 mod 8`) of size `>= 4` on
  `(B_12, B_17)`.
- **(c) Exact bridge count and sites-vs-steps resolution.** Over all
  `121` clean lists of length `120`, the exact minimum bridge count
  (`b_0 = b_120 = 1`) is `12527248470280220602622019860835545288547 =
  2^(133.202193...) > 2^133` (maximum `2^(134.118304...)`). For `120`
  sites (`119` advances) — and identically for `120` advances with fixed
  `b_0` — the exact maximum word count is `2^(135.491149...) < 2^136`,
  confirming `gamma_1 = 0.1606182849...` and
  `gamma_2 = 0.2064747557... > gamma_1`. For `120` advances with free
  `b_0` (`121` sites), every clean list has between `2^(136.224950...)`
  and `2^(136.788045...)` words (`> 2^136`).

The complete proof is on [the proof page](_proof.md).

## What it says

All five finite facts of Report (b) and both record counts of Report (c)
on [[research/g2_divergence/band_residence/fixed_lag|the fixed-lag page]]
previously lacked any executable code in the repository and had not been
rerun. This card certifies every one of them from scratch using 133-bit
`flint.arb` Sturmian cut separation and exact integer arithmetic. It
further reveals the exact structural origin of the four-track span-215
construction: the 53- and 94-step return blocks factor into the
primitive Sturmian blocks `B_12` and `B_17`, reducing the 27- and
46-digit starts to 7- and 9-digit integers, and an exhaustive search over
every self-loop word proves that four tracks is sharp (no five-track
simultaneous self-returning cluster exists on `(B_12, B_17)`, and
`{0, 78, 94, 126}` at `x_0 = 6 mod 8` is the unique size-4 solution).
Finally, clause (c) removes the sites-vs-steps ambiguity in `fixed_lag`
by showing that `< 2^136` holds for `120` sites (`119` advances) or
`120` advances with fixed `b_0`, whereas `121` sites (`120` advances
with free `b_0`) strictly exceeds `2^136`.

## What it does not give

- **No multi-track obstruction on one orbit.** As noted on `fixed_lag`,
  the four tracks start at four separate integers chosen for the clean
  list and do not place four tracks on a single Collatz orbit.
- **No exclusion of larger non-self-returning clusters.** The uniqueness
  classification covers simultaneous self-returning offset clusters
  (`y_d = y_0 + d`, `y_0 = x_0 mod 8`) on `(B_12, B_17)`; clusters
  whose offsets permute or drift across blocks are outside clause (b).

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
every assertion is proved by algebraic reduction and certified finite
computation. No independent review is filed under the verification
contract, and no Lean declaration covers the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames clean-list track constructions and finite word/bridge counts at width eight]].

**Comparison-only references.**
[[research/g2_divergence/band_residence/fixed_lag|fixed_lag]] and
[[research/g2_divergence/band_residence/h1_and_depth_one_visits|h1_and_depth_one_visits]]
record the original un-rerun finite reports that this card certifies and
sharpens.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/evidence/main.py
```

The default full run completes in under two seconds and runs every check
including the full `11,124 x 565,353` exhaustive `(B_12, B_17)`
classification. Pass `--quick` (under 0.5 seconds) to run all facts,
starts, 359-step CRT chain, `B_12` classification, and 119/120-step
counts while skipping the `565,353`-word `B_17` loop.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Classify simultaneous offset clusters that permute or shift mod 8
      across `(B_12, B_17)`
