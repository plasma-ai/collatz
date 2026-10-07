---
name: research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor
desc: |
  Lead: L609's running-maximum floor composed with the tape score
  dictionary forces max_{j<=i} delta_j >= gamma log2 i - C(n),
  gamma > 81/80, on every positive realizer of a drifted Sturmian
  word -- emptying the annex's just-summable bottom slice
  {limsup (max_{j<=i} delta_j)/log2 i < 81/80}. The greedy-tracker
  witness (ratio -> 2) survives: a strict narrowing, not a kill.
  First class-unrestricted tape-coordinate floor on this ground;
  improves SLOW-KILL's 200/199. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T22:39:01Z
updated: 2026-10-07T21:15:51Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor/evidence/_index|evidence/]]: Two-profile exact-integer control on word profiles alone (no
orbits computed): the exponent certificate 81/80 < gamma < 80/79
by exact integer powers; the just-summable profile fails the floor
test at every i >= 2^1681 (bandwise closure, divergent margin,
exact summability majorant); the deferred-jump realization along
the double-step floor sites of log2 3 is admissible with bounded
deficit; the greedy tracker survives. Exit 0 = green.

***

**Status: open.** Tier 0 throughout — a composition of tier-0
objects, stated as such; nothing here supports anything outside its
authoring subtree until the named gates land.

## The connection

Value side:
[[theory/spine_potential/L609_lifetime_occupancy_density/_index|L609]]
(transducer occupancy calculus, G1 chapter) holds,
divergence-conditioned and with H1 consumed nowhere: whenever
`T + 1 > n_4078`, the running maximum of a divergent positive
shortcut orbit obeys
`X_T >= (2/3)((197/796)(T + 1 - n_4078))^gamma` with
`gamma = log(3/2)/log(597/400) > 81/80` (exact certificate
`(200/199)^80 < 3/2 < (200/199)^81`; the additive `n_4078`,
`log2 n_4078 = 2385`, is compulsory — the statement is asymptotic
and no finite computation exhibits it).

