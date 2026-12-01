---
name: theory/spine_potential/L13528_starts_above_floor_counts
desc: |
  Counts, with no hypothesis, of the odd starts of H bits whose odd
  terms stay above a floor of about tau H bits: at most
  2 + 2^(H-1) p/M reach one target at one clock, the exponent
  min(1, 1 - tau + sigma) for a set of targets is attained, those that
  stay above the floor for 16H odd terms number O(H^2 2^((1 - I tau) H)),
  and those that meet one orbit before falling below the floor number
  O(H^2 2^((1 - tau/40) H)). Nothing is said of what follows a target.
tags: []
sources:
  - Jeffrey C. Lagarias, The 3x+1 problem and its generalizations,
    American Mathematical Monthly 92 (1985), Theorem D.
  - David Applegate and Jeffrey C. Lagarias, Density bounds for the
    3x+1 problem. I. Tree-search method, Mathematics of Computation 64
    (1995), display (3.15).
id: L13528
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For odd x, y_0 = x, y_1, ... are the odd
  terms of its orbit in order, and b is the bit length. An odd start of
  H bits is an odd x with 2^(H-1) <= x < 2^H. For an integer M >= 1, x
  reaches w at the clock p above M when y_p = w and y_i >= M for every
  i < p. O(n) is the set of the terms T^k(n), k >= 0. Put
  I = 1 - H_2(3/5) = 0.0290494..., with H_2 the binary entropy.
  (a) For integers H >= 1, M >= 1, 0 <= p <= M and odd w, at most
  2 + 2^(H-1) p / M odd starts of H bits reach w at the clock p above M.
  (b) For a finite set W of odd integers and 0 <= P <= M, at most
  |W| (P + 1) (2 + 2^(H-2) P / M) odd starts of H bits reach a member of
  W at some clock p <= P above M; so for fixed 0 < tau < 1, with
  M = 2^(floor(tau H)), |W_H| <= 2^(sigma H + o(H)) and P_H = 2^(o(H)),
  their number is at most 2^((min(1, 1 - tau + sigma) + o(1)) H).
  (c) For all real 0 < tau < 1, 0 <= sigma <= 1 and eps > 0 and every
  large H there is a set W of at most 2^(sigma H) odd integers such that
  at least 2^((min(1, 1 - tau + sigma) - eps) H) odd starts x of H bits
  have y_p in W for some p <= 3H with b(y_i) > tau H for every i <= p.
  (d) If 0 < tau < 1, floor(tau H) >= 195 and 16 H <= 2^(floor(tau H)),
  the number of odd starts x of H bits with y_i >= 2^(floor(tau H)) for
  every 0 <= i < 16 H is at most 6300 H^2 2^((1 - I tau) H).
  (e) For tau and H as in (d), M = 2^(floor(tau H)) and every n >= 1,
  the number of odd starts of H bits that reach a member of O(n) at
  some clock above M is at most 6700 H^2 2^((1 - tau/40) H); for R
  integers n_1, ..., n_R, at most 6700 R H^2 2^((1 - tau/40) H) reach a
  member of some O(n_r) above M. Clause (c) uses section 1 of the proof
  of L13523. [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L6000, L13523]
created: 2026-12-01T14:53:05Z
updated: 2026-12-01T18:16:43Z
---

# theory/spine_potential/L13528_starts_above_floor_counts

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13528_starts_above_floor_counts/_proof|_proof]]: Proof of the claim: the setting, the product that encloses the starts
of one target and one clock, the starts that attain the exponent, the
blocks of parities that bound the starts above the floor for 16H odd
terms, the meetings with one orbit, the constants, and what the
argument uses.

[[theory/spine_potential/L13528_starts_above_floor_counts/evidence/_index|evidence/]]: Exact checks for the counts of odd starts above a floor: the constants
in ball arithmetic and in integers, the entropy bound for words with
many odd parities, the bound per target and clock on every odd start
of 10 to 16 bits, the largest counts per target and per orbit on four
whole shells, and the block inequalities on large starts. The
exponents of the claim are asymptotic and cannot be tested.

***

## Statement

`T(x) = x/2` for even x and `(3x + 1)/2` for odd x. For odd x,
`y_0 = x, y_1, ...` are the odd terms of its orbit in order, and
`b(y)` is the bit length of y. An odd start of H bits is an odd x with
`2^(H-1) <= x < 2^H`.

**Floors.** A floor is an integer `M >= 1`. The start x *reaches w at
the clock p above M* when `y_p = w` and `y_i >= M` for every `i < p`.
Nothing is asked of w itself. `O(n)` is the set of the terms of the
orbit of n.

**The constant.** `I = 1 - H_2(3/5) = 0.0290494...`, where `H_2` is the
binary entropy; `I > 1/40`.

**Claim.**

- **(a) One target, one clock.** For integers `H >= 1`, `M >= 1`,
  `0 <= p <= M` and an odd w, at most `2 + 2^(H-1) p / M` odd starts of
  H bits reach w at the clock p above M.
