---
name: research/spine_potential/g1_tower_kill_l527/routes/chain_discharge_theorem
desc: |
  Candidate theorem with a complete repaired chain argument (tier 0,
  refutation-first audited): H_K and not-DIV* force the virtual LOCK
  to fire, hence nu(w) is not a nonnegative integer positionally —
  an elementary effective discharge of the not-DIV* cell with exact
  chain exponent (5 − 3 log2 3)/3. Four boundary repairs folded,
  constant doubled. Strategic scope: the discharged cell is already
  removable by finite-support localization; the DIV* cell is
  untouched.
tags: []
sources: []
status: open
created: 2026-07-31T11:30:00Z
updated: 2026-10-07T20:55:06Z
---

# research/spine_potential/g1_tower_kill_l527/routes/chain_discharge_theorem

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded; the repaired
argument has survived one independent fresh-context verification — a full
rebuild from the entries alone reproduced the statement, exponent, and case
split; all four boundary repairs held; no fifth repair needed; new
adversarial schedules targeting the constant from below (minimal-violation
margins, seed-1 launch, 160-zero dives, under-threshold mixed clusters)
plus 2,983 fuzz chains found no case-split escapee). These checks do not
strengthen the recorded standing. Posed as a corollary beside
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]'s
virtual LOCK criterion.**

## The candidate theorem

> H_K ∧ ¬DIV* ⟹ the virtual LOCK fires: `sup_k 2^{d(k)}/xhat_k = ∞` with
> `xhat` the virtual seed-1 orbit ⟹ `nu(w) ∉ Z_{>=0}` positionally.

An elementary, effective discharge: the DIV*-drop on the tape-infinitude
form is free on this cell, with explicit constant — the repaired chain
exponent is `(5 − 3·log2 3)/3` (twice the first-recorded `(5 − 3·log2 3)/6`,
which remains valid as the weaker exponent via `3^3 < 2^5`).

**Boundary repairs the audit found and the statement now carries:**

1. If `B = liminf xhat = 0`, returns `xhat_t <= 2B` cannot be selected;
   selecting any fixed `C > B` (e.g. `B + 1`) restores the argument.
2. A chain can jump over the threshold `ell = V`; take its first point with
   `ell >= V`.
3. The naked virtual-LOCK statement is false on `w = 0^∞` (`nu = 0`,
   `d = 0`, `xhat_k = 2^{−k}`); H_K excludes `nu = 0`, and the repaired
   argument handles the boundary explicitly.
4. With a positive realizer `M`: `xhat_k >= 1/M`, hence
   `2^{d(k)}/xhat_k <= 2M`; selected depths tend to infinity, so the correct
   `(2^d − 1)/xhat` LOCK quotient also diverges.

## Evidence (machine-checked, exact rational arithmetic)

No script for these checks, nor for the rate-law launches below, and no
record of the fresh-context verification is retained beside this page;
the figures are author-recorded.

- Guarded adversarial schedules tuned against the constant (run ratio just
  under 2.057; returns far from pd anchors; a mixed cascade with up to three
  strict violation jumps): thirteen guarded chains total, return-to-pd
  elapsed time up to 1,462 steps, terminal pd depth up to 1,279, terminal
  LOCK floor-logarithm up to 1,978 with minimum 26 over all chains; every
  strict chain step, telescoped 2/3 slope, `(xhat + 1)` clock inequality,
  and sixth-power weak demand passed.
- The stronger `(5 − 3·log2 3)/3` exponent passes exact cubic checks at all
  19 schedule chain points, minimum cleared margin floor 84 bits; the `2M`
  control passes 511,488 realized `(seed, time)` instances.
- The LOCK quotient fires at exactly `a_i − O(1)` bits per block on the
  oscillator witness's first nine blocks (the short-chain branch's
  first-pass leg).

## Honest scope (strategic, not logical)

The discharged cell — H_K ∧ ¬DIV* — is already removable by finite-support
localization; the DIV* cell is untouched. The route's value is the
elementary effective mechanism (chain + LOCK in deposit currency, no
measure, no appearance floor) and the corrected constant, both reusable by
the exit-law species. The bounded sub-cell emptiness (H_K forces
`limsup P_N(1 + S_N) = ∞` via a strictly increasing depth chain on the
pd-free case) rides the same audit surface.

## Posed sub-problem

