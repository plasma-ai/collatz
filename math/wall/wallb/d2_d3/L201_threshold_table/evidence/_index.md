---
name: wall/wallb/d2_d3/L201_threshold_table/evidence
desc: |
  Fresh machine evidence for L201 on the shared harness: enclosure
  selftest, anchor family structure on the 432-entry G2 grid,
  the cancellation identity at q in {3, 5, 9}, the 100-cell threshold grid (all
  CONTRADICTS, witnesses <= 33, persistence at t + 60 and past
  2^180), witness-depth arithmetic, the survival exhibit as an
  exact identity, and a runtime cross-check against the canonical
  evaluator in L167's landed evidence. Runtimes: --quick ~0.1 s;
  full ~0.1 s. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T03:16:23Z
updated: 2026-07-26T15:41:46Z
---

# wall/wallb/d2_d3/L201_threshold_table/evidence

[[wall/wallb/d2_d3/L201_threshold_table/_index|..]]

[[wall/wallb/d2_d3/L201_threshold_table/evidence/main.py|main.py]]: Seven-gate
exact verifier (integers and Fractions; limit signs routed through a
certified L_q enclosure ladder re-proved each run): the enclosure selftest,
the anchor-family structure with the exact endpoint identity on all 432 G2
grid entries (largest member 2^247 + 2^186 - 1; bit-length 248, below 2^248),
the cancellation identity per-coordinate in Q[L_q] at q in {3, 5, 9},
the full threshold grid with explicit witness depths <= 33 and persistence
at t + 60 and past 2^180 (every cell CONTRADICTS), the witness-depth
arithmetic, the survival exhibit's defining identity with its strict E2
sandwich, and a runtime cross-check against the canonical evaluator in
L167's landed evidence.

[[wall/wallb/d2_d3/L201_threshold_table/evidence/verify/_index|verify/]]:
Candidate independent verification code: threshold-table independent
anchor/grid reproduction. Deterministic, exact arithmetic, exit 0 = all
named checks pass. The source report was graded void on a reporting-ceremony
omission, so this code carries no tier or refutation warrant unless a
contract-complete pass later adopts it. Distinct wallb_verify2 keeper
legs are now adopted below; adoption is custody only and asserts neither
tier nor refutation.

***

The single `main.py` vendors the trimmed door-3 exact core (the
anchor constructor, the Q[L_q] limit-expression layer with the
certified enclosure ladder, the one-sided correction bounds) — a
fresh re-derivation per the evidence self-containment ruling. The
enclosure 84/53 < L3 < 485/306 is re-proved at every run before any
sign is spent; every grid inequality is an exact rational
comparison on the adverse side (Lemma E1 for the CONTRADICTS
cells, the defining identity plus the E1 sandwich for the survival
exhibit). The mechanical gate imports the canonical evaluator at
runtime from the landed evidence of L167 (custody preserved,
cite-never-copy) and matches window data field by field across all
four families and consecutive odd starts. Runtimes: --quick and
full both ~0.1 s (the full grid is 100 cells of small rationals).