- **(b) A set of targets.** For a finite set W of odd integers and
  `0 <= P <= M`, at most `|W| (P + 1) (2 + 2^(H-2) P / M)` odd starts of
  H bits reach a member of W at some clock `p <= P` above M. So for
  fixed `0 < tau < 1`, with `M = 2^(floor(tau H))`,
  `|W_H| <= 2^(sigma H + o(H))` and `P_H = 2^(o(H))`, their number is at
  most `2^((min(1, 1 - tau + sigma) + o(1)) H)`.
- **(c) The exponent is attained.** For all real `0 < tau < 1`,
  `0 <= sigma <= 1` and `eps > 0` and every large H, there is a set W of
  at most `2^(sigma H)` odd integers such that at least
  `2^((min(1, 1 - tau + sigma) - eps) H)` odd starts x of H bits have
  `y_p` in W for some `p <= 3H`, with `b(y_i) > tau H` for every
  `i <= p`.
- **(d) The starts that stay above the floor.** Let `0 < tau < 1`,
  `floor(tau H) >= 195` and `16 H <= 2^(floor(tau H))`. The number of
  odd starts x of H bits with `y_i >= 2^(floor(tau H))` for every
  `0 <= i < 16 H` is at most `6300 H^2 2^((1 - I tau) H)`.
- **(e) All meetings with one orbit.** For `tau` and H as in (d),
  `M = 2^(floor(tau H))` and every `n >= 1`, the number of odd starts of
  H bits that reach a member of `O(n)` at some clock above M is at most
  `6700 H^2 2^((1 - tau/40) H)`. For R integers `n_1, ..., n_R`, at
  most `6700 R H^2 2^((1 - tau/40) H)` reach a member of some `O(n_r)`
  above M.

At `tau = 1/2` the exponents of (d) and (e) are `0.98547...` and
`79/80`. The proof is on the [proof page](_proof.md).

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The claim counts arrivals and
stretches above a floor. It bounds no count that depends on what an
orbit does after a target, and it excludes no start.

**Dependency roles.**

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), supplies the bijection between residues modulo `2^N` and words of N parities]].
  It is used by its statement, in section 3 of the proof: every word of
  `h - 2` parities is the word of exactly two integers of h bits. L118
  is at tier 0.
- [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the census of one orbit]]:
  among pairwise distinct successive terms, at most `4 * 2^(39k/40)`
  are at most `2^k`. It is used by its statement, in section 4, for
  clause (e) only. It is at tier 0.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 enters through section 1 of its proof]],
  for clause (c) only: outside a power-saving set, an odd start of B
  bits reaches a small odd value in fewer than 3B odd steps, on a path
  of blocks whose single exponents are at most `2 + 2 eta B`. The bound
  on single exponents is read from the proof, not from the displayed
  statement. L13523 is at tier 0, and that section of its proof is
  among those its Lean check of clauses (b) and (d) covers.

**Derived again for this card.** Every clause, from the definitions.

- Clause (a), with its constants: the product, the two values of the
  exponent sum, and the length of the interval.
- Clause (c), from section 1 of the proof of L13523: the first odd term
  under `(tau + eps) H` bits is above `tau H` bits, and the pigeonhole
  over the targets.
- Clause (d): the blocks of `h - 2` parities, the drop of a light
  block, the clock `(31/2) H`, the count of heavy heads and the sum,
  with the constant 6300.
- Clause (e), in the form found by the reading named below: the first
  odd term below the floor lies on the orbit, so L6000 counts it, and
  clause (a) counts the starts behind it.
- By program: the constants; the entropy bound in integers; clause (a)
  on every odd start of 10 to 16 bits at three floors; the largest
  counts per target and per orbit on four whole shells; the block
  inequalities on large starts.

**Read once and not derived again.** Nothing in the claim. The text
from which the claim was derived proved a weaker form of clause (e),
with the saving `(tau/40)/2`, by bounding the rise of an orbit above
its last minimum; that route was read once and is not used here.

**On record.** The statements of clauses (b) to (e), and a first proof
of each, come from work by an outside model on the open step of
L13523. One full adversarial reading of that text was made on
2026-12-01, in a fresh session, charged to assume the argument broken.
It is by the same outside model, `gpt-6.2-astra`, so it is not an
independent reading in the sense of the corpus. It is not a filed
review and gives no tier. The derivation on the proof page is by a
model of another family, Claude Fable 5.2, which wrote none of that
text.

- **Its verdict** was that the counts stand, after two repairs of
  notation in displays that this page does not use.
- **What it added.** The form of clause (e) proved here: extend the
  orbit to the start's first odd term below the floor, which gives the
  saving `tau/40` in place of half of it.
