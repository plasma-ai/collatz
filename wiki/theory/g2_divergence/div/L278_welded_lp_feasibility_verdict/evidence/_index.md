---
name: theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence
desc: |
  Machine evidence for L278 re-running the frozen E5 chain in order:
  deterministic table rebuild (21 checks), LP serialization (14 c=+1 and 14
  c=-1 systems at V = 2^32, 8 c=-1 type-P controls), (5,7) twin gate (9
  checks), row-by-row exact-rational verification of committed certificates,
  in-memory V = 2^40 c=+1 copy (6 checks), and surviving-ghost pricing (9
  checks). Orchestrated by main.py; certificates in assets/, frozen legs in
  util/.
tags: []
sources: []
created: 2026-07-24T06:23:58Z
updated: 2026-12-09T05:59:14Z
---

# theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence

[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|..]]

[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence/main.py|main.py]]: ...

***

`main.py` runs the five frozen legs (util/, filenames pinned by
sibling imports) inside output/ against the committed certificate
points (assets/); ~30 s, exact rational arithmetic decides every
verdict comparison. The two ~16 MB intermediates are regenerated
each run and deleted on success.
