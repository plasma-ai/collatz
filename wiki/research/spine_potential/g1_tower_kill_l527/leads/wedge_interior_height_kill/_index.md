---
name: research/spine_potential/g1_tower_kill_l527/leads/wedge_interior_height_kill
desc: |
  The block-height CRITERION's H-convergence form, read through
  Stolz-Cesaro on geometric-type interior schedules, closes THEOREM
  R2's conjectured wedge-wide kill on the kill side of the whole open
  wedge interior (nu not in Q, strictly stronger than R2's predicate)
  and discharges obligation (ii) by the display
  delta - deltahat = log2(1+S_t) + O(1) plus the corridor's
  deposit-sum domination. Obligation (i), the interior pd inventory,
  alone remains. Tier-0 composition; attained limits only.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T22:32:36Z
updated: 2026-10-07T20:55:06Z
---

# research/spine_potential/g1_tower_kill_l527/leads/wedge_interior_height_kill

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/wedge_interior_height_kill/evidence/_index|evidence/]]: Exact audit of the wedge-interior block-height kill and the
delta-deltahat control: integer certificates that the three tested
(R, beta) cells lie strictly inside the open wedge with R < 5/3 (the
cells THEOREM R2 names unreachable by the corridor's parametrization)
with a sub-critical control, plus per-cell all-tail certificates on
12-block schedules — integers and fractions.Fraction only, exit 0 =
green.

***

**Status: open lead — a tier-0 composition of tier-0 candidate objects: the
block-height CRITERION with its H-convergence generalization
([[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]],
candidate proof), THEOREM R2's partition
([[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]],
candidate proof, own chain), and the corridor obstruction record
([[research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor/_index|wide_gap_ratio_corridor]],
candidate disproof; that lead is dead as a blind-spot claim — what is
consumed is its displayed sign analysis and its deposit-sum display, both
candidate proofs).
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E) (tier 1)
enters only on the class-membership side, not the kill. Covers
geometric-type schedules with attained limits only — irregular interior
schedules, where `d_i/A_i` has no positive lower limit, remain outside,
exactly the corridor page's stated boundary. Nothing here closes L527.**
Runnable check: [evidence/main.py](evidence/main.py) — Python integers and
`Fraction` on every claim-bearing decision, no third-party imports, a
sub-critical sign control included.

## The two fronts and the wound

THEOREM R2 clause 3
([[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]]
— the front owning the wedge partition) proves its kill on exactly two
cells of the wedge
`{R + β > log₂3} ∩ {3R − 5 − 2β < 0} ∩ {β < log₂3 − 1}`: the corridor's
`R > 5/3` slice (the δ̂ channel) and the `β = 0` endpoint edge `w**` (the
exact-δ channel), and marks the WEDGE-WIDE kill CONJECTURED, pending
(i) the general interior pd inventory and (ii) a `δ − δ̂` control on
interior schedules. The pinning to two cells reads
[[research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor/_index|wide_gap_ratio_corridor]]
as an `R > 5/3` family fact — that page's parametrization is
`R ∈ (5/3, ~1.767)` — and `w**` as the `β = 0` edge. But the criterion's
firing condition never needed `R > 5/3`: the corridor page derived the
general sign `R + β − log₂3` and only exercised it above `5/3`. This page
files the reading that closes the kill side on the entire open wedge
interior with no channel transfer, and the display that discharges (ii).
Obligation (i) alone remains.

## The interior kill

Notation as on
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]'s
criterion: `A_j = Σ_{h<j}d_h`, `G_j = Σ_{h<j}g_h`, `r_j = A_j + G_j`,
`e_j = r_j + d_j`, `E_j = 2^{r_j}3^{−A_j}`, `H_J = 1 + Σ_{j=1}^J E_j`,
`Φ_J = 2^{e_J}/(3^{A_J}H_J)`, and the divergence surplus
`Δ_J = A_J log₂3 − r_J`.

> **COMPOSITION (tier-0 candidate; every consumed object at its recorded
> rung).** Let `1^{d_i}0^{g_i}` be a geometric-type schedule with attained
> limits `d_{i+1}/d_i → R`, `g_i/d_i → β`, and `(R, β)` in the open region
> `{R + β > log₂3} ∩ {β < log₂3 − 1}`. Then `ν(w) ∉ Q`. In particular the
> ENTIRE open wedge interior of THEOREM R2 clause 3 is dead ground for
> integer realization — the wedge's second face `3R − 5 − 2β < 0` is not
> consumed by the kill — including the `R < 5/3`, `β > 0` cells the
> corridor's parametrization cannot reach.