- **Its computations.** On the ten whole shells of 18, 20, 21, 22, 24,
  26, 28, 30, 31 and 32 bits, at the floor `2^(floor(H/2))`,
  1,969,029,120 starts in all: the largest number of starts for one
  target within 3H odd steps, and for one orbit at any clock. The
  evidence here finds its figures again at 18, 20, 21 and 22 bits, and
  a separate run of the same program found them at 24 and 26 bits. The
  [[research/g1_tower/starts_above_floor_l13528/_index|research page]]
  has the table.

**What it says.** Take an odd start of H bits and follow its odd terms
while they stay above `2^(tau H)`. The start is pinned down, up to a
factor `1 + 1/(3M)` per step, by the term it has reached, the number of
steps, and the number of halvings. So few starts share one target:
about `2^((1 - tau) H)`, and that many do. Two consequences follow. A
start that stays above the floor for 16H odd terms must at some new
minimum read a word of parities with too many odd ones, and such words
are rare. And a start that meets a given orbit above the floor then
falls below the floor on that orbit, at one of the few terms the orbit
has there. So one orbit, whatever its length and at every meeting
place, is met above the floor by a power-saving number of starts.

**Relation to the literature.**

- **Clause (d) has a classical ancestor.**
  [[../library/lagarias_1985_generalizations/_index|Theorem D of Lagarias's 1985 survey bounds the density of the integers whose stopping time exceeds k by `2^(-eta k)`]],
  with `eta = 1 - H_2(1/log2 3) = 0.05004...`, by counting the words of
  k parities with more than `k / log2 3` odd ones; its Theorem F gives
  `c x^(1 - eta)` for the integers below x with no finite stopping
  time. Display (3.15) of
  [[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate and Lagarias's first paper on density bounds]]
  states the exponent `0.94995` for the integers below x with no term
  under `x^(1 - delta)` in `log2 x` steps, as `delta -> 0`. Clause (d)
  is the same count of words with the floor lowered from the start to
  `2^(tau H)` and the horizon fixed at 16H odd terms. What it adds is
  the restart at each new minimum and the count, by clause (a), of the
  starts behind a minimum. Its constant I is smaller than `eta` because
  of the fixed horizon; the proof page says how the two are related.
  Near `tau = 1` the cited exponents are better than that of (d). The
  library card of the first paper extracts Theorem 1.2 only; the display
  was read in section 3 of the held text.
- **Clauses (a) to (c) and (e).** No published bound of this kind was
  found. The same paper of Applegate and Lagarias sets up, in its
  section 3, a bound for the starts that hit one target from trees of
  bounded depth, and does not reach the range it needs.
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov and Lagarias give a lower bound `x^0.84` for the predecessors of one target]],
  not uniform in the target and with no floor.

**Relation to the corpus.**

- **The counting step is in the proof of L13523.** Section 1 of that
  proof bounds the starts behind a first failed block by the same
  interval, and
  [[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527 uses it again]].
  [[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10, clause (b), has the product]].
  New here: the statement for one target and for a set of targets, with
  constants, and that the exponent is attained.
- **Other censuses of one orbit.**
  [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950 gives the exponent `20/21`, and every exponent above `H_2(1/log2 3)`]],
  in place of the `39/40` of L6000. Clause (e) is stated with L6000. No
  claim of the corpus counts the starts that meet one orbit.
- [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 lowers the exponent of clause (d) at the half floor]],
  from `0.98547...` to `0.97518` with one window and a tuned
  threshold, and to `0.9739` with a second window and a constant that
  is not effective. Its clause (d) bounds the terms of one orbit below
  X by `C X^0.94932`; with it in place of L6000, and its clause (c) in
  place of clause (d) here, the proof of clause (e) gives the exponent
  `0.97466...` at the half floor, in place of `79/80`. That
  consequence is not stated as a clause.
- **No power saving with an explicit exponent** was on file for the
  starts that stay high: section 1 of the proof of L13523, and
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|clause (c) of L13524]],
  give savings that are not explicit.
- [[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 uses clause (d)]]
  for the upper bound of its count, and
  [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530 is the open statement on that count]].

**What must not be concluded.**

- **Nothing about L527.** The claim has no hypothesis and no
  consequence for an orbit. It closes two ways of producing many
  starts with a long stretch above a floor: through one target, and
  along one orbit.
- **The exponents of (d) and (e) are not sharp.** They are what the
  argument gives at one choice of threshold and with L6000.
- **Clause (c) is about arrivals.** The starts it produces reach their
  target; nothing is said of their orbits after it.
- **A bound on a number of starts excludes no start.**
- **Nothing for other maps.** The product has the factor
  `1 + 1/(3y)` of the map with `3x + 1`.

**How to verify.** Read the [proof page](_proof.md), with section 1 of
the proof page of L13523 for clause (c). Then rerun the evidence from
the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L13528_starts_above_floor_counts/evidence/main.py

## Roadmap

To raise the standing: an independent review of sections 2 to 4 of the
proof page. To sharpen it: the threshold of section 3 at a longer
horizon, and L12950 in place of L6000 in section 4; at the half floor
L13531 does both and more. To use it: see
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]].
