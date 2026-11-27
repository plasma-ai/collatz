---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence
desc: |
  Exact finite controls for L786: the carry automaton of the rows x and
  T(x) at the four parity pairs and its six-zero reset, its alignment
  with the bits of T(x) and T(T(x)) for x up to 4096, exact odd segments
  of repunit blocks at k=5, 7, 9 and odd runs of 2^(m+2)z-1 for m up to
  16; controls, not the written proof's argument or the theorem.
  verify/ holds the whole-statement fidelity audit and a clean gate.
tags: []
sources: []
created: 2026-10-21T00:45:00Z
updated: 2026-11-11T18:08:17Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity/evidence

[[theory/g2_divergence/L786_local_row_storage_rigidity/_index|..]]

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/_index|verify/]]: Independent verification records for L786: statement_fidelity/ holds the
whole-statement fidelity audit of `Collatz.L786.claim` as of
2026-11-04T22:23:03Z -- the reviewer's report (verdict refutation-failed)
and the separate grader's grade (PASS, tier 2 asserted), by fresh-context
reviewers identified by role and model, with their assignments;
clean_gate/ holds the non-author clean gate of 2026-11-04 of that tree,
which the L12 and L760 records cite as well.

***

Run `uv run --no-sync python
wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py`
from the repository root. The program uses exact integers, writes no files,
and exits nonzero on a failed check, including under `python -O`.
Its header states the finite ranges and runtime. Omitted-carry and changed
endpoint controls test that the alignments can fail.
`verify/` holds the independent verification records: the whole-statement
fidelity audit of `Collatz.L786.claim` and the non-author clean gate of
2026-11-04.
