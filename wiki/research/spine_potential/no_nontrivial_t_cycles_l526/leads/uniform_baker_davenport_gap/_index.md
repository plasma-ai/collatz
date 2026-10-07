---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/uniform_baker_davenport_gap
desc: |
  Closed (refuted): a uniform Baker–Davenport reduction over the admissible
  exponential phase family as the missing containment tool. Circular
  at the decisive step: every NONZERO rational phase clears the
  positivity test automatically while the zero phase fails at every
  q, so the common-epsilon premise decides exactly whether the zero
  phase is in the family — the containment question. Reopening
  requires a family-level inequality proving zero-phase absence
  before reduction — the demand verbatim.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T16:20:00Z
updated: 2026-10-07T21:12:39Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/uniform_baker_davenport_gap

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/uniform_baker_davenport_gap/evidence/_index|evidence/]]: The Baker–Davenport circularity probe. probe.py builds the complete
rational phase family at cells (3,7), (4,9), (4,11) and the
inhabited twin (7,11), then tests the common positivity
epsilon(mu,q) = ||q mu|| - M||q gamma|| over 60 convergents of
log2 3 at 120 decimal digits. Exit 0 from this location; a fresh run ends PROBE_OK.

***

**Status: dead.** Tier-0 throughout. The idea as posed: the corner
containment demand, read as inhomogeneous fractional-part avoidance,
opens the Baker–Davenport reduction — genuinely phase-reading — and
the missing tool is a UNIFORM Baker–Davenport over the exponential
phase family (no published form exists).

## The obstruction (why dead)

For a cell (K, A) with N = |2^A − 3^K|, the complete phase family
Phi = {S(w) mod N}/N is rational with common denominator N. The
classical reduction step tests, on a convergent p/q of log2 3 with
q > 6M, the positivity epsilon(mu, q) = ||q·mu|| − M·||q·gamma||
simultaneously over mu in Phi. The test is circular
(`evidence/probe.py`, `evidence/assets/baker_davenport_cells.json`): once q is coprime to N,
every NONZERO phase satisfies ||q·mu|| >= 1/N, and a sufficiently
accurate convergent drives M·||q·gamma|| below 1/N — so all nonzero
phases pass together, automatically; but mu = 0 gives
epsilon(0, q) = −M·||q·gamma|| < 0 at EVERY q. Hence a common positive
epsilon exists if and only if 0 is not in the phase family — which is
the containment verdict the reduction was meant to deliver. Measured
exactly at toys: forward cells (3,7), (4,9), (4,11) carry 32/117/327
nonzero phases and admit a common positive epsilon at 54/54, 52/53,
52/53 tested convergents; the inhabited twin (7,11) carries the zero
phase and fails at every q, with exactly one phase nonpositive at
every tested q — the zero — while its other 129 phases each pass at
some tested q (up to five phases fail together at the smallest,
q = 306). The twin is
answered honestly and the phase is genuinely consumed; what fails is
the logic: the reduction certifies absence only after absence is
imported.

## Reopen condition

A family-level inequality proving the zero phase absent BEFORE the
reduction is invoked. That statement is the corner containment demand
verbatim (the corner_window door's standing object), so no
Baker–Davenport-specific reopening exists: the reduction machinery
adds nothing to the demand it was meant to discharge. Per-instance
reduction over the family is the enumeration class whose cost the door
has already recorded.

## Lens, twin, fences

Phase-consuming by construction (reads ||q·mu|| at the literal phases,
the zero phase included); the +1 enters through the carry values S(w)
that define the phases. Twin: the inhabited twin's zero phase is the
exact failing control, recorded above. No p-adic decode, no carry
form, no cover, no translation-invariant statistic (all pre-filter
gates answered); the kill is logical, prior to every wall. Only gamma
is used in 120-digit decimal, with margins separated from truncation;
the decisive zero-phase obstruction is exact and rational.
