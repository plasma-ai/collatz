---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge
desc: |
  Route: the word trichotomy (eventually-all-ones / score-unbounded /
  score-bounded) and the free discharge of TIF* off the first two
  strata -- the score-unbounded corollary of the pd ladder's realizer
  bound plus the -1-ray argument -- so TIF* is equivalent to its
  restriction to score-bounded words, where the pd machinery is
  total. Names the kernel-vs-prose H1 convention seam, whose note
  L601's card carries. Posed sub-problem: mint the corollary and
  trichotomy. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-31T05:00:00Z
updated: 2026-10-07T21:03:37Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/evidence/_index|evidence/]]: Exit-determining runner for the pd-free stratum discharge: two staged
exact probes (the realizer certificate at 164,864 bounded orbit
points with a one-bit tightening mutation; the doubling-ray empty-pd
witnesses over three schedules with a linear-schedule control),
decisive content fields re-asserted from the parsed payloads. Exit 0 =
green.

***

**Route, tier 0 (author-recorded; lead language throughout).**
Conventions as on [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]
(tier 0, read live): `T(x) = (3x+1)/2` at odd `x`, `x/2` at even; for a
parity word `w`, `v_k` is the run length starting at position `k` (for a
realized orbit the run law gives `v_k = v_2(x_k+1)`); the positional
score is `A_k = 3v_k − 2k`. The realizer bound is LEMMA 1 (bounded
score; pd times recur) of
[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/_index|pd_ladder_and_h1_reach]]
(tier 0, own-chain; its constant `2 − 3log₂(3/2)` equals `5 − 3log₂3`):
`A_k ≤ 3log₂(M+1) − (5 − 3log₂3)k` for any realizer `M ≥ 1`.

## The corollary (candidate)

> **Score-unbounded exclusion.** If `A_k` is unbounded above (all run
> depths finite), then no `M ∈ Z_{≥1}` realizes `w`.

*Argument (three lines).* A realizer `M ≥ 1` gives, for every `k`,
`A_k ≤ 3log₂(M+1) − (5 − 3log₂3)k ≤ 3log₂(M+1)` — a finite constant,
contradicting `sup_k A_k = +∞`. The exact-integer certificate form is
`2^{v_k+k} ≤ (M+1)3^k`, whence `M ≥ 2^{(sup_k A_k)/3} − 1`: an enemy
word's score peak prices its seed (a cheap positional census
pre-filter). `M = 0` realizes only the all-even word (`A_k = −2k`), so
with L601's proposition (finite binary support of `ν(w)` would produce a
nonnegative integer realizer) every score-unbounded word has `ν(w)` with
infinitely many nonzero binary digits — TIF*'s conclusion, with no DIV*
or H1 hypothesis consumed.

## The trichotomy (candidate)

Every parity word is exactly one of:

1. **eventually all-ones** (`runDepth = ⊤` on a tail): unrealizable in
   `Z_{≥0}` — the unique all-ones point of `Z_2` is `−1`, and `T^K` of a
   nonnegative integer is never `−1` — so TIF*'s conclusion is free;
2. **score-unbounded** (all depths finite, `sup A_k = +∞`): suffix
   maxima are never attained, the word-level pd set is empty, and the
   corollary discharges TIF*;
3. **score-bounded** (all depths finite, `sup A_k < +∞`): on every tail
   the integer-valued score attains its supremum, so pd times recur
   beyond every index, the pd predicate is total, and both readings of
   H1 coincide. All realizable words live here, by the realizer bound.

Consequently TIF* is equivalent to its restriction to stratum 3, and
every pd-anchored instrument on this shell becomes class-complete once
the free strata are minted. For single-zero geometric schedules with
run-growth ratio `θ`, stratum 2 is exactly `θ > 5/3` — the enemy's
living room is sub-`(5/3)^i` run growth, and the critical ray `θ = 5/3`
walks the fence.

## The convention seam (for the L601 pen)

The kernel's `WordH1` (the eventual-forall form over a total,
subtraction-free `WordIsPd`) is vacuously true on every word whose pd
set is empty past some index — so the formal TIF* class contains the
entire pd-free stratum, while the prose record (the pd ladder's
"well-defined when attained" framing and the integer-side "(an attained
max)") reads the other way. The doubling ray `1^d 0 1^{2d} 0 1^{4d}…` is
the exhibit: word-level pd set empty (probed with per-position
later-dominance witnesses), H1 vacuous under the kernel reading, outside
H1 under the prose reading — and under either reading it is not an
uncovered enemy, because the corollary discharges it (realizer floors
grow like `(4/3)^{d·2^i}`). The repair the route set is one paragraph
on L601 stating the vacuity convention, plus the corollary minted as the
discharging claim; the `⊤`-corner semantics of the kernel form already
carry an exact machine check (the runner's staged ray probe includes the
kernel-reading record; a Lean artifact proving the `WithTop` corner and
the all-ones case accompanied the probe run).

The paragraph is on L601's card: its "Convention on pd-free words"
adopts the implication-form reading deliberately and
cites the kernel theorem `Collatz.L601.tifStar_iff_recurrent` that the
two readings define the same TIF\*; and the pd-free discharge is carried,
by pd recurrence rather than by this corollary, on the
[[research/g1_tower/tape_infinitude_form_l601/leads/convention_inertness/_index|convention_inertness]]
lead (tier 0, candidate proof): no eventually-pd-free word is realized.
(Disclosure, 2026-10-07: this page earlier listed the L601 paragraph as
owed.)

## Posed sub-problem

Mint the corollary and the trichotomy as claims (finite counting plus
one integer inequality — kernel-friendly; the attainment argument for
stratum 3 is elementary); the vacuity-convention paragraph is on
L601's card. What the landing gives: lane 4's live enemy class shrinks to
the score-bounded stratum, where the pd ladder, the density floor, and
the clearance demand laws operate with total machinery, and no assembled
TIF* proof can silently omit the pd-free stratum.

## Lens

The `+1` enters at `x_k + 1`: the odd-branch identity
`T(x) + 1 = 3(x+1)/2` is simultaneously the run law's address and the
contraction; the pinch is 2-adic depth demanded (`2^{v_k} | x_k + 1`)
against the archimedean cap `x_k + 1 ≤ (M+1)(3/2)^k`. The instrument
consumes realized integrality, so it is ghost-separating by design
([[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]], tier 1 read live). Conclusions are
divergence-side non-realizability; the `3x−1` analog rides `x − 1`
identically, and no cycles-side claim is made.

## Assessment

The trichotomy and the score-unbounded corollary discharge TIF\* on the
first two strata for free, narrowing lane 4's live enemy class to the
score-bounded stratum where the pd machinery is total; the staged
probes are exact and exit-determining. The route's Lean-shaped
statement (the corollary and the trichotomy; L601's
vacuity-convention paragraph is on its card) is a mint candidate
awaiting a claim-id allocation.
