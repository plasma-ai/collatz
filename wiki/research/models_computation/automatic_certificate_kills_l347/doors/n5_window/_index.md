---
name: research/models_computation/automatic_certificate_kills_l347/doors/n5_window
desc: |
  Open. The N = 5 uniform kill: window [40, 100) (sixty residues,
  Lambda = lcm(1..5) = 60) is fixed by Theorem P, but the word system
  sits in a hard-SAT regime; partial windows prove nothing (residue
  subtlety). Ways in: SAT portfolio, symmetry-broken pruned
  enumeration, or a Lambda-reduction lemma. Compute-bound, not
  idea-bound; the depth-25 family's frontier is bracketed in [5, 16].
tags: []
sources: []
status: open
created: 2026-07-23T21:23:11Z
updated: 2026-10-07T20:47:17Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/n5_window

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Open.**

Theorem P fixes everything except the compute: for N = 5 the window
is [m1, m1 + Lambda) = [40, 100) — sixty exponents, since
Lambda = lcm(1..5) = 60 and m1 = 5 + 35. UNSAT at all sixty kills
five states at every threshold, exactly as K3/K4 did below. The
residue subtlety (Remark 2.1 of [L347's proof page](../../../../../theory/models_computation/L347_automatic_certificate_kills/_proof.md))
makes partial windows worthless: cores are residue-specific mod the
machines' cycle structure, and a kill at fifty-nine residues says
nothing about the sixtieth.

**The obstruction is solver hardness, not mathematics.** In the
construction record of this claim, single 5-state solver calls on
full-family preloads exceeded 30 minutes at m = 64, and grow-style
runs stalled on near-boundary instances with active sets of 100-300
obligations (models exist there but are hard to find); 6-state and
12-state probes sat inside single solver calls for over an hour. The
window words at N = 5 run 50-105 letters.

**Ways in, in order of expected leverage.**

1. A SAT portfolio: modern solvers with preprocessing, parallel
   seeds, and per-point warm-started cores (the per-point UNSAT
   cores of the N = 4 window, from the accumulated-core seeding that
   closed it, are pinned among the assets of this claim's evidence).
2. Symmetry-broken direct enumeration with pruning, extending the
   solver-free K3 instrument: 5^20 transition tables times 2^5
   acceptance sets is far beyond flat enumeration, but the obligation
   filter kills early and a backtracking search over lazily assigned
   transitions may traverse a tiny live fraction. Exhaustive search
   with sound pruning inherits the K3 warrant grade (no solver in the
   loop).
3. A Lambda-reduction lemma: any structural argument bounding the
   realized 0-run periods below lcm(1..5) = 60 (e.g. excluding period
   5 or forcing period | 12 for machines surviving the base
   constraints) shrinks the window proportionally.

**Bracketing fact worth keeping in view.** The obligation family itself is
satisfiable at 16 states (an explicit verdict-bit x saturating-counter machine
meets all 5174 family obligations at every large threshold while failing the
exact certificate checks — see the
[[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|third_obligation_class]]
door), so the frontier N* of the depth-25 family lies in [5, 16] (that door
records why the 16-state bound does not extend beyond depth 25): the N = 5
window is the next rung of a ladder that terminates by 16 for this instrument.
Success at N = 5 narrows the bracket; a FAMILY-SAT survivor at some N in
[5, 16] that also passed the exact (a)/(b)/(c) automaton checks would be a G0
proof and must be treated under the independent re-verification protocol (fresh
implementation, brute-force pair sampling at scale, orbit-walk cross-checks).
