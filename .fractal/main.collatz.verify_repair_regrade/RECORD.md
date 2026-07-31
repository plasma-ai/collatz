# Verification record

- Frozen commit:
  `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
- Main report:
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md`.
- Lot 1 (`floor_forced_word_law`): verdict `refuted-as-stated`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 1: floor_forced_word_law`, especially
  `### (d) Strongest attack` and `### Verdict`. Runnable independent leg:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py`; exact
  command:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py`.
  All seven required subsections are closed.
- Lot 2 (`dual_completion_demand_law`): verdict `refutation-failed`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 2: dual_completion_demand_law`, especially
  `### (d) Strongest attack` and `### Verdict`. Runnable independent leg:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot2/verify.py`; exact
  command:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot2/verify.py`.
  The eight frozen mutation witnesses have a separate runnable provenance
  producer at
  `.fractal/main.collatz.verify_repair_regrade/harness/lot2/teeth_rerun.py`;
  its exact command is recorded beside the byte-matching output block in
  REPORT subsection (f).
  All seven required subsections are closed; the commissioned fourth-lane
  proof re-audit is explicitly recorded as not applicable.
- Lot 3 (`band_to_digit_transfer`): verdict `refuted-as-stated`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 3: band_to_digit_transfer`, especially
  `### (c) Weakest steps re-derived`, `### (d) Strongest attack`, and
  `### Verdict`. Runnable independent leg:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot3/verify.py`; exact
  command:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot3/verify.py`.
  It gives the exact resonant-\(\theta\) counterexample, the corrected cap
  control, and the family-to-member countercontrol. All seven required
  subsections are closed.
- Lot 4 (`repetition_length_rigidity`): verdict `refuted-as-stated`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 4: repetition_length_rigidity`, especially
  `### (c) Weakest steps re-derived`, `### (d) Strongest attack`, and
  `### Verdict`. Runnable independent leg:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot4/verify.py`; exact
  command:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot4/verify.py`.
  The exact dyadic-cylinder law and candidate controls survived, but the
  pinned page and evidence card say the aggregate driver runs three legs
  while its fresh frozen run executes four. All seven required subsections
  are closed.
- Lot 5 (`escape_time_complexity_floor`): verdict `refuted-as-stated`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 5: escape_time_complexity_floor`, especially
  `### (c) Weakest steps re-derived`, `### (d) Strongest attack`, and
  `### Verdict`. Runnable independent legs:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py` and
  `.fractal/main.collatz.verify_repair_regrade/harness/lot5/probe_frozen_cap.py`;
  exact primary command:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py`.
  The mathematical floor and corrected cap survived, but the frozen
  unfenced `kappa_floor(2,10000)` silently returns 4097 instead of the exact
  17093. All seven required subsections are closed.
- Lot 6 (`mechanism_reach_ceiling`): verdict `refuted-as-stated`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 6: mechanism_reach_ceiling`, especially
  `### (c) Weakest steps re-derived`, `### (d) Strongest attack`, and
  `### Verdict`. Runnable independent leg:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot6/verify.py`;
  the exact primary and red commands are in
  `.fractal/main.collatz.verify_repair_regrade/harness/lot6/README.md`.
  The rate ceiling survived; the real-log domain fence and exact-only evidence
  claim did not. All seven required subsections are closed.
- Lot 7 (`L583/L584 remint pair`): verdict `refuted-as-stated`; see
  `.fractal/main.collatz.verify_repair_regrade/REPORT.md` section
  `## Lot 7: L583/L584 remint pair`, especially
  `### (c) Weakest steps re-derived`, `### (d) Strongest attack`, and
  `### Verdict`. Runnable independent leg:
  `.fractal/main.collatz.verify_repair_regrade/harness/lot7/verify.py`;
  the exact primary, red, and mutation commands are in
  `.fractal/main.collatz.verify_repair_regrade/harness/lot7/README.md`.
  The repaired mathematical core and distinct pair ids survived; evidence
  identity/coverage/gating and the L346 dependency listing did not. All seven
  required subsections are closed.
- Cross-lot carrier/citation consistency is closed in REPORT section
  `## Cross-lot citation consistency`; runnable pointer check:
  `.fractal/main.collatz.verify_repair_regrade/harness/crosslot/check.py`.

The detailed append-as-run ledger for this detached step is
`.fractal/main.collatz.verify_repair_regrade/tmp/execute/RECORD.md`.