*Derivation (Stolz–Cesàro, riding the CRITERION at its tier-0 candidate
rung).* First, `H_∞ < ∞`. The two faces give `R > 1`, so `A_j` grows
geometrically and Stolz–Cesàro applies: `d_j/A_j → R − 1` and
`G_j/A_j → β`, hence `Δ_j/A_j = log₂3 − 1 − G_j/A_j → log₂3 − 1 − β > 0`
on the third face. So `Δ_j → ∞` at speed linear in `A_j` and
`Σ_j 2^{−Δ_j} < ∞` — exactly the H-convergence form of the criterion's
firing hypothesis (`H_J` converges as soon as `Σ 2^{−Δ_j} < ∞`, the form
that strictly generalizes the bounded-gap corollary), which nowhere
mentions `R > 5/3`.

Second, `Φ` fires. `log₂Φ_J = e_J − A_J log₂3 − log₂H_J` with
`e_J/A_J = 1 + G_J/A_J + d_J/A_J → R + β`, so
`log₂Φ_J/A_J → R + β − log₂3 > 0` on the first face: `Φ_J → ∞`
exponentially, and the CRITERION (`sup_J Φ_J = ∞ ⟹ ν(v) ∉ Q`) concludes.
∎

**Why this slots into R2 without a channel transfer.** The conclusion
`ν ∉ Q` strictly contains R2's kill predicate `ν ∉ Z_{≥0}`, and R2's own
partition already accepts a block-height/δ̂-channel kill as one of its two
proved cells (the corridor slice) — the instrument's sign
`R + β − log₂3` is the `−δ̂` slope in R2's coordinates. The composition
extends that accepted instrument to the interior by reading the corridor
page's displayed sign analysis on the ground its parametrization skipped;
no transfer between the δ and δ̂ channels is invoked anywhere in the
kill. The `δ − δ̂` control below is discharged separately because R2
names it as its own obligation, not because the kill needs it.

## Obligation (ii) discharged: the `δ − δ̂` display

> **DISPLAY (proved here; displayed on no prior page).** For any word and
> any all-one window `[t, t+L)`, with `Λ_t = 3^{O_t} + C_t` (the N1 scalar
> of
> [[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]])
> and `S_t = Σ_{j<t, w_j=1} 2^j3^{−(O_j+1)}`:
>
>     C_t 3^{−O_t} = S_t ,   hence   Λ_t = 3^{O_t}(1 + S_t)   and
>     δ(t,L) − δ̂(t,L) = ⌊log₂Λ_t⌋ − ⌊O_t log₂3⌋
>                      ∈ { ⌊log₂(1+S_t)⌋ , ⌊log₂(1+S_t)⌋ + 1 } ,
>
> i.e. `δ − δ̂ = log₂(1+S_t) + O(1)` with the `O(1)` at most one bit.

*Proof.* The carry recurrence `C_{n+1} = 3^{w_n}C_n + w_n2^n` unrolls to
`C_n = Σ_{j<n, w_j=1} 3^{O_n−O_j−1}2^j`; dividing by `3^{O_n}` is the
first identity. Then `log₂Λ_t = O_t log₂3 + log₂(1+S_t)`, and
`⌊x+y⌋ ∈ {⌊x⌋+⌊y⌋, ⌊x⌋+⌊y⌋+1}`. ∎ Equivalently: the bridge page's height
ratio `x̂_t = Λ_t/2^t` equals `P_t(1+S_t)` — the virtual-LOCK object of
the surplus and corridor pages — so the display is the two fronts'
recorded definitions meeting, not new machinery. It is a one-line
composition, but no page displays it, and COROLLARY N1′'s two-channel
repair turns on it; it is therefore filed as its own display.

**Calibration against N1′'s own exhibit.** On the strict past
`0^{t−8}1^7 0` with maximal window `1^2`, `O_t = 7` and
`C_t = 2059·2^{t−8}`, so `log₂(1+S_t) = t − 8 + log₂(2059/2187 + 2^{8−t})`
and the bracket yields `δ − δ̂ = t − 8` — exactly the opposite-sign
exhibit's unbounded gap (`δ = 1`, `δ̂ = 9 − t`; driver leg C reproduces
the pair at `t = 12, 20, 40, 80`). The display does not shrink the
channel separation — it prices it: the gap IS the carry sum, so bounding
`δ − δ̂` is exactly bounding `log₂(1+S_t)`.

**The discharge on the interior.** The analytic domination

    1 + S_{r_i} < 1 + Σ_{h<i}E_h ≤ 2H_i

