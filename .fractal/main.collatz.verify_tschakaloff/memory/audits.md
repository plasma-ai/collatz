---
name: audits
desc: Attached audit verdicts for the Tschakaloff verification commission.
tags: [verification, audit]
sources: []
created: 2026-07-30T14:22:28Z
updated: 2026-07-30T14:22:28Z
---

# audits

## claude-fable-5 — 2026-07-30T14:22:28Z — 52.1

- **Central product:** the contract-complete independent verification report at
  `.fractal/main.collatz.verify_tschakaloff/REPORT.md`, including its
  structurally disjoint keeper leg.
- **Verdict: SURVIVED.**
- **Concrete reason:** Not refuted by this pass. The report contains exactly
  one each of parts (a)--(e) and Independence, all 16 checklist verdicts, the
  live parent-ledger dependency standings, the byte-exact pre-author-audit
  attack inventory, and one fully spelled closing verifier verdict. A fresh
  run under `tmp/audit/` reproduced the report's keeper output byte for byte:
  five seed-collapse cases, 30 integer-form cases, three tail transports, the
  exact power certificate, and `overall_pass=True`. The three named false
  inputs separately printed five collapse failures, one form failure, and a
  false certificate, each with `overall_pass=False`. No claimed attack was
  missing and the load-bearing leg was not insensitive to the tested defects.

- **Audited-state fingerprint:**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`, produced by the exact command:

  ```bash
  NODE_DIR="$PWD/.fractal/main.collatz.verify_tschakaloff"
  MEMORY_DIR="$NODE_DIR/memory"
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
