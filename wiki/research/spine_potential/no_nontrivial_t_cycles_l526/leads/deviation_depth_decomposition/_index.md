---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/deviation_depth_decomposition
desc: |
  Open lead: the exact deviation-depth decomposition of the one-sided
  near-target gap — Gap+(x·|Delta|) = min(min_p 2^p·D_p, FA) — with
  the decoder tautology quarantined in the single FA term and the
  deviation obligations D_p living at explicit orbit functionals OFF
  the multiple lattice. Recorded 608/608 on the exhaustive A <= 11
  battery (aggregate retained, probe not). A crude depth-2 closure
  forecast is falsified; the refined pose is a barrier argument on
  the bounded-depth obligation family that needs no closure.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T20:30:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/deviation_depth_decomposition

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/deviation_depth_decomposition/evidence/_index|evidence/]]: Author-recorded check of the deviation-depth decomposition [D]
(probe not preserved): breadth_results.json carries the exhaustive
A <= 11 battery aggregates — 608/608 targets matched (23 twin
hits, 585 non-hits), the argmin-depth histogram, and the
immediate-saturation count.

***

**Status: open.** Tier-0 throughout. An exact structural identity for
the object the carry-spectrum route poses (the one-sided near-target
gap), not yet a mechanism — recorded because it localizes the decoder
tautology in a single term and replaces the remainder by a finite,
explicitly parameterized obligation family.

## The identity

Via L2 (tier 1, read live from `wiki/lemmas.md`) the containment
demand at cell (K, A) concerns the carry spectrum near the targets
t = x·|Delta|. Pull t back through the spectrum's parity peel along
its own membership chain: after p levels with j odd branches the
pulled-back target is exactly u_p = x·2^(A−p) − 3^(K−j)·T^p(x) on the
forward completion (T the 3n+1 shortcut map), and
u_p = 3^(K−j)·T̃^p(x) − x·2^(A−p) on the twin (T̃ the 3n−1 map), where
u_A = 0 exactly at twin orbit closure — the membership chain IS the
completion's own dynamics, with the sign of the ±1 selecting which
map. Every spectrum element s ≠ t has v_2(s − t) = p at the least
position where s's word leaves t's peel chain, and sorting by p gives
the exact decomposition

    Gap+(t) = min( min_p 2^p · D_p , FA )          [D]

where D_p >= 1 is the one-sided up-distance from the DEVIATED
pulled-back target at depth p (the branch the chain took, flipped — a
half-integer round, so equality is impossible) to the child spectrum
C(A−p−1, K'), and FA is the full-agreement term: when the peel
completes with residual u_d <= 0 the agreeing word contributes
−u_d·2^d, zero exactly at closure.

## What is recorded (evidence/)

The decomposition reproduces the enumerated gap on every target of
the exhaustive A <= 11 battery: 608/608 (585 non-hits plus all 23
twin hits, whose eleven zero gaps at (7,11) are FA terms and nothing
else — the recorded aggregates are in
`evidence/breadth_results.json`). The argmin-depth histogram is
geometric-shaped (depth 0: 293, 1: 147, 2: 70, 3: 25, 4: 17, tail
through 11), and only 77 of the 585 non-hit targets resolve by
immediate bottom-ladder saturation — there is no free closed form;
the rest recurse self-similarly. The JSON is an author-recorded
aggregate: the generating probe is not retained, so the match is not
re-runnable from this tree.

## Why it matters, stated exactly

- **The decoder tautology is quarantined.** At gap bound G = 1 (bare
  containment) there are no deviation obligations and [D] says
  containment fails only through FA — only through the orbit closing.
  All of bare containment's content sits in the one banned term (the
  p-adic depth wall's enumeration price, engaged only there). The
  order-statistic strengthening escapes: a bound Gap+ >= G needs
  obligations D_p >= G/2^p only at p < log2 G — a BOUNDED-DEPTH core
  (~73 depths at the corner's natural G scale) — and the obligations
  live at deviated targets that are explicit orbit functionals of x
  OFF the multiple lattice, never of the form x'·Delta'.
- **It explains the two-layer anchor decomposition mechanically.**
  Within a fixed cell the child-window machinery (the D_p memo table)
  is shared across targets — the (A, |Delta|)-addressed shape layer —
  while each target's u_p chain carries its literal displacement,
  matching the anchor decomposition recorded on
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/carry_spectrum_order_gaps/_index|carry_spectrum_order_gaps]]
  (all 179 same-cell/same-rank pairs differing by exactly the target
  displacement).

## What died, and the refined pose

A pre-registered forecast that >= 95% of argmin obligations resolve
within depth 2 (which would have given an O(A)-term closed form for
the toy tables) was measured FALSE: 18.0–19.3% under both
pre-registered depth conventions, with 6,234 deviated-child values
cross-checked against exhaustive spectra (author-recorded
measurement, tier 0; neither the measurement nor its data is retained
in evidence/). The identity [D] itself is untouched by that death —
608/608 stands. The surviving material is the finite obligation
family (measured at ~4,510 states on the probed range, likewise not
retained); the refined pose is a BARRIER argument on the
bounded-depth obligation family — prove D_p >= G/2^p over the family
directly, without any depth-2 closure or closed form. What would upgrade this lead: a non-trivial
uniform lower bound on any single obligation stratum at fixed p,
proved from the orbit-functional form of u_p rather than from
enumeration.

## Lens, twin, fences

Sign-site: the ±1 enters through the deviated targets u_p — orbit
functionals off the multiple lattice, outside the decoder tautology;
the sign selects the completion's map (T vs T̃) in the membership
chain. Twin: exact — all 23 twin hits reproduced, the eleven (7,11)
zeros as FA terms. Translation-sensitive: the u_p chain carries the
literal displacement (the relative_phase_wall's demand answered, not
evaded). The FA term is the p-adic depth wall's banned decoder,
named and quarantined — any use of [D] toward a bound must consume
only the deviation obligations. No S-degree <= 2 carry form appears;
no real relaxation, no local-blindness violation, no template
conclusion (L5/L118/L167, tier 0, read live).
