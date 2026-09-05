---
name: research/spine_potential/t_gauge_capstone_l62/doors/adaptive_unbounded_families
desc: |
  Door (open): residual gap (1) -- class-adaptive rules over
  UNBOUNDED parametric families. Per-member rules defeat the
  per-phase class constancy that both the phase-cycle argument and
  Lemma B''s finite pigeonhole require; families reading unboundedly
  much non-symbol structure are outside the kill.
tags: []
sources: []
status: open
created: 2026-07-23T13:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/t_gauge_capstone_l62/doors/adaptive_unbounded_families

[[research/spine_potential/t_gauge_capstone_l62/doors/_index|..]]

***

**The question.** Extend the kill to class-adaptive rules over
UNBOUNDED parametric families: a certificate whose partition scope
(K) contains a family {C_k}_{k >= 1} with a per-member
symbol-reading rule S_k for each k. The dichotomy needs the rule
seen at a phase to be pinned: for finite residue partitions the
pigeonhole pins deep shadow iterates into one fixed class, but an
unbounded family can slice the shadows so that ever-deeper members
meet ever-later family classes, and no single S_k governs a phase.
Lemma B' does not help: its case analysis runs the certificate's own
windowing, which again needs finitely many classes to force one
class to host the recurring behavior.

**What is already covered.** Families whose membership is
symbol-determined within a bounded horizon ARE covered by the
theorem as stated: shadow iterates freeze the symbols, so deep
members' phase iterates land in the member class the frozen symbols
determine, and constancy returns. The genuine gap is families that
read unboundedly much non-symbol structure (e.g. the 2-adic distance
data of the route-1' family shape, indexed without bound). The
firing direction is also already partition-free: case ii kills over
ANY (K) whatsoever, so this door concerns only the never-firing
prong.

**What survives.** Any resolution must either (a) find a pigeonhole
substitute -- some finiteness the shadows impose on which family
members their iterates can meet -- or (b) exhibit a family-adaptive
certificate evading the mechanism, which would have to keep its
per-member firing data discharged against Lemma A words planted
inside every member class. Honest judgment, not a theorem-brick:
nothing known excludes either direction.
