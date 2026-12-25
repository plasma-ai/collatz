---
name: theory/spine_potential/L13529_core_above_floor_slope
desc: |
  The odd starts with a long core above a floor, and the slope 16/7. If
  no odd y has a core of at least 16 b(y) odd terms above half its bit
  length with 16 G <= 7 j, the slope 16/7 of L13523 is admissible and
  L527 holds. If a slope above 16/7 fails, the number of such starts of
  h bits has upper exponent at least max((21/32)(1 - tau),
  1 - 25 tau/11): 21/64 at the half floor; L15000 raises it to 1 - tau.
  With no hypothesis the exponent is at most 1 - I tau. The gap between
  the two is open.
tags: []
sources: []
id: L13529
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. O_t(n) is the number of odd terms among the
  first t terms of the orbit of n, N_t(n) the number of maximal odd
  runs started before t, rho(n) the time of the first repeat, and a
  real a >= 0 is admissible when O_t(n) <= a N_t(n) + Lambda log2(n + 1)
  + B for constants Lambda, B, every n >= 1 and every finite
  t <= rho(n), as in L13523. For odd y, y_0 = y, y_1, ... are the odd
  terms of its orbit, e_i = v_2(3 y_i + 1), G_i the number of k < i with
  e_k > 1, and b the bit length. A core of length j at y is the list of
  the first j odd terms of y, when they are consumed before any repeat
  and j - i > (9/4)(G_(j-1) - G_i) for every 0 <= i < j. For
  0 < tau < 1 it is above the floor tau when each of its terms is at
  least 2^(floor(tau b(y))). D_tau(h) is the number of odd y of h bits
  that have a core above the floor tau of some length j >= 16 h with
  16 G_(j-1) <= 7 j, and d_tau = limsup log2(1 + D_tau(h)) / h.
  (a) If D_(1/2)(h) = 0 for every h >= 1, then
  O_t(n) <= (16/7) N_t(n) + 32 b(n) for every n >= 1 and every finite
  t <= rho(n); so 16/7 is admissible and L527 holds.
  (b) If some real a > 16/7 is not admissible, then for every
  0 < tau < 1, d_tau >= max((21/32)(1 - tau), 1 - (25/11) tau). So if
  d_tau is smaller than that for one tau, in particular if
  d_(1/2) < 21/64, every a > 16/7 is admissible and L527 holds.
  (c) If floor(tau h) >= 195 and 16 h <= 2^(floor(tau h)), then
  D_tau(h) <= 6300 h^2 2^((1 - I tau) h), with I = 1 - H_2(3/5) =
  0.0290494... and H_2 the binary entropy; so d_tau <= 1 - I tau. The
  term (21/32)(1 - tau) of (b) is conditional on L5432 and the term
  1 - (25/11) tau on L13522. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13523, L13528, L5432, L13522]
created: 2026-12-01T15:01:01Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L13529_core_above_floor_slope

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13529_core_above_floor_slope/_proof|_proof]]: Proof of the claim: the setting, the earliest maximum of a score, the
blocks cut at a fraction of the bits of their head and the slope 16/7,
the long lists that a failing slope gives at high heads, a side branch
with no small ancestor, the predecessors with a clock, the root moved
down to a least term and the count, and what the argument uses.

[[theory/spine_potential/L13529_core_above_floor_slope/evidence/_index|evidence/]]: Exact checks for the claim on long cores above a floor: the constants
and the four exponents at the half floor, the lemma of the earliest
maximum on every short word of gaps, the parents of an odd integer,
the bound of clause (a) at every time on small orbits, the longest
core above the half floor on four whole shells, and the retained
census below 2^40. Clause (b) is asymptotic and cannot be tested.

***

## Statement

The setting is that of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]:
`T(x) = x/2` for even x and `(3x + 1)/2` for odd x; `O_t(n)` is the
number of odd terms among the first t terms of the orbit of n,
`N_t(n)` the number of maximal odd runs started before t, `rho(n)` the
time of the first repeat; and a real `a >= 0` is *admissible* when
`O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B` for some constants, every
`n >= 1` and every finite `t <= rho(n)`. For odd y, `y_0 = y, y_1, ...`
are the odd terms of its orbit, `e_i = v_2(3 y_i + 1)`, `G_i` is the
number of `k < i` with `e_k > 1`, and `b(y)` is the bit length.

**Cores above a floor.** A core of length j at an odd y is the list of
the first j odd terms of y, when they are consumed before any state of
the orbit repeats and

    j - i > (9/4) (G_(j-1) - G_i)    for every 0 <= i < j,

as in
[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]].
For `0 < tau < 1` the core is *above the floor tau* when each of its
terms has more than `tau b(y)` bits, that is, is at least
`2^(floor(tau b(y)))`.