Word side: the corrected live enemy of
[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/_index|sturmian_corridor_annex]]
is the DRIFTED class — placements `a_i = floor(i mu) - delta_i`
with `mu = log2 3` (the annex writes this slope `lambda`; renamed
here because L609's occupancy factor is also `lambda = 199/200`),
`delta_i -> infinity`, `Sigma 2^(-delta_i) < infinity`,
`delta = o(i)` — and drifted words are the canonical structured
inhabitants of the un-priced sub-linear score band of the enemy
class E on
[[research/spine_potential/no_divergent_orbit_l529/leads/realized_score_dichotomy/_index|realized_score_dichotomy]]
(gap 5 of its map; the residual-E integrality demand under its
sharpening list). The composition below is recorded only on this
page: L609's card names no annex or dichotomy consumer.

## The composition lemma

Conventions align with no translation gap: the annex's drifted
section is written in the dichotomy's tape score coordinate
(`theta_i = i mu - a_i`), and tape position = shortcut step = one
halving, so the i-th anchor of a hypothetical realizer sits at
L609's shortcut clock `T_i = a_i`.

1. **Score at anchors.** `theta` at the i-th anchor is
   `i mu - a_i = {i mu} + delta_i`, so `theta = delta_i + O(1)`.
2. **Value at anchors.** The dichotomy's exact dictionary:
   `x_N = 2^(theta_N) m_N` with
   `m_N = n Prod_{odd k<N}(1 + 1/(3 x_k)) in [n, n P_inf]`, and
   `P_inf` is finite on divergent orbits by
   [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0).
   Hence `x_(a_i) < n P_inf 2^(delta_i + 1)`.
3. **Block peaks.** Within a block the peak sits immediately after
   the odd step, a factor `< 2` (`(3x+1)/2 < 2x`); halvings only
   decrease. Hence
   `X_(T_i) = max_(t <= a_i) x_t < n P_inf 2^(max_(j<=i) delta_j + 2)`.
4. **Divergence discharge (no circularity).** A positive realizer
   of a drifted word has `theta_N -> +infinity` even between
   anchors (the within-block minimum sits `>= delta_(i+1) - mu`),
   so `x_N >= n 2^(theta_N) -> infinity`: the realizer diverges,
   and L609's divergence conditioning is discharged from the word,
   never assumed. The anchor deficit sum is
   `<= Sigma 2^(-delta_i) < infinity`, so drifted words genuinely
   live in E.
5. **Clock floor.** The load-bearing clock bound is the lower one:
   `a_i = floor(i mu) - delta_i >= i` eventually (`mu > 1`,
   `delta = o(i)`). The upper bound `a_i <= i mu` is true but not
   what the floor consumes.
6. **The floor.** Feeding 3 and 5 through L609's display — for
   every i with `a_i + 1 > n_4078`,
   `n P_inf 2^(max_(j<=i) delta_j + 2)
   > (2/3)((197/796)(i + 1 - n_4078))^gamma` — gives: every
   positive integer realizer of a drifted word satisfies

   ```
   max_(j<=i) delta_j >= gamma log2 i - C'(n),   gamma > 81/80,
   ```

   for all sufficiently large i, with `C'(n)` explicit from
   `n P_inf`, the coefficient `197/796`, and the additive `n_4078`.

**Corollary (the emptied slice).** No drifted word with

```
limsup_i (max_(j<=i) delta_j) / log2 i  <  81/80
```

has a positive integer realizer.

## The slice is inhabited, and the survivor

The slice is stated on the running maximum of the profile — `delta`
itself need not be monotone — and its admissibility form matters:
placements must strictly increase, so `delta` may step up only at
the double-step floor sites of `mu` (density `mu - 1`, gaps at most
2 — no two consecutive single sites, since `floor(2 mu) = 3`).
Deferring the jumps of the target profile
`delta_i = log2 i + 2 log2 log2 i + O(1)` to those sites realizes
it with bounded deficit: an admissible drifted word —
`2^(-delta)` summable at ratio `-> 1 < 81/80` — that the corollary
kills. This is ground none of the annex's word-side instruments
reach, and the exclusion regime is genuinely asymptotic: for the
filed integer profile the floor test holds at every `i >= 2^1681`
(the evidence certifies the onset bandwise), so the control runs as
huge-integer comparisons, never a small-i scan — consistent with
the compulsory `n_4078`.

The annex's own explicit witness — the ascent-law greedy tracker,
`tau_i - 3 <= delta_i <= tau_i` with `tau_i = 2 floor(log2(i+1))`,
ratio `-> 2` — SATISFIES the floor. The composition is therefore a
strict narrowing of the drifted class, not a kill: the surviving
band is `limsup (max_(j<=i) delta_j)/log2 i >= 81/80`.

## Precedent and reach

The floor's species has a recorded precedent:
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|gap_a_mod8_branch_criterion]]'s
RATE-OCC/SLOW-KILL (tier 0) installs a running-record floor
`max_(i<=K) Delta_i >= (200/199) log2 K - O_H(log log K)` that
kills the return-coordinate log-band `1 < c < 200/199` on the G2'
corner word class. This page's floor is not the first of its
species; it is the first class-unrestricted floor in tape
coordinates covering the annex's drifted class — ground the corner
grammar does not reach — and it improves the constant
`200/199 -> gamma > 81/80`. The precedent's
chronological-vs-running-record countermodel (staged resets with
sparse, arbitrarily late valleys defeat any occupancy derivation of a
chronological floor; the chronological statement itself is recorded
there as undetermined) is the reason this floor too is stated on the
running maximum, never chronologically; nothing here supplies
time-localized re-descent counts.

## Standing

Tier 0 — a composition of tier-0 objects, stated as such. Consumed
at recorded rung: L609, tier 0, author-recorded (depends on
L607/L608, both tier 0; the tier-1 gates are open, so the whole AFS
package's verification debt applies to everything filed here); the
annex's drifted-class correction, tier 0; the score dictionary,
tier-0 lead material riding L683 (tier 0); the precedent
RATE-OCC/SLOW-KILL, tier 0. Provisional standing propagates:
everything here inherits L609's tier-0 foundation until its verify
channel lands.

## Fences

No anchored effective engine anywhere — the lemma is dictionary
algebra and elementary counting, and every `log2 3` decision in the
evidence is an integer power comparison. Nothing here is a
finite-cylinder exclusion: the corollary empties an infinite word
class and only that — the floor's onset (`n_4078`, and `2^1681` for
the filed profile) forbids any finite exhibition. The result is a
divergence-conditioned structure statement — divergence is derived
from the word in step 4, and no measure, density transfer, or
averaging currency enters. The floor holds for the running maximum
only; the precedent's countermodel refutes deriving the chronological
form from occupancy, and leaves that form itself undetermined.

## What would sharpen this

- L609 surviving the verify channel (its tier-1 gate) — the single
  foundation gate under everything here.
- An exact statement plus fresh-context audit of the composition
  lemma as one mintable row; offered upward for minting.
- Re-derivation of the running-max clause at L609's pushed factors
  (`lambda = 497/500`, `K2 = 4088`, `eta > 1/68`;
  `lambda = 993/1000`, `K2 = 5209`, `eta > 1/58`): through
  `gamma = 1/(1 - eta)` the same composition then raises the slice
  constant `81/80 -> 68/67 -> 58/57`. The card files N24.2 at
  `lambda = 199/200` only, so `81/80` is the constant of record.
- A value-side instrument reaching the surviving band between
  `81/80` and the tracker's ratio 2.
