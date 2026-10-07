---
name: research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor
desc: |
  Closed (refuted): the geometric wide-gap ratio corridor: an advertised DIV*^H1 blind spot
  that does not exist (candidate disproof, two agreeing
  derivations): the survey conflated the prior and current-plus-prior
  depth-sum normalizations; corrected, d_i/A_i -> R-1, so both the
  block-height instrument and the virtual LOCK fire — no fixed m realizes
  these words. The family is DIV* and H1, so what dies is the
  claimed silence, not the class. Does NOT exclude irregular nongeometric
  schedules.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T11:35:00Z
updated: 2026-10-07T22:34:53Z
---

# research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor/evidence/_index|evidence/]]: Exact stdlib-only driver for the geometric wide-gap corridor kill.
wide_gap_driver.py runs four corridor schedules and the (3/2, 0)
below-threshold sign control, computing floor-log2 of the block-height
quotient and the virtual-lock quotient exactly at every sampled block;
the corridor points rise while the control falls — the driver
distinguishes the analytic sign of R + beta - log2(3). Takes its
output-report path as argument; exit-determining in the content sense.

***

**Lead, tier 0 (author-recorded), status dead.** Rung: *Candidate disproof* of
the advertised geometric blind-spot claim. The obstruction below is a theorem
about block schedules, not a prose judgment. On 2026-10-07 the displayed
definition of `H_i` was corrected to `Σ_{j≤i}E_j`, the convention the table
and the retained driver use (it had read `1 + Σ_{j≤i}E_j`, which counts
`E_0 = 1` twice); the asymptotics are unchanged. On the same date the
Boundary was corrected: it had listed geometric depth growth beyond `5/3`
as a required ingredient, but the sign analysis never uses `R > 5/3`.

## The advertised claim, and the index error that produced it

The survey row asserted that geometric schedules `1^{d_i}0^{g_i}` with
`d_{i+1}/d_i → R ∈ (5/3, ~1.767)` and gap fraction `g_i/d_i → β` in a stated band
are DIV*∧H1 enemies invisible to every recorded instrument, with a worked check
at `(R,β) = (1.7, 0.1)` reporting block height silent and virtual LOCK silent.

That verdict came from normalizing the current depth by the current-**plus**-prior
depth sum. The carrying card's index is the **prior** sum `A_i = Σ_{h<i}d_h`, for
which `d_i ~ cR^i` gives `A_i ~ cR^i/(R−1)` and therefore

    d_i/A_i → R − 1,        not  (R−1)/R.

The two normalizations differ by the factor `R`, and the corrected one reverses
the sign of the conclusion.

## The obstruction

With `G_i = Σ_{h<i}g_h`, `r_i = A_i + G_i`, `P_i = 3^{A_i}/2^{r_i}`,
`E_i = P_i^{−1}`, `H_i = Σ_{j≤i}E_j` (so `H_0 = E_0 = 1`), and the
block-height quotient `Φ_i = 2^{r_i+d_i}/(3^{A_i}H_i) = 2^{d_i}/(P_iH_i)`:

`log₂P_i/A_i = log₂3 − 1 − G_i/A_i → log₂3 − 1 − β > 0` on the DIV* side
`β < log₂3 − 1`, so `E_i` decays geometrically, `ΣE_i` converges and
`log₂H_i/A_i → 0`. Therefore

    log₂Φ_i / A_i  →  R + β − log₂3,

which is **positive** throughout `R > 5/3`, `β ≥ 0`, since `log₂3 < 5/3 ⟺ 3³ < 2⁵`.
So `Φ_i → ∞` and block height fires on every such schedule.

The realization layer fires with it. The `+1` deposits of block `h` sum to
`E_h(1 − (2/3)^{d_h})`, so `S_{r_i} = Σ_{j<r_i, w_j=1} 2^j/3^{O_j+1}` obeys
`1 + S_{r_i} ≤ 1 + Σ_{h<i}E_h ≤ 1 + H_i ≤ 2H_i` (using `H_i ≥ E_0 = 1`),
giving
`x̂_{r_i} = P_i(1+S_{r_i}) ≤ 2P_iH_i` and hence

    2^{d_i}/x̂_{r_i} ≥ Φ_i/2 → ∞.

