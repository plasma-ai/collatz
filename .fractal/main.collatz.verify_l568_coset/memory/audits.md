---
name: audits
title: audits
desc: Audit-seat verdict ledger for this node's iterations.
tags: []
sources: []
created: 2026-07-30T19:45:45Z
updated: 2026-07-30T19:45:45Z
---

# audits

## claude-fable-5 — 2026-07-30T19:45:45Z — 59.1

**Central product:** the verdict-bearing verification report at
`.fractal/main.collatz.verify_l568_coset/REPORT.md` (verdict
`refuted-as-stated` on L568 as pinned at
`363fde285d4b853069cfe1c820ea5d7b50278498`), with `RECORD.md` pointer and the
structurally disjoint harness at `harness/main.py`.

**Verdict: SURVIVED** — not refuted by this pass, never "verified".

Concrete grounds, each re-checked by this seat from the artifacts, never the
record's self-assessment:

- Contract completeness: header block (vehicle, branch, pin, rooted paths
  read) present; all seven mandated `##` sections present; (b) covers all 8
  canonical modes and all 8 named patterns item by item with not-applicable
  filed as verdicts; the two pointed-elsewhere disciplines checked under
  their home pages and filed separately; three weakest steps re-derived;
  verdict word spelled in full throughout; consumer interfaces quoted, not
  adjudicated; Independence carries the four PREPARE isolation results as
  command output plus the subscription forensics and empty inbox log.
- Load-bearing byte facts re-read from the pin by this seat: the frozen
  `statement:`'s FINITE DATA clause carries only `b = 0, doubling,
  [0, 200000), nine-rung` (no chain-head/dedup/per-prime words), while
  `doors/windowed_table_pass/_index.md` asserts "The statement's pinned form
  fixes the shape (offset-windowed, chain-deduped, per-prime family,
  index-carrying, least chain heads)"; `convention_audit.py:117` requires the
  literal "the odd elements below D/2" and the pinned card contains zero
  occurrences of it (grep count 0), so the aggregate fails at the pin by
  construction; `evidence/main.py` says "exact integer arithmetic in every
  verdict" (line ~39) while computing `int(math.log2(d_mod / m_c))` (line
  ~137) — the adjacent integer bracket protects the Boolean, the description
  sentence is false.
- Fresh re-runs in `tmp/audit/` by this seat, judged on printed output
  produced now: the verdict-carrying disjoint harness at its stated rerun
  command (sole deviation: `--output` redirected to
  `tmp/audit/disjoint_results_audit.json` to preserve EXECUTE's artifact)
  printed the identical dictionary sweep (13230 unit pairs, 909774 period
  digits, 227902 maximal runs), all 18 identical exact cells, the identical
  six filter exhibits, `MUTATION_CONTROL PASS` (rejects expected minimum 40
  against independently recomputed 39), `L568_DISJOINT_REPRODUCTION PASS`,
  exit 0 (`tmp/audit/disjoint_run_audit.txt`); the frozen aggregate re-run
  with the README arguments printed `AssertionError: missing frozen
  convention pin: chain-head section` at `convention_audit.py:117` and
  exited 1, exactly as the report records.
- Report-killer hunt: no claimed-but-unexhibited attack found — every attack
  sentence in (d) carries exact integers and reproduced; no tautological leg
  found — each harness leg prints its failing-input schema and the live
  mutation control demonstrates the table leg can fail.
- No tracked-file label correction needed: this node's tracked surfaces make
  no claim the verdict contradicts; the refuted row's own `proved` label
  lives in `math/`, which is the claim owner's pen and outside a verify
  steward's writable surface — the report records the repair shape instead.

Audited-state fingerprint (recorded after all writes; command run from the
repo toplevel exactly as below):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l568_coset/.fractal/main.collatz.verify_l568_coset/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l568_coset/.fractal/main.collatz.verify_l568_coset/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
claim-bearing corpus surface outside the node tree and memory is untouched,
exactly as a verify steward's must be; the report and harness live under the
node's own tree, outside this hash by design, their post-audit integrity the
commissioner's to grade).
