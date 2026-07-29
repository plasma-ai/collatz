---
name: wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence
desc: |
  Machine evidence for L198: LTE closed forms to j = 200, the
  c = 1/2 deep traversal realizing the exact C1 base at every K in
  [4, 24], the c = 1 shallow-edge traversal with LTE deltas and two
  exact interior points of the survival cone, the c = 2 overshoot
  with its empty instantiation table, and the fiber endpoints.
  Exact arithmetic; quick = full, < 1 s.
tags: []
sources: []
created: 2026-07-24T03:25:34Z
updated: 2026-07-27T14:30:20Z
---

# wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|..]]

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/main.py|main.py]]: Seven
exact checks (exit 0 = green; quick and full identical, ~0.07 s): the LTE
closed forms asserted to j = 200, the c = 1/2 coupled traversal realizing the
exact C1 base at every K in [4, 24], the c = 1 shallow-edge traversal with LTE
endpoint reads and two exact interior points of the survival cone, the c = 2
overshoot with no coupled instantiation, the supporting s1 fiber endpoints, and
the s2a contrast.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/_index|verify/]]:
Adopted keeper harness from the fresh-context whole-row
verification of L198 (charged to refute; verdict
refutation-failed): three structurally disjoint reproductions of
the coupled per-K sweep — closed-form by-K enumeration, a
bit_length-schedule orbit route, first-principles LTE valuations
to j = 3000 with tight cases, and cone-admissible survival
domination with explicit n0 to K = 2000 — plus the author-evidence
rerun from pinned bytes. Exit 0 = all legs green.

***

Runtimes measured on the committed driver: 0.07 s, quick and full
identical (7 checks). Exit 0 = green; exact arithmetic throughout.