is proved on
[[research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor/_index|wide_gap_ratio_corridor]]
— the display that the `+1` deposits of block `h` sum to
`E_h(1 − (2/3)^{d_h})` — and is cited from there, not re-derived
(the surplus page's self-audit records only the empirical 540-block
bracket `[0.0198, 1.479]`). Combined with `H_i ≤ H_∞ < ∞` from the
composition's first paragraph, every run-start window of a geometric-type
interior schedule has

    δ − δ̂ ≤ log₂(2H_∞) + 1 = O(1) ,

with the constant explicit in `H_∞`. This is precisely the "explicit
hypothesis bounding `δ − δ̂`" that COROLLARY N1′ demands before any
transfer between its two channels, extending its recorded
single-zero-schedule `O(1)` case to the whole interior — for `β > 0` the
envelope alone is lossy by the zero count and the carry sum is required,
and the deposit-sum domination is exactly the required carry-sum bound.

## Scope, and what remains of the wedge conjecture

- **Kill side only, open wedge only.** The composition closes R2's
  conjectured kill on the OPEN wedge interior under attained limits;
  the boundary faces are excluded, and irregular interior schedules
  (no positive lower limit of `d_i/A_i`) remain outside — the corridor
  page's stated boundary, inherited verbatim.
- **Obligation (i) remains open.** The general interior pd inventory —
  the class-meeting side, H1-membership — stands exactly as R2 states
  it; nothing here asserts it. DIV\* membership is free on the interior
  (`Δ_J → ∞`), so (i) is the single remaining gap between this kill and
  the wedge-wide statement R2 conjectures. In passing: the corridor
  page's own pd-score argument (`3d_{i+1} ≤ 5d_i + 2g_i`, asymptotically
  the wedge's second face `3R − 5 − 2β < 0`) suggests (i) may carry by
  the same attained-limit extension — a separate follow-up, not part of
  this composition.
- **Currency.** The composition is a Liouville/mantissa-floor argument —
  integrality currency throughout — and covers only the wedge. The
  sub-critical complement `{R + β < log₂3}` stays provably out of reach
  of this entire instrument family: the bridge page's vacuity ruling
  N1(3) and its what-remains geography are untouched, with `w*` and
  every rent-compatible schedule outside everything filed here.
- **Owed repair, flagged for the corridor record (owner's action, not
  edited here).** The interior kill falsifies
  [[research/spine_potential/g1_tower_kill_l527/leads/wide_gap_ratio_corridor/_index|wide_gap_ratio_corridor]]'s
  Boundary line listing "geometric depth growth beyond `5/3`" as a
  required ingredient: the instrument fires on `R < 5/3` interior cells.
  The ingredients actually consumed are the two faces `R + β > log₂3`
  and `β < log₂3 − 1` plus attained limits and the prior-sum index; that
  page's reopening grammar owes the correction.

## Machine verification

`python3 evidence/main.py` (exit 0 = green; a few seconds; writes
`evidence/output/wedge_interior_report.json`) — four legs, Python
integers and `Fraction` only:

- **Wedge membership.** Integer certificates (`2^33 > 3^20`,
  `2^21 < 3^20`, and cellwise analogs) that the three tested cells
  `(R, β) = (8/5, 1/20), (8/5, 1/10), (8/5, 1/4)` sit strictly inside
  the open wedge with `R < 5/3` — cells R2's reading places beyond the
  corridor's parametrization — and that the `(3/2, 0)` control is
  sub-critical (`2^3 < 3^2`).
- **The kill.** On schedules `d_{i+1} = ⌈Rd_i⌉`, `g_i = ⌈βd_i⌉`,
  `d_0 = 40`, blocks 0–11: an all-tail decay certificate
  (`2^207 < 3^160` anchored, `2^5 < 3^4` per unit depth) making the `H`
  partial sums Cauchy with tail `≤ 2E_{J+1}`; exact clearance
  `2^{e_J} > 3^{A_J}H_J` at every block, with floor-log₂ `Φ` margins
  strictly increasing at strictly increasing increments —
  `40 → 816`, `40 → 1404`, `40 → 3167` over 11 blocks; the realization
  layer `(1 + S_{r_J}) ≤ 2H_J` and the corridor's deposit-sum domination
  `S_{r_J} ≤ Σ_{h<J}E_h`, exact at every block.
- **Obligation (ii).** The display's floor identity at every run-start
  window, with `δ − δ̂ ≤ ⌊log₂(2H_∞)⌋ + 1 = 2` and maximum observed `1`
  on all three cells; the N1′ exhibit rows `(δ, δ̂) = (1, 9 − t)` with
  gap exactly `t − 8` at `t = 12, 20, 40, 80`.
- **Sign control.** The `(3/2, 0)` margins fall monotonically
  `40 → −541` — the audit distinguishes the analytic sign of
  `R + β − log₂3` rather than asserting growth for every input.
