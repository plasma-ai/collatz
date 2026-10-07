---
name: research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell
desc: |
  The cell H_K AND NOT DIV* is inhabited: the H1 oscillator — runs
  a_i = 4*2^i, return-tuned gaps z_i ~ 0.585 a_i, word length 25,971
  over 12 blocks, exact rational orbit from x_0 = 1 returning to
  [1,2) after every block — witnesses that every word-level lemma
  "H1 implies archimedean growth beyond limsup" is FALSE. The bounded
  sub-cell is empty (candidate: H_K forces limsup P_N(1+S_N) =
  infinity). Counterexample mine; the depth-profile and H1-reading
  clauses are reconstruction-owing.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T20:30:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell/evidence/_index|evidence/]]: One exact leg: main.py reconstructs the H1 oscillator witness (runs
a_i = 4*2^i, return-tuned gaps) and checks by exact Fraction
arithmetic the block structure, the total length 25,971, the return
of the rational orbit to [1,2) at every block end (the block-end
value P_N(1+S_N), the not-DIV* witness), gap minimality, the bare
multiplier below 2 at every return (a consequence, since it is at
most that value), and a gap-widening mutation control. Exit 0 =
green; ratios are report lines only.

***

**Lead, tier 0 (author-recorded). The cell `H_K ∧ ¬DIV*` is INHABITED,
and the inhabitant is a standing counterexample mine.** The witness
construction is machine-verified by the committed probe
([evidence/main.py](evidence/main.py)); the depth-profile and
H1-reading clauses rest on an unpreserved scratch check and are
reconstruction-owing (below), so the `H_K` half of the inhabitation
rests on them at that standing.

## The witness (the H1 oscillator)

Twelve blocks `1^{a_i} 0^{z_i}`, `i = 0..11`, with runs `a_i = 4·2^i`
and **return-tuned gaps**: drive the exact rational orbit from
`x_0 = 1` by the word's letters (a one applies `x -> (3x+1)/2`, a zero
applies `x -> x/2`) and take `z_i` minimal with the block-end value back
in `[1, 2)`. This gives `z_i ~ 0.585·a_i` (the last block has
`z_11/a_11 = 4793/8192`), total word length exactly **25,971**, and an
exact rational orbit that returns to `[1, 2)` after every block —
forever, by the tuning rule. The run depths `a_i` double, so the depth
ramp tends to infinity while the orbit value oscillates in a bounded
band at every block boundary. The block-end value is exactly
`P_N(1 + S_N)` (L601's cylinder identity read at seed 1), so
`P_N(1 + S_N) ∈ [1, 2)` cofinally and the word is not DIV*; the bare
multiplier `3^{O_N} 2^{-N}`, at most that value, sits below 2 at every
return.

Clauses **reconstruction-owing** (the scratch check that recorded them
is not preserved; no committed leg re-derives them — the obligation is
stated here so that nothing builds on them unawares): pd depths
tend to infinity with the minimum depth per run strictly increasing
from 4 to 1,978 over the twelve runs; the score is bounded; H1 holds in
BOTH readings.

## The cell facts

- **Inhabitation.** The oscillator witnesses `H_K ∧ ¬DIV*` nonempty —
  the cell exists as ground of its own, not as a boundary artifact.
- **The bounded sub-cell is empty (candidate proof).** `H_K` forces
  `limsup P_N(1 + S_N) = ∞`; the pd-free case runs through a strictly
  increasing depth chain. This candidate rides the same audit surface
  as
  [[research/spine_potential/g1_tower_kill_l527/routes/chain_discharge_theorem/_index|chain_discharge_theorem]],
  whose honest-scope section carries it.
- **Every inhabitant is pre-discharged for TIF*_min** —
  [[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]]'s
  internals plus the chain discharge: the cell contributes no live
  enemy to the tape form's residual.

This page defines the object the chain-discharge route's evidence reads
by name (the LOCK quotient fires at exactly `a_i − O(1)` bits per block
on the oscillator witness's first nine blocks).

## Cell role: counterexample mine

Any word-level lemma of the shape **"H1 ⟹ archimedean growth beyond
limsup" is FALSE, witnessed** — the oscillator satisfies the depth-ramp
hypothesis and returns to `[1, 2)` cofinally; its H1 clause is
reconstruction-owing (above), and the refutation rests on it at that
standing. Word-level strengthenings
of the recorded instruments must be tested against this witness before
they are pursued.

## Lens

The R-leg split made exact: the limsup half is word-free (run-ramp plus
deposit positivity — the `+1` spent at `x̂ > 0`); the liminf half is
2-adic (integer pigeonhole). That split is the census's organizing
fact for this cell.

## Machine verification

`python3 evidence/main.py` (exit 0 = green, runtime seconds)
reconstructs the word exactly and checks: twelve blocks with
`a_i = 4·2^i`; total length 25,971; every block-end value in `[1, 2)`
by exact `Fraction` comparison (the value `P_N(1 + S_N)`, so this is
the not-DIV* witness); every gap return-tuned minimal (the value before
the final halving is `>= 2`); the bare multiplier `3^{O_N} 2^{-N} < 2`
at every block end (the script's "not-DIV* reading"); and a
gap-widening mutation control that must fire. Ratios are printed as
report lines only — no float decides a check.

## What would upgrade this

A committed exact leg re-deriving the reconstruction-owing clauses (the
per-run pd-depth minima 4..1,978, the bounded score, and H1 in both
readings); the one-paragraph `H_K` patch on the F'' surface; and the
empty-sub-cell candidate proof clearing the chain-discharge audit it
rides.
