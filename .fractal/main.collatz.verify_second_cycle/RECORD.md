# Adjudication record

- **Lot 1 — L683:** `REPORT.md`, section “Lot 1 — L683 (Garcia–Tal FLOOR)”.
  Verdict: **refutation-failed**. Structurally disjoint leg:
  `harness/lot1_l683/check.py`; exact passing output:
  `tmp/execute/lot1_l683_pass.txt`; executed failing-input output:
  `tmp/execute/lot1_l683_negative_controls.txt`.
- **Lot 2 — L582:** `REPORT.md`, section “Lot 2 — L582 (finite-word
  convergent completion)”. Verdict: **refutation-failed**. Structurally
  disjoint leg: `harness/lot2_l582/check.py`; exact passing output:
  `tmp/execute/lot2_l582_pass.txt`; executed failing-input output:
  `tmp/execute/lot2_l582_negative_controls.txt`.
- **Lot 3 — L581 principal implication:** `REPORT.md`, section “Lot 3 — L581
  principal implication only”. Verdict: **refutation-failed**. Structurally
  disjoint leg: `harness/lot3_l581/check.py`; exact passing output:
  `tmp/execute/lot3_l581_pass.txt`; executed failing-input output:
  `tmp/execute/lot3_l581_negative_controls.txt`.
- **Out-of-scope frozen-surface defects reported:** L581 `_proof.md:23-24`
  needs `S >= nu/3` at `nu=0`; L581 `evidence/_index.md:38` says `15/15`
  although the fresh whole-run output has 14 `[PASS]` lines. Neither changes
  the scoped principal implication.
- **Open in binding order:** Lot 4 L594; Lot 5 L596; Lot 6 repaired Lemma-SZ
  bridge in L576.
- **45.2 isolation stop:** before any new verdict landed, a broad frozen-archive
  search printed snippets from first-cycle `verify_mint_wave_b` plan/report/
  harness surfaces. That violates the iteration's no-first-cycle-read fence.
  Lots 4–6 remain unadjudicated and require a replacement vehicle. Incident
  details and the exact command are in `tmp/execute/RECORD.md`; priority-8
  commissioner notice: radio UUID `3A5B127E`.
