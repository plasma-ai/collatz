---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/purchase_band_ladder
desc: |
  Open lead: the measured computational costs of the corner ground's
  three finite checks (class census, window sweep, floor raise), whose
  artifacts nest strictly in strength in the reverse order of cost; the
  band ladder above the corner is a measured sequence of single
  computations that never terminates, and the re-aimable engine, not
  any one artifact, is what the tower needs. Informs the choice of
  computation in the corner integrality and return-time census paths.
  Lead language throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T21:11:00Z
updated: 2026-09-07T06:00:46Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/purchase_band_ladder

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/purchase_band_ladder/evidence/_index|evidence/]]: Evidence for the band ladder lead: the certified band-93
computation discharging the re-derivation bar.

***

**Status: open.**

The measured computational costs of the corner ground's three finite
checks, filed as the input behind the choice of computation in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/_index|the
corner integrality path]] and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|the
return-time census path]] -- deliberately NOT a fourth map: its chain to
the kill is the census path's chain, and what is distinct here is the
cost comparison, not a mechanism. Tier-0 throughout.

## The artifact-nesting law

The three computations yield strictly nested artifacts, in the REVERSE
order of their costs:

- **Class census** (`~2^62.3` T-steps, measured): kills a parity class by
  shared-prefix descent (DIP) or by the corner cell's crossing-time
  budget (BUDGET). DIP kills are m-blind AND cell-blind; BUDGET kills are
  corner-cell-specific -- in the measured finishing walks, 400/400 kills
  were BUDGET -- so the census artifact is "no corner-cell minimum in the
  window" plus an m-blind DIP-cleared subset. Sufficient for the `m = 92`
  band (the pinning stack forces the corner cell); nearly useless as a
  by-product at other cells.
- **Direct window sweep** (`~2^73.2` odd steps at measured mean 3.4956):
  per-integer first-descent over the live window -- m-blind and
  cell-blind over the swept interval; strictly stronger, roughly 1900x
  costlier.
- **Floor raise** (`~2^74.5` odd steps): every `n <= X*` converges --
  strictly stronger again; clears minima the window forms never touch,
  shrinks every future band's wedge constant 7.3x, and re-arms the
  Hercher ladder's clause on the floor that clears `m = 92`
  ([[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]).

The correct rank for a cycle kill is census-first (the cheapest artifact
sufficient for the corner band) with the ENGINE built to be re-aimed per
cell -- the bands above consume windows at OTHER cells, which no single
artifact supplies in advance.

## The band ladder, measured

Band 93 closes with ONE further computation:
`X*(93) = 25,244,077,873,817,484,119,867` (`~2.5244e22`, `~2^73.7`
odd-step sweep equivalent, `~2^63-64` census T-steps), with the wedge
population reproducing the recorded nine-element table of
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227]] (tier 0) exactly.
The exact value is certified by independent clean-room computation
(`evidence/certified_band93/`): the optimizing window is `m2 = 90` with
coefficient `364/162`, the band-93 population is 21 cells
(`band93_population.tsv`), and integer cross-products certify the kill
at `X*(93)` and the stall one below (`xstar93_receipt.txt`) -- no float
enters any verdict comparison.
The honest divergence: cumulative computational cost reaches `~2^78` by
band 106 and NO sequence of such computations terminates -- the ladder
closes bands, never the theorem. What survives the divergence is a
re-shaping: the g3 residual above the closed bands is a NAMED Ostrowski
family (the power-spaced corner cells of the live-cell ladder), which is
exactly the quantifier set the uniform instruments pose against.

## Composition conditionals

The corner band's closure composes as: census artifact at the corner
cell, plus the pinning stack's cell-forcing, plus the held Hercher prefix
([[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]],
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]/[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]],
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227]]--[[theory/g0_cycles/L230_w92_closing_price/_index|L230]],
tier 0, conditional as stated) -- each conditional carried verbatim, none
discharged by the computation itself.

## What would upgrade this

The re-derivation half of the bar is discharged: `X*(93)` and the
band-93 population are independently certified
(`evidence/certified_band93/`, exact integer cross-products
throughout). The re-derivation had to reconstruct the executable
window and coefficient definitions this entry's prose omits -- the
reconstruction is recorded in the evidence and folding those
definitions into the prose here is part of any further sharpening.
What remains of the bar: recording where the nesting law lives among
the maps of record.

## Lens

Sign-site: published and structural -- the census engine's transfer
theorem fails on the twin by the engine author's own statement, descent
positivity (`rho > 0`) and `Delta > 0` cell selection carry the +1; the
computations are deciders over their artifacts, not ghost-admitting
schemes.
