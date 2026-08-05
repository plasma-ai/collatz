---
name: g1_tower/L600_post_tape_universality/evidence/verify/census_gate_record
title: Pooled adversarial pass, L600 surface — verdict of record
desc: |
  The verdict of record of a pooled isolated fresh-context adversarial
  pass on L600's evidence surface, graded accepted: the evidence gate
  was refuted-as-stated — the exact census count of 1,781,129 anchor
  hops was ungated (a doubled accumulator printed hops=3562258 while
  the aggregator still exited 0 with ALL CHECKS PASS). No mathematical
  defect was named on L600's fenced statement; its cited uses of L379,
  L577, and L326 match the live cards. The live evidence carries the
  adjudicated repair: an exact-count hop-census gate on
  extended_post_tape2.py.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-08-04T23:27:19Z
---

# Pooled adversarial pass, L600 surface — verdict of record

A pooled isolated fresh-context verify steward audited L600's frozen
evidence surface at commit
`aca633b3f2da7d2e677e98f97ccf10bf3372f157` and filed
**refuted-as-stated on the evidence gate alone**; the grade was
accepted:

- The exact census count of **1,781,129 anchor hops was ungated**:
  doubling the accumulator `tot` in `extended_post_tape2.py` printed
  `hops=3562258` while `main.py` still exited 0 with
  `ALL CHECKS PASS`.
- **No mathematical defect** was named on L600's fenced statement.
- L600's cited uses of L379, L577, and L326 **match the live cards**.

The live evidence carries the adjudicated repair: an exact-count
assertion on the hop census in `extended_post_tape2.py`, so the same
mutation now fails the run.

The pooled instruments are adopted beside this record:
`audit_surfaces.py` (the aggregator-gating audit that demonstrated the
defect) and `mutation_matrix.py` (one external computed-result
mutation for every remaining named leaf). Both take `--frozen-root`, a
directory holding the pre-repair evidence extracted from the pin
(`git archive aca633b3f2da7d2e677e98f97ccf10bf3372f157 -- <the frozen
surface paths> | tar -x`); they reproduce the pinned defect and go red
once the gate is repaired — against the live tree that red is the
repair's firing control. Independent mathematical reproductions of the
card's surviving parts stand beside this record
(`l600_reproduction.py`, `l600_clearance_refutation.py` — the earlier
independent cycle's keeper legs).
