---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence
desc: |
  Exact finite checks of the synchronizing two-row carry graph,
  its literal integer alignment, and the two orbit families in
  L786. Averaging limits and arbitrary-radius rigidity remain
  the written proof's obligations, not enumeration claims.
tags: []
sources: []
created: 2026-10-21T00:45:00Z
updated: 2026-10-21T00:46:17Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity/evidence

[[theory/g2_divergence/L786_local_row_storage_rigidity/_index|..]]

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python
wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py`
from the repository root. The program uses exact integers, writes no files,
and exits nonzero on a failed check, including under `python -O`.
Its header states the finite ranges and runtime. Omitted-carry and changed
endpoint controls test that the alignments can fail.
