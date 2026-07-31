---
name: spine_potential/L527_g1_tower_kill/routes/chain_discharge_theorem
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
updated: 2026-07-31T11:30:00Z
---

# spine_potential/L527_g1_tower_kill/routes/chain_discharge_theorem

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded; the chain argument
carries a complete candidate-level repair from a refutation-first audit —
needing independent fresh-context verification before any stronger wording).
Owner: g1 — posed as a corollary beside
[[spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/_index|surplus_demand_law]]'s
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

Independent fresh-context verification of the repaired chain argument
(audit surface: chain-step exactness; the clock bound; the case split; the
four boundary repairs above), then mint as a corollary beside
surplus_demand_law's virtual LOCK with the note on
[[spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]]'s card as the owner's owed
action (tier read live at filing: L687 proved 0).

## Lens accounting

The `+1` is spent at the `(xhat + 1)` clock bound (both branches need
`xhat > 0` = deposit positivity, L146 P3) and at the LOCK
(`2^d | x + 1`). Ghost-separating: the argument spends
`nu(w) = M >= 1` integrality at the LOCK; ghost sizes are decreed, not
cylinder-computed. Twin: rides `x − 1`, no cycle claim. Consumption is
H_K-only (reading-indifferent).