**The count.** `D_tau(h)` is the number of odd y of h bits that have a
core above the floor `tau` of some length `j >= 16 h` with
`16 G_(j-1) <= 7 j`, and `d_tau` is the upper limit of
`log2(1 + D_tau(h)) / h`. The last condition says that the core has at
most `7/16` of a gap per term.

**Claim.**

- **(a) No such core gives the slope 16/7.** If `D_(1/2)(h) = 0` for
  every `h >= 1`, then `O_t(n) <= (16/7) N_t(n) + 32 b(n)` for every
  `n >= 1` and every finite `t <= rho(n)`. So `16/7` is admissible, and
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds by
  clause (a) of L13523.
- **(b) A failing slope gives many such cores.** If some real
  `a > 16/7` is not admissible, then for every `0 < tau < 1`,
  `d_tau >= max((21/32)(1 - tau), 1 - (25/11) tau)`. So if `d_tau` is
  below that bound for one `tau`, every `a > 16/7` is admissible and
  L527 holds. At the half floor the bound is `21/64`.
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) raises the bound to `1 - tau`]],
  which is `1/2` at the half floor, with the predecessor count of
  [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 (tier 0)]].
- **(c) What is proved about the count.** If `floor(tau h) >= 195` and
  `16 h <= 2^(floor(tau h))`, then
  `D_tau(h) <= 6300 h^2 2^((1 - I tau) h)`, with
  `I = 1 - H_2(3/5) = 0.0290494...` So `d_tau <= 1 - I tau`, which is
  `0.98547...` at the half floor.
  [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 lowers the bound at the half floor]]
  to `0.9739`, and
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 lowers it to `0.96446`]]:
  `d_(1/2) <= 0.96446`.

The first term of the bound in (b) is conditional on
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
and the second on
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]].
Clauses (a) and (c) are not. The proof is on the
[proof page](_proof.md).

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The claim is a criterion: no bound
for `D_tau` beyond clause (c) is proved, and L527 stays open.

**Dependency roles.**

- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 supplies the setting and its clause (a)]]:
  an admissible slope at most `7/3` gives L527. It is used by its
  statement. L13523 is at tier 0; its clause (a) is checked by Lean
  outside the corpus's Lean tree.
- [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (d), is clause (c) here]]:
  a start counted by `D_tau(h)` keeps its first 16h odd terms above
  the floor. It is at tier 0.
- [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432 supplies predecessors with a clock]]:
  for an odd v prime to 3 and `X >= 64 v`, at least
  `2^(-46) (X/v)^(21/32)` odd integers prime to 3 reach v with every
  value of the path at most X and at most `1 + ceil(32 log2 X)` odd
  steps. It is used by its statement, in sections 5 and 6 of the
  proof, for the term `(21/32)(1 - tau)`. It is at tier 0, with a Lean
  declaration in the corpus's tree and no filed audit of its fidelity.
- [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 supplies the counted predecessors of full exponent]]:
  for `X >= D v`, at least `X / (D v^(25/11))` odd starts in
  `[X/32, X)` reach v in at most `(202/3) log2 x` odd steps. It is used
  by its statement, in the same sections, for the term
  `1 - (25/11) tau`. It is at tier 0, checked by Lean against an
  outside development and not in the corpus's Lean tree. At the half
  floor that term is negative, so nothing there rests on L13522.

**Derived again for this card.** Every clause.

- Clause (a): the lemma of the earliest maximum, the blocks cut at
  half the bits of their head, the sum of the head bits, and the
  constant 32.
- Clause (b), step by step: the block with a large surplus per bit of
  its head; the long list at the slope a and its margin; the heads
  taken high, at late minima of one orbit when the heads would stay
  bounded; the side branch with no small ancestor; the family of
  predecessor paths from the two statements; the root moved down to
  the least term of a path that falls too low; the absence of a
  repeat; the scores, the gap count, the length and the floor of the
  new core; the count and the two limits.
- By program: the lemma on every word of 14 gap indicators; the
  parents; the bound of clause (a) at every time on every orbit
  starting below `2^14`; the longest core above the half floor on four
  whole shells; and that no start below `2^40` has 16 odd terms per
  bit, from the retained census.

**Read once and not derived again.** Nothing in the claim. The text
from which the claim was derived takes its predecessors from the
certificate inside the proof of
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]], with the
exponent `41/64`; that use of L149 through its proof was read once and
is not needed here. The same text has versions of clause (b) for pairs
of adjacent starts and for pairs at a common small difference; they
are on the
[[research/g1_tower/starts_above_floor_l13528/_index|research page]],
read once.

**On record.** The statement of clause (b) with `41/64`, a proof of
it, and clause (a) as a remark, come from work by an outside model on
the open step of L13523. One full adversarial reading of that text was
made on 2026-12-01, in a fresh session, charged to assume the argument
broken. It is by the same outside model, `gpt-6.2-astra`, so it is not
an independent reading in the sense of the corpus. It is not a filed
review and gives no tier. The derivation on the proof page is by a
model of another family, Claude Fable 5.2, which wrote none of that
text.

