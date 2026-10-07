---
name: research/spine_potential/g1_tower_kill_l527/routes/storage_immune_window
desc: |
  The storage-immune schedule window is exactly c in (1, log2 3],
  bracketed by two proved lines with exact boundary margins. On it,
  TIF*_min is equivalent to the lacunary two-prime series
  nu(w)+1 = -Sum (2^{g_i}-1) 2^{r_i+d_i} 3^{-(d_0+...+d_i)} never landing in
  Z_{>=0}. Integer-ratio schedules are already storage-dead; the
  fixed-Q AP-Tschakaloff transposition is dead (telescope breaks at
  term 4), leaving variable-Q, multi-value, and Mahler methods open.
tags: []
sources: []
status: open
created: 2026-07-31T11:40:00Z
updated: 2026-10-07T21:18:08Z
---

# research/spine_potential/g1_tower_kill_l527/routes/storage_immune_window

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded). This route
belongs to g1's valuation species.** The series display below was
corrected on 2026-10-07 to carry the Mersenne factor `2^{g_i} − 1`;
without it the display holds only on unit-gap schedules.

## The window (two proved bracketing lines; exact margins)

The schedule-ratio window on which no storage instrument reaches is exactly

> `c in (1, log2 3]`.

Above: H1 feasibility caps `c < 5/3` by anchor score. Below: the
depth-budget/surplus kill covers `c > 1 + lambda = log2 3`. Exact boundary
margins, machine-checked: `+744` at `c = 5/3`, `+104` at `c = 8/5`, `−142`
at `c = 31/20` (inside the window — the kill's inequality genuinely fails
there, the window is not an artifact of slack).

## The series form on the window

On the window, TIF*_min restricted to these schedules is equivalent to: the
lacunary two-prime series

> `nu(w) + 1 = − Sum_i (2^{g_i} − 1) 2^{r_i + d_i} 3^{−(d_0 + ... + d_i)}`

never lands in `Z_{>=0}`, with `g_i` the gap after block `i`; on unit-gap
schedules the Mersenne factor is 1 and the display reads
`− Sum_i 2^{r_i + d_i} 3^{−(d_0 + ... + d_i)}` (formula verified against
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s carry recurrence — the
independent carry and block-series computations agree modulo `2^{10000}` on
every tested schedule; tier read live at filing: L601 proved 0).

Discovery: every INTEGER-ratio geometric schedule (`c >= 2`) lies outside
the window and is already storage-dead — the window forces the
floor-perturbed NON-INTEGER-BASE genre, where no published theorem applies.
The nearest neighbor with a candidate proof (tier 0) is the AP-ramp
instrument
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]];
the comb dichotomy of
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension/_index|tschakaloff_resonant_comb_extension]]
prices the collapse boundary from the other side).

## The direct transposition is dead (exact; the obstruction is the datum)

The one-value AP-Tschakaloff certificate (the `3^89 < 2^144` integer-form
shape) requires the term ratio-of-ratios `t_{i+2} t_i / t_{i+1}^2` to be a
fixed rational power — equivalently constant depth increments. On
floor-geometric ladders `d_{i+1} = floor(c·d_i)` at
`c in {31/20, 3/2, 22/15}` (with the AP control keeping a fixed ratio, so
the detector is sound), every ladder fails at the FOURTH term:
inferred/actual second-exponent differences `17/26`, `15/23`, `14/20`
respectively. No single fixed `Q` gives `T_Q(z) = 1 + z·T_Q(z/Q)`, so the
certificate never reaches an applicable fixed-Q series. The seed tapes
stay fully active meanwhile: supports 5,017 / 4,986 / 5,014 among the
first 10,000 bits, last ones at 9,998 / 9,992 / 9,998 — finite evidence
only.

**What died:** the direct fixed-Q AP-method extension. **Open doors the
obstruction does not touch:** variable-Q chains, multi-value certificates,
and Mahler-method functional equations — the named first increments of the
q-difference lane (the window-transcription fence of
[[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|qdifference_window_correction]]
binds any published-window citation).

## Posed sub-problem

A variable-Q or Mahler-genre certificate for one floor-geometric ladder in
the window (start `c = 3/2`), OR a proof that the fourth-term telescope
break propagates to every telescoping shape (which would make the
non-integer-base genre's difficulty exact). Either outcome moves the
front: a candidate proof, or a named obstruction datum for the
q-difference lane.

## Lens accounting

The stratum-(c) instrument dispenses with the archimedean leg explicitly.
Sign-site: Mersenne deposit non-vanishing — the series vanishes identically
at `c = 0`, so the instrument is ghost-separating by construction. Twin:
the mirrored series, divergence-side only.
