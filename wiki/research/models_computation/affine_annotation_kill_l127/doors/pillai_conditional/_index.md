---
name: research/models_computation/affine_annotation_kill_l127/doors/pillai_conditional
desc: |
  Superseded: an earlier draft of the composite leg-(iii)
  assessment had the general case conditional on Pillai's theorem
  (finitely many (j, a) with 2^j - m^a = c per fixed c; external,
  ineffective). The unconditional closure via the denominator
  realization engine (L108) displaced it on the m = 3 rigs, the
  only ones L108 treats. Pillai remains relevant to the global
  level-set form, where L328's measure discharges the ineffective
  input on the log2-3 rigs (m = 3, 9; non-elementary); the
  elementary form and the other odd-m rigs stay open.
tags: []
sources: []
status: walled
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T21:07:09Z
---

# research/models_computation/affine_annotation_kill_l127/doors/pillai_conditional

[[research/models_computation/affine_annotation_kill_l127/doors/_index|..]]

***

**Status: superseded** (honest judgment, not a theorem wall: the
route is sound but strictly dominated on the m = 3 rigs; for odd
m >= 5 L108 does not apply, as below). On 2026-10-07 this page was
scoped to the m = 3 rigs, after the correction of L127 _proof sec. 6
that limits the L108-closed composite to them.

The earlier shape of the composite leg-(iii) assessment
([[theory/models_computation/L127_affine_annotation_kill/_proof|_proof]]
sec. 6) made the general denominator-realization case conditional
on Pillai's theorem: for fixed c there are only finitely many pairs
(j, a) with 2^j - m^a = c — classical, INEFFECTIVE (effective forms
require Baker-type bounds; external citation either way). The
unconditional closure via the pumping clause of
[[theory/models_computation/L108_denominator_realization/_index|L108]]
displaced the
conditional route on the m = 3 rigs: there nothing in the composite
statement depends on Pillai. L108 treats only d = 2^j - 3^a, so for
odd m >= 5 the composite is not covered by it (_proof sec. 6). What
remains of the route: the GLOBAL level-set
form — whether a single denominator value c can recur with
unbounded ones-count a across the whole word population — is the
one question where Pillai still bites, and it stays
external-conditional there. An elementary in-tree replacement for
that global form (avoiding the external ineffective input) is open;
the fixed-weight special case (d = 2^j - m^a strictly increasing in
j along any fixed-a subfamily) is the elementary fragment already
in hand.

**The log2-3 rigs: an effective in-tree replacement.** On the
m = 3 rig (and m = 9, reading 9^a = 3^{2a}) the ineffective input
can be discharged by the corpus's own measure:
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
floor EIM(14.3, 360, 1) prices exactly the rational approximation
the level-set equation forces]] — 2^j - 3^a = c puts
|log2(3) - j/a| <= 2 |c| / (a 3^a ln 2) once 3^a >= 2 |c|, which
against the floor 1/(360 a^(14.3)) bounds a explicitly (3^a below
an explicit multiple of |c| a^(13.3)): named constants where Pillai
is ineffective, so no single c recurs with unbounded ones-count
on these rigs. The replacement is effective and in-tree at L328's
recorded provenance grade (the measure consumes Rhin's published
Proposition), though not elementary — the elementary fragment
above keeps its interest, and the rigs of other odd m, for which
the corpus holds no effective log2(m) analog, stay
external-conditional as recorded above.
