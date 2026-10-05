---
name: research/models_computation/terras_coding_nonregular_l69/doors/refute_the_characterization
desc: |
  Walled door: the adversarial program against the nonregularity
  theorem and the exact depth-j characterization — constructive
  falsification of the C2 assembly at every target, independent
  recomputation of every published number (min-DFA table, count
  tables, saturation lengths), and an exhaustive tightness hunt on
  Lemmas A and B. Every prong is reproduced in this claim's
  evidence; all fail to refute.
tags: []
sources: []
status: walled
created: 2026-07-23T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/terras_coding_nonregular_l69/doors/refute_the_characterization

[[research/models_computation/terras_coding_nonregular_l69/doors/_index|..]]

***

**Walled.** The refutation program below was designed
adversarially against this claim and is reproduced, deterministic
and exhaustive where feasible, in `evidence/main.py`. The wall is
the [[theory/models_computation/L69_terras_coding_nonregular/_proof|proof]]
itself — a chain of exact 2-adic identities with no analytic or
density step — together with the evidence legs; each lemma is
independently machine-realizable, and the theorems only combine the
lemmas.

**Prong 1 — constructive falsification of C2.** Execute the
assembly recipe verbatim from the prose and demand it hit EVERY
target (alpha, omega) for j = 3..6 (16, 64, 256, 1024 targets per
level): if any modular claim in the assembly — the f-independence of
delta_0, the all-even landing at r = 0, the odd slope, the
ord-divisibility that fixes the A-class — were off anywhere, some
target would miss. All targets hit; the lift sweep is verified to be
a permutation of Z/2^j (evidence leg 5).

**Prong 2 — independent recomputation of every published number.**
The min-DFA sizes of R_k for k = 1..16 recomputed by leveled-DAG
signature minimization AND by the Theorem-2 class-count formula —
two computations with independent failure modes — both matching the
recorded 3, 4, 7, ..., 1103 (evidence leg 6); the reduced state
counts mod 2^j with cap attainment at lengths 2, 6, 8, 9, 13, 22
exactly (leg 2). Any discrepancy between the theorem's predicted
resolution and the measured machine sizes would have surfaced here.

**Prong 3 — tightness hunt on Lemmas A and B.** Exhaustive search
over all pairs of distinct reachable states from bounded lengths for
a pair separable EARLIER than its congruence depth (refuting Lemma
A) or NOT separable at it (refuting Lemma B): zero hits over 2346
pairs, observed witness maximum exactly j (leg 3). The hunt is
non-vacuous: an off-by-one mutant of the congruence depth is caught
on every pair (leg 7b).

**Audited seams.** Two steps singled out as weakest and re-derived:
the prefix identity at every integer shift t (its induction is
parity-blind; consumed here at t in {0, 1} and machine-checked at
t in [-3, 3], leg 1), and the Lemma B case (ii) handoff to case (i)
(legitimate because the case (i) cascade plays only t = 0, so the
A-components never enter and the u-valuation drops by exactly one
per step). Both hold as stated.
