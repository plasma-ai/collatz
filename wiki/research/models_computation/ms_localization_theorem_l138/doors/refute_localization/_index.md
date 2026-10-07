---
name: research/models_computation/ms_localization_theorem_l138/doors/refute_localization
desc: |
  Walled door: the refutation program against the localization —
  rebuild both steppers independently from the 2-tag rule and hunt
  a segment where the inventory fails (a second strict row, a
  non-final strict row, a wrong target), a grid state whose run
  halts before a pure-a word, a construction step violating its
  row condition, or a defect in the E(5) cycle on the D' side.
  Walled by the claim's own _proof.md: the sub-row table is a complete
  case split of the parses, and every probe agrees.
tags: []
sources: []
status: walled
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:51:07Z
---

# research/models_computation/ms_localization_theorem_l138/doors/refute_localization

[[research/models_computation/ms_localization_theorem_l138/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L138_ms_localization_theorem/_proof.md): the
sub-row table is a complete case analysis of the canonical parses,
and both directions of the theorem consume only that table plus
transitivity, so a counterexample must be a table defect — and the
table is machine-recomputable from the 2-tag rule).

**The attack design.** The theorem's surface is small: a segment
inventory, a totality claim, a three-case construction, and one
cycle. Attack each with independently rebuilt machinery rather than
the author's. (i) Independent steppers: re-derive the D and D'
state tables directly from the 2-tag step (delete two, append the
head's production) and drive full word-level simulations alongside
them, requiring word/state agreement at every step — any divergence
convicts a table row. (ii) Segment stress: for every encoding in
range, demand exactly one strict row, in final position, target
exactly S1(T(n), 0), and the parity-split step count (n even: n
steps; n odd: n+1); an inventory defect anywhere breaks the
(1)-implies-(2) chain. (iii) Totality stress: sweep the state grid
for a steppable non-pure word whose run halts before a pure-a
state, or any step producing "c" or the empty word — either would
break the nextpure construction's domain. (iv) Construction stress:
walk the constructed certificate with an explicit strict
monovariant and check every step's row condition, with the
incremental nextpure bookkeeping cross-checked at each pure-a
arrival. (v) The D' side: re-verify the 20-step E(5) word cycle and
its three-segment strict-row structure independently; if the cycle
were an artifact, the emptiness corollary would collapse to an
open question.

**Why it is walled.** Prong (i) is exactly how the claim's own
evidence builds its steppers (from the 2-tag rule, not from the
proof page), and every word/state cross-check agrees; prongs
(ii)-(v) are permanent deterministic evidence legs, green at every
range tried (segments to n = 4000, grid to 60, 7.5 million
construction steps, the full cycle). The reason is structural: the
guards of T1-T7 partition the steppable parses exhaustively, so
there is no unhandled case for a probe to land in, and the proof
uses no property of the table beyond what the legs re-verify. The
mutation probes keep the wall honest — swapping in the
D'-incremented stepper or a non-decreasing boundary map is caught
immediately, so the legs would see a genuine defect. Reopening this
door requires a defect in the sub-row table beyond the ranges the
legs re-verify, or a gap in the proof's use of it; the wall is the
author's proof, and L138 stands author-recorded at tier 0 (the
fresh-context review its card describes left no record).
