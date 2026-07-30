39.1

# L393(a)+(b) verdict pointer

Verdict: **refuted-as-stated**.

- Report:
  `.fractal/main.collatz.verify_l393a/REPORT.md`.
- Decisive derivation:
  `## (c) Weakest steps re-derived` /
  `### 1. The partition and both factorization directions`.
- Exhibited strongest attack:
  `## (d) Strongest attack` /
  `### Named check 2 — both directions of the factorization`.
- Structurally disjoint verdict carrier:
  `.fractal/main.collatz.verify_l393a/scripts/verify_l393_ab.py`.
- Exact normal rerun command and printed output:
  `REPORT.md`, subsection
  `### Structurally disjoint harness: rerun and printed output`.
- Detailed execution ledger:
  `.fractal/main.collatz.verify_l393a/tmp/execute/RECORD.md`.
- Execute-side gate outputs: `wiki update --check` printed nothing to update;
  `wiki lint` concluded no issues (70 advisory notes); `tools reflint` found no
  issues; `tools ledger --check` found the ledger current; the harness reran
  with all instrument checks passing.

Open lifecycle work: attached AUDIT, final COMMIT gates, commit, radio
announcement, and node finish.