Since an integer realizer must satisfy `m ≥ (2^{d_i}−1)/x̂_{r_i}` at every run
start, no fixed `m` realizes one of these words.

## H1 and DIV* are not the failed premises

With `b_i = 3d_i − 2r_i`, `b_{i+1} ≤ b_i ⟺ 3d_{i+1} ≤ 5d_i + 2g_i`. Interior
scores fall by exactly 5 per step, so a pd position `p` steps into run `i` needs
`5p ≤ D_i := b_i − b_{i+1}`, leaving remaining depth `≥ (3d_{i+1} − 2g_i)/5`; and
zeros in gap `i` are eclipsed by the next start whenever `3d_{i+1} > 2g_i`. Both
lower bounds tend to infinity in the advertised range, so the family really is
H1; `log₂P_i/A_i > 0` gives DIV* along the whole word. **What dies is the claimed
instrument silence, not the class.**

For the primary schedule this is an all-tail integer certificate rather than an
extrapolation: if `d ≥ 100`, `d′ = ⌊17d/10⌋`, `g = ⌊d/10⌋`, then
`3d′ ≤ 51d/10 ≤ 5d + 2g` (the second inequality already for `d ≥ 20`) and
`3d′ − 2g ≥ 49d/10 − 3 → ∞`.

## Exact calibration and the sign mutation

On `d₀ = 100`, `d_{i+1} = ⌊17d_i/10⌋`, `g_i = ⌊d_i/10⌋` the floor logarithms rise

| block | 0 | 1 | 2 | 4 | 8 | 11 |
|---|---|---|---|---|---|---|
| `⌊log₂Φ_i⌋` | 100 | 121 | 158 | 323 | 2201 | 10560 |
| `⌊log₂(2^{d_i}/x̂_{r_i})⌋` | 100 | 120 | 157 | 322 | 2200 | 10559 |

and three further corridor points rise likewise, while a below-threshold
`(R,β) = (3/2,0)` control **falls** by 4,150 between blocks 4 and 11 — the
instrument distinguishes the analytic sign in `R + β − log₂3` rather than
asserting growth for every input.

The kill was derived independently twice — once at the survey's own
re-grade (14 blocks, closed-form block advance) and once from the carrying
card's index directly (12 blocks, the actual word built from the cylinder
recursion, plus the all-tail integer certificate above) — and the tables
agree exactly where they overlap (121/120 at block 1 through
10,560/10,559 at block 11). The two derivations are mutually confirming;
only the 12-block driver is retained under `evidence/`.

The surplus instrument dies with the others: with `Q_i = 5d_i − 3A_i`, the
recurrence along the primary schedule diverges, giving the certified lower
bound `5(d − Δ) > 141,416` by block 13 — no fixed seed constant satisfies
the surveyed surplus inequality either. This surplus bound is not
reproduced by the retained driver, which leaves the surplus instrument
unadjudicated.

## What the death buys

The pd-cone calibration inventory extends past gap-1 words with a signed
verdict: on geometric wide-gap ground the existing instruments (block
height; virtual LOCK; surplus) are NOT blind — the gap-1 conflation in the
staircase spec suggested blindness that is not real. The consuming route
([[research/spine_potential/g1_tower_kill_l527/routes/countable_family_exclusion_map/_index|countable_family_exclusion_map]])
carries no calibration inventory or exit-law kill battery as filed, so the
correction is recorded here, so that the enemy family is never re-derived
from the conflated cone.

## Boundary

A successor enemy must abandon at least one ingredient used above: attained
geometric limits `d_{i+1}/d_i → R > 1` and `g_i/d_i → β`, the face
`R + β > log₂3`, DIV* (`β < log₂3 − 1`, which bounds `H_i`), or the prior-sum
carrying index. The bound `R > 5/3` is the survey's parametrization, not an
ingredient: the sign `R + β − log₂3` fires on `R < 5/3` cells of that region
too, as
[[research/spine_potential/g1_tower_kill_l527/leads/wedge_interior_height_kill/_index|wedge_interior_height_kill]]
records. Irregular schedules for which `d_i/A_i` has no positive lower limit
are **not** covered. Reopening condition: exhibit a schedule violating one of
those four.
