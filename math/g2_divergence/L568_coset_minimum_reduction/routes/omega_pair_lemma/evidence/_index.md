---
name: g2_divergence/L568_coset_minimum_reduction/routes/omega_pair_lemma/evidence
desc: |
  One self-contained exact driver: the complete 91-pair base
  spectrum at (19,12) reproducing the corrected five-event wrap
  catalog; the deep-half strata battery (breadth pairs plus the
  678-row c=4 deepening) re-runs from util/.  main.py pins the
  catalog.
tags: []
sources: []
created: 2026-07-31T09:20:00Z
updated: 2026-07-31T09:20:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/omega_pair_lemma/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/omega_pair_lemma/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/omega_pair_lemma/evidence/main.py|main.py]]: Entry point: rebuilds the (19,12) dlog table, verifies the
14-member census, computes all 91 minimal-direction pair wraps,
and exits 0 only if the wraps <= 2^20 are exactly
{5, 7, 481, 42805, 229857} at their recorded gaps.

***

`main.py` is self-contained, stdlib-only, exact integer arithmetic: it
certifies ord_{7153}(2) = 1705, rebuilds the full dlog table, checks
every recorded census member lies in <2>, and recomputes the complete
91-pair minimal-direction wrap spectrum, exiting 0 only on the exact
five-event catalog -- the recorded falsification of the three-event
prefix is thereby pinned as reproducible arithmetic.

- `util/probe.py` / `util/verify.py` -- the strata breadth battery over
  the inventoried pair corpus (failure pairs of the four two-root
  cells, the explicit (46,29) classes, the minimal-deep principal
  censuses through (149,94), the complete base hover census):
  near-gap/smooth/rough-far tagging with Pohlig-Hellman dlogs at the
  huge cells, witness-prime nonsmoothness certificates, and the
  factor-2 lift-sensitivity mutation; the verifier recomputes every
  tag independently.  Regenerate-on-demand.
- `util/crosscheck.py` -- direct integer verification of the two large
  base events (42805 and 229857) with no dlog machinery.
- `util/extract_c4_inputs.py`, `util/deepen_c4.py`, `util/verify_c4.py`
  -- the complete c = 4 deepening (678 rows) and its independent
  verifier.  Regenerate-on-demand; outputs are never committed.
