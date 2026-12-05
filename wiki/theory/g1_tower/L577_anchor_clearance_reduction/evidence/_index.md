---
name: theory/g1_tower/L577_anchor_clearance_reduction/evidence
desc: |
  Machine evidence for the anchor-clearance reduction: exhaustive
  exact-integer checks of the anchor-only record form of pd, the
  closed anchor form and one-block recursion of the clearance, the
  carry/reset dichotomy, THEOREM U's coordinates and hop autonomy,
  and the minimum-pd-depth clause -- each paired with a mutation
  control proving the check can fail -- plus a dedicated
  scope-honest check of clause (F)'s pd-anchor recurrence.
tags: []
sources: []
created: 2026-07-29T10:00:00Z
updated: 2026-12-05T03:46:38Z
---

# theory/g1_tower/L577_anchor_clearance_reduction/evidence

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|..]]

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/pd_anchor_recurrence.py|pd_anchor_recurrence.py]]: ...

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/_index|verify/]]: L577's verification lane: refutation_review/ holds the retained
record of the independent pass on the repaired statement (report with
verdict refutation-failed, the reviewer's disjoint leg, the independent
grade of 2026-12-05, which is void, the countersign, the void
author-node grade and the read-set ruling); main.py with its README is
the keeper harness of the earlier pre-repair pass, whose verdict on the
then-statement was refuted-as-stated, and not this row's record.

***

`main.py` re-proves no cited row. It computes `pd` straight from L527's
definition -- an explicit maximum over the orbit's future -- so it does not
presuppose the record reformulation it is testing, and then checks the
reduction's statements against it in exact integer arithmetic: the anchor-only
record form of `pd`, the closed anchor form of the clearance, the one-block
recursion, the carry/reset dichotomy, THEOREM U in anchor coordinates together
with the hop's autonomy, and the minimum-pd-depth clause.

Two properties of the probe are deliberate. First, the domain includes **even**
seeds, so the initial even segment that belongs to no anchor block is exercised
rather than assumed away -- that segment is where the reduction's scope fence
bites. Second, every check is paired with a **mutation control**: the same sweep
is re-run against a deliberately perturbed prediction and must fail. A check
that cannot fail proves nothing, so a control that does not fail turns the whole
run red. A `domain_nonempty` guard additionally refuses to report a pass on a
sweep that did no work.

Standard library only, integers only, no floating point, deterministic, about a
second. Exit 0 iff every check passes and every control fails as designed. The
probe cannot seek the falsifier that matters -- a divergent orbit -- and supports
no asymptotic claim; it exists so that a wrong recursion is never built on.
A failure is a defect in the reduction, never in the cited rows.

`pd_anchor_recurrence.py` is clause (F)'s own check
(`python3 pd_anchor_recurrence.py`, default 20,000 seeds, under two
seconds): 1,245,989 recurrence checks, zero failures, longest wait to the
next pd anchor 19 steps; the depth->=2 restriction control fails on all
20,000 seeds, so the check can discriminate. Scope, stated honestly: on a
terminating orbit the terminal time is always a pd anchor, so this finite
census CANNOT falsify the clause -- the run demonstrates the bookkeeping
and its control, and the unconditional proof on
[[theory/g1_tower/L577_anchor_clearance_reduction/_proof|the proof page]] is what
carries the claim for divergent orbits.
