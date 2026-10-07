---
name: research/wall/wallb/d2_d3/entry_blindness_l197/doors/adaptive_lookahead
desc: |
  Repairing self-referential scheduling by reading the window's own
  data (path potential ahead of the start) instead of the start's:
  adaptive/lookahead scheduling. Walled — the shape L167 walls for
  fixed atoms (Proposition 2, adaptive windows; its shifted-potential
  alias reading guards the re-labeling escape), and any registration
  must confront that statement first.
tags: []
sources: []
status: walled
created: 2026-07-24T03:05:00Z
updated: 2026-10-07T21:15:31Z
---

# research/wall/wallb/d2_d3/entry_blindness_l197/doors/adaptive_lookahead

[[research/wall/wallb/d2_d3/entry_blindness_l197/doors/_index|..]]

***

**The repair this row points at.** Entry-blindness is a fact about
WHAT the schedule reads: the start's potential nu2(x_0 + 1) says
nothing about the path ahead when the start enters a climb at
potential 0. The natural repair is to schedule on the window's own
data — the path potential ahead of the start (where the orbit will
climb, not where it has been), i.e. adaptive or lookahead
scheduling.

**The brick.** That shape is walled at L167 for fixed atoms:
L167's Proposition 2 (adaptive window length) extends the
fixed-window kill to amortized schedules that choose, per start, a
window k(x) <= K_max, and the shifted-potential alias reading of
L167's proof section "K = 1: the shifted-observable coupling and the
compound closure" (shifted potentials nu2(u(T^j(x))) are linear-form
observables in disguise) guards the re-labeling escape. The corpus
cites that reading as L167's alias theorem; L167 states it as prose
and mechanizes only the coupling identity nu2(3x+1) = nu2(T(x)) + 1
it rests on. Two honesty data travel with the brick and are part of
this door's record: Proposition 2 is prose-level analysis by L167's
own grading (its supporting identities are mechanized; the case
analysis is not), and its scope is BOUNDED adaptive windows — a
lookahead schedule with unbounded k is outside it and would need
the growing-window duties of this door's lane besides. The routing
consequence is what this page carries: any registration of an
adaptive/lookahead schedule at this door must confront the
alias-wall statement first, as its first duty, before any bar run
has content. No such registration is filed.