- **Its verdict** was that the implication stands, and that clause (a)
  is correct.
- **What it added.** That L5432 supplies the predecessors of section 5
  by its statement, which raises the threshold at the half floor from
  `41/128` to `21/64`. This page takes that road.
- **Its computations.** `D_(1/2)(H) = 0` on the ten whole shells of 18
  to 32 bits that it enumerated, with the longest core above the half
  floor in each; the evidence here finds its figures again at 18, 20,
  21 and 22 bits. The closest start it found, in searches up to 1537
  bits, has 683 terms at 53 bits, against the 848 that 16 per bit ask
  for. It reconstructed the 54 rows of the certificate of L149 and ran
  the argument on five families of controls, each failing at a named
  line.
- **What it left open.** Whether any odd y has such a core:
  [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]].

**What it says.** L13523 reduces L527 to a slope: a bound on the odd
terms of an orbit by a multiple of its runs. This claim ties the slope
`16/7` to one kind of start: an odd y whose orbit keeps, for at least
16 odd terms per bit of y, more odd terms than `9/4` times the gaps on
every suffix, with few gaps overall, and never falls below half the
bit length of y. If there is no such start, cut any orbit at each
halving of its bit length; each piece then has a bounded surplus per
bit, and the pieces sum to the slope `16/7`. In the other direction, a
failing slope gives a piece with a large surplus, hence a long core;
its head can be taken high and given a side parent that no small
number reaches. The predecessors of that parent inherit the core. If
some of them dip under the floor on the way, the argument restarts
from the lowest point of the dip, which is a smaller head with the
same property. So in the end many starts of one bit length have a long
core above their own floor: at least `2^((21/32)(1 - tau) h)` of them.

**Relation to the corpus.**

- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 gets the slope `23/10` from any power saving for its count `E_(9/4,32)`]],
  a count with no floor at a horizon of 32 odd terms per bit, and
  shows that a failing slope above `2.2731` gives that count the upper
  exponent 1. Here the count has a floor and a horizon of at
  least 16 per bit, a failing slope makes its exponent at least
  `21/64` at the half floor, and at least `1/2` by L15000, so an
  exponent below `1/2` is asked for in place of any saving. The two
  counts are not comparable: a core of length
  at least 16h need not have a passing prefix of a length near 32h.
- **Why L5432 can be used here.** The card of L13523 says that L5432
  cannot stand in for L13522 there: that argument discards
  `2^((1 - delta) B)` starts to control the descent of the incoming
  paths, which a family of exponent `21/32` cannot afford. Here the
  incoming paths need no such control. Their clock is bounded by the
  statement, their cost in score is paid by a list that is long
  compared with the bits of its head, and a path that falls too low
  moves the root.
- **The corpus's route at `21/32`.**
  [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440 turns a count below `R^(21/32)` of the starts that climb to a polynomial height into a bound for every orbit]],
  and
  [[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_index|L5448 makes a saving below that exponent equivalent to a polynomial bound on records]].
  Clause (b) has the same shape and the same exponent per bit of
  `X/v`, for another kind of start and another conclusion: a slope,
  and through it L527.
- [[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527, clauses (c) and (e), attach the counted predecessors of L13522 to a core]],
  which is the mechanism of the term `1 - (25/11) tau`.
- [[research/g1_tower/starts_above_floor_l13528/_index|The research page]]
  records what is measured, which routes to a bound for `D_tau` are
  closed, and the four exponents side by side.

**What must not be concluded.**

- **L527 is not proved.** The hypothesis of clause (a) is open, and so
  is every bound for `d_tau` below `1 - I tau`, and below the `0.96446`
  of L13537 at the half floor.
- **The zero counts decide nothing.** `D_tau(h) = 0` for every
  `h <= 40` because no start below `2^40` has 16 odd terms per bit
  before its first 1. The claim concerns starts with more.
- **No converse.** An admissible slope gives no bound for `D_tau`. One
  start with such a core would void the hypothesis of clause (a) and
  would not make any slope fail.
- **Nothing at the slope `16/7` in clause (b).** Its proof needs a
  slope strictly above.
- **Nothing for other maps.** The parents, the predecessor counts and
  the product are those of the map with `3x + 1`.

**How to verify.** Read the [proof page](_proof.md), with the
statements of L5432 and L13522 and clause (d) of L13528. Then rerun
the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L13529_core_above_floor_slope/evidence/main.py

## Roadmap

To raise the standing: an independent review of sections 3 to 6 of the
proof page. To use the claim: prove
[[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]],
or an upper bound for `d_(1/2)` below `1/2`, which is enough by
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000]];
clause (b) here asks for one below `21/64`.

Towards
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: the claim
concludes it from L13530, or from `d_(1/2)` below `21/64`, and does not
use it.
