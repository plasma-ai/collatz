---
name: research/models_computation/cousin_kill_rig_l42/doors/general_mb_kill_rigs
desc: |
  Dormant door: generalize the kill rig along (m, b). The pivot
  flip is the m = 3 tag-side fiber of the negation conjugation
  family T_(m,-b)(-x) = -T_(m,b)(x) (claim L491, transducers
  cluster), so tag rigs for (m, -1) cousin maps should exist
  exactly as far as that family's hypotheses reach; a rig per (m, b)
  would give the certificate-class harness a gate per step datum.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/cousin_kill_rig_l42/doors/general_mb_kill_rigs

[[research/models_computation/cousin_kill_rig_l42/doors/_index|..]]

***

**Dormant** (nothing is wrong; nobody has pushed).

**The approach.** The bridge identity T'(n) = -T(-n) is the (3, +1)
instance of the uniform negation conjugation
T_(m,-b)(-x) = -T_(m,b)(x), valid for every odd m >= 3 and odd b with
parity preserved — claim
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]
(transducers cluster), which also
realizes the induced class involution neg_l(s) = (2^l - s) mod 2^l by
an explicit 2-state LSB-first transducer and gives a sufficient-only
fusion principle for transporting reachable-state counts. What this
page does combinatorially for m = 3 (the cb pivot flip = the b sign
flip) should therefore extend: for each odd m >= 5 with a tag system
computing the (m, +1) shortcut, an orientation flip plus encoding
offset should produce a tag system computing the (m, -1) cousin, and
any (m, -1) map with a positive cycle yields an immortal-encoding
kill rig for the corresponding certificate classes.

**What pushing would take.** A tag system per m in the c -> a^p
schema (the coupling (p n + p - 2)/2 shows p pins both multiplier and
constant, so new wiring is needed per m — the m = 3 flip exchanged
parity classes rather than changing p); then the segment-inventory
method of
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]] applies
verbatim. The value is a gate per step datum for the harness rule
(run every certificate class against each rig). Dormant because the
harness consumes only the (3, -1) gate; a second consumer
would justify the wiring work.
