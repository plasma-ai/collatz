---
name: g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence
desc: |
  Machine evidence for L278: the frozen E5 chain re-run in the
  registered order -- deterministic table rebuild (21 checks), LP
  serialization (28 + 8 systems), the (5,7) twin gate (9 checks),
  independent row-by-row re-verification of every committed
  exact-rational certificate point (6 checks), and the pricing
  account at the surviving ghost (9 checks). Orchestrated by
  main.py; certificates under assets/, frozen legs under util/.
tags: []
sources: []
created: 2026-07-24T06:23:58Z
updated: 2026-07-24T06:23:58Z
---

# g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence

[[g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|..]]

[[g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence/main.py|main.py]]:
Re-runs the full E5 certificate chain in registered order on the frozen legs
under util/ against the committed certificate points: the occupation-cell
table rebuild (21 checks), serialization of the 28 c=+1 LPs and 8 c=-1
controls, the (5, 7) twin gate, exact-rational re-verification of every
committed certificate point against every serialized row, and the pricing
account at the surviving ghost. Exit 0 iff every leg exits 0 with its full
check count; ~30 s (--quick identical: the chain is the registered object).

***

`main.py` runs the five frozen legs (util/, filenames pinned by
sibling imports) inside output/ against the committed certificate
points (assets/); ~30 s, exact rational arithmetic decides every
verdict comparison. The two ~16 MB intermediates are regenerated
each run and deleted on success.