Independent fresh-context verification of the repaired chain argument —
EXECUTED once (status block above; the audit surface — chain-step
exactness, the clock bound, the case split, the four boundary repairs —
all held). Then mint as a corollary beside surplus_demand_law's virtual
LOCK with a note owed on
[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]]'s card
(tier read live at filing: L687 proved 0). Two sharpenings for the
mint (improvements, not repairs): (s1) `nu = 0 ⟹ w = 0^∞` has a two-line
elementary proof — if `w` has its first one at position `p`, the carry
recursion gives `v2(C_N) = p` for all `N > p`, hence `v2(nu) = p < ∞`; the
classical parity-vector citation confines to the `M >= 1` realization
step. (s2) `(2^d − 1)/xhat <= x/xhat <= M` discharges the second supremum
directly with constant `M`, skipping the `xhat >= 1/M` estimate; the `2M`
form is sharp as stated (attained at `M = 1`). The exponent is
order-exact: the only slack against `2^{alpha·ell}` is per-zero clock
waste in `[log2(3/2), log2 3]` bits plus per-jump violation margins, both
logarithmic-density on minimal-violation cascades — any strengthening
needs a different clock, not tighter bookkeeping.

## Corollary pose: the pd-anchor recurrence rate law

The same chain + clock, run from an ARBITRARY launch `t` (no return
hypothesis) on a REALIZED word with seed `M >= 1`: the `2M` control caps
every chain point's quotient, hence the chain's elapsed length —
`ell < log2(2M(xhat_t + 1))/alpha` — so every chain terminates at a pd
point: **every time `t` has a pd anchor within
`log2(2M(xhat_t + 1))/alpha` letters, `1/alpha = 3/(5 − 3·log2 3)`
(≈ 12.24)** — a quantitative, deposit-currency, seed-dependent version of
the kernel's rate-free pd-recurrence (machine-checked exact on 12,960
launches over 405 realized orbits; worst site uses `2^{−7}` of the cubed
cap). The composition it opens, for the exit-law species: any positive
H1-composed law forcing pd-anchor gaps `>= c·log2(xhat_t)` with
`c > 1/alpha` infinitely often would contradict the rate law on the
realized DIV*∧H1 cell — L527 whole. Honest limit: LOCK-family data alone
cannot force such gaps (surplus_demand_law's wall); the gap law needs
genuinely new H1-positive structure.

## Lens accounting

The `+1` is spent at the `(xhat + 1)` clock bound (both branches need
`xhat > 0` = deposit positivity, L146 P3) and at the LOCK
(`2^d | x + 1`). Ghost-separating: the argument spends
`nu(w) = M >= 1` integrality at the LOCK; ghost sizes are decreed, not
cylinder-computed. Twin: rides `x − 1`, no cycle claim. Consumption is
H_K-only (reading-indifferent).

## Cross-reference: the pd decision horizon (3.17)

The pd-anchor recurrence rate law above (forward existence within
`12.24·log₂(2M(x̂_t+1))` letters, seed-dependent budget) has a decision
companion in the same `1/α = 3/(5 − 3log₂3)` certificate family:
pd-ness of an integer site `y + 1 = 2^L H` is DECIDED within
`K*(H) − 1 < 12.24·log₂H` steps, seed-free and site-local — the pd
decision horizon on
[[research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
(candidate rung; exact integer certificate `2·32^k ≤ 27^k H³`).
Distinct statements: that one decides a flag, this one guarantees an
anchor exists ahead; neither subsumes the other.

## Assessment

An instrument-shelf entry, held as an annex at candidate rung (tier 0,
read live). The route's honest scope section is the ground of this
assessment: the discharged cell (`¬DIV*`) is already removable by
finite-support localization, so this theorem moves no map entry — every
charted gap on this ladder lives in the DIV* cell. What earns the shelf
place is EFFECTIVITY: the exact chain exponent `(5 − 3·log₂3)/3` is a
quantitative handle no other discharge of that cell carries, in the same
certificate family (`3³ < 2⁵`) as the pd decision horizon — calibration
supply for any instrument that must quantify the boundary between the
cells. The recorded independent fresh-context survival stays exactly
that (route-page language; no ledger row, no tier moved). Stronger
wording is declined: the statement keeps its repaired boundary clauses
verbatim, and any future strengthening re-enters through a fresh pose,
never through wording. The corollary pose (the pd-anchor recurrence
rate law) is real pose material and stays on the page at its stated
rung.
