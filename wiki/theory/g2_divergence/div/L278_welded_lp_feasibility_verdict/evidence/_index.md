---
name: theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence
desc: |
  Machine evidence for L278: the frozen E5 chain re-run in the
  registered order -- deterministic table rebuild (21 checks), LP
  serialization (14 c=+1 and 14 c=-1 systems at V = 2^32, the 8
  c=-1 type-P ones the controls), the (5,7) twin gate (9 checks),
  independent row-by-row re-verification of every committed
  exact-rational certificate point, the V = 2^40 c=+1 copy
  re-assembled in memory (6 checks), and the pricing
  account at the surviving ghost (9 checks). Orchestrated by
  main.py; certificates under assets/, frozen legs under util/.
tags: []
sources: []
created: 2026-07-24T06:23:58Z
updated: 2026-10-07T22:41:42Z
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
