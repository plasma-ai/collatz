---
name: research/spine_potential/g1_tower_kill_l527/leads/gap_financed_subkappa_exclusion
desc: |
  Closed (refuted): kept for its obstruction; no gap-financed H1 word sits
  below the kappa complexity slope -- unbounded zero-gaps beside H1's
  unbounded one-runs force p_w(K) >= 2K exactly (two-sided boundary
  factors), so the would-be sub-kappa witness class of long-gap
  constructions is empty and the unbounded-gap face of the multi-zero floor
  question has floor at least 2, above the 19/10 single-zero floor. Reopens
  only for shapes without two-sided long boundaries (bounded gaps, or long
  gaps beside only short runs), which are a different idea. Tier 0.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T03:40:00Z
updated: 2026-10-07T21:10:27Z
---

# research/spine_potential/g1_tower_kill_l527/leads/gap_financed_subkappa_exclusion

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Dead lead (tier 0); the obstruction is the record.** The proposal:
gap-financed `DIV* ∧ H1` words — long zero gaps of length
`≈ (3/5)·`run-mass beside the growing runs — with
`liminf p_w(K)/K → 8/5`, strictly below the `κ` slope, which would
have answered the multi-zero floor question of
[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|positional_height_complexity_fence]]
in the negative and exhibited an inhabited sub-κ stratum of
`DIV* ∧ H1`.

**The obstruction (exact, shape-level).** Any word in which, for every
`K`, some `0`-run of length `≥ K` meets a `1`-run of length `≥ K` at a
`0→1` boundary and some `1`-run of length `≥ K` meets a `0`-run of
length `≥ K` at a `1→0` boundary — and every gap-financed H1 word is
one: H1's TENDING depths force unbounded 1-runs, and gap financing
places zero gaps of length `≈ (3/5)·`run-mass between consecutive
growing runs — has, at every `K`, all `K + 1` factors `0^a 1^{K−a}`
(from such a `0→1` boundary) and all `K + 1` factors `1^a 0^{K−a}`
(from such a `1→0` boundary), whose union has exactly `2K` distinct
length-`K` words. Unbounded runs of each letter alone do not suffice:
long 0-runs that border only short 1-runs need not carry these
factors. Hence `p_w(K) ≥ 2K` at every `K`:
`liminf p_w(K)/K ≥ 2`, incompatible with `8/5` and with any sub-κ
target (`2 > 19/10`). Machine face: exact factor counts `256`, `512`,
`1024` at `K = 128, 256, 512` on the boundary families. Finite-prefix
slope measurements below 2 on such constructions are horizon
truncations that miss later long transitions, never the infinite
subword complexity.

**The positive reading.** On the unbounded-gap face — words whose
unbounded zero gaps border unboundedly long runs, as gap financing
places them — the H1 complexity floor is at least `2`, above the
single-zero `19/10` floor, so the multi-zero floor question
concentrates on bounded-gap shapes and on unbounded gaps that border
only short runs.

**Reopen condition.** Only multi-zero shapes where the two-sided
boundary argument does not apply — bounded gaps, or long gaps that
border only short runs. Those are not gap-financed, so they reopen a
different lead, never this one.
