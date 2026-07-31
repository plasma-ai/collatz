---
name: audits
desc: |
  Attached-audit verdict ledger for this node's iteration products; one entry
  per audited iteration, fingerprint token recorded last.
created: 2026-07-31T16:46:37Z
updated: 2026-07-31T16:46:37Z
---

# audits

## Claude (Fable 5, claude-fable-5) — 2026-07-31T16:46:02Z — 111.1

- **Central product:** the verdict-bearing report `memory/report.md` — Lot A
  claim BARRIER, candidate package verdict **refuted-as-stated** (missing
  docketed `Pi-0-2` preamble; secondary evidence-coverage defect), Lot B
  explicitly pending — with the preserved three-leg harness under
  `memory/harness/` and the two priority-6 verdict deliveries (parent UUID
  `9B000F99`, root copy UUID `5306BF9A`, both spelled in full, report and
  harness paths named).
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason, from my own re-runs and reads:** (1) Contract complete — header
  block with vehicle/pin/rooted paths, independence section with the four
  isolation facts (including the pre-adjudicated outward-merge base move
  `481aa091` → `4c69f8d4`, whose cause I re-probed myself: HEAD is an ancestor
  of the parent, merge `5f2b16df` integrates this node, nothing upstream
  entered), all 8 canonical modes + 8 named patterns as explicit (b) verdicts,
  three (c) re-derivations ((c)(3)'s scaling identity re-checked
  algebraically by hand: `d_{i+1}=(3d_i+1)/2+2^k ε_i` from
  `2b_{i+1}=3b_i+ε_i`), (d) exhibited, (e) matching the live parent ledger
  row-for-row (27 cited rows re-read: tier 1 throughout, L175/L315 tier 2,
  L568 tier 0 under the filed dual reading, zero stale marks). (2) The
  decisive absence finding reproduced on MY OWN fresh `git archive`
  extraction: presence leg PASS with both pinned digests matching; my
  injection control (carrier line appended to `run.log`) exits 1 naming the
  carrier — the leg has a real failing input. My broader independent sweep
  (∀∃, hierarchy, quantifier patterns; context page included) found no
  Pi-0-2 preamble either — the ∀∃ renderings at page lines 83/142–143/223
  are proof-internal formulas, not a preamble; the page's own first-cycle
  record lists the package parts without any such preamble. (3) The scaling
  leg re-ran PASS at the stated bounds (k=1..32, 4096 steps, control prefix
  reproduced); its source confirms pure-integer arithmetic and the claimed
  route disjointness (no `F^k` forward probe). (4) The coverage-mutation leg
  re-ran at full bounds on my extraction: the falsified "exactly six" census
  sentence survived the author driver's PASS — the census clauses are
  unwatched, as the report states; failing input named. (5) Memory wiki lint
  clean; no corpus path touched; radio sent-log shows both deliveries.
- **Nits (not defects):** (b) item "Consequence sentences" says "the
  package's own all-parts sentence" where the enumerating sentence is the
  docket's claim statement, not any sentence on the frozen page — meaning
  recoverable from (a)'s "As docketed". The presence leg's regex is narrower
  than the report's prose scope, but EXECUTE's recorded broader `rg` sweep
  and my independent broader sweep close the gap on the actual pinned bytes.
- **Fingerprint** (recorded after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-blob hash, as the
  claim-bearing corpus surface carries no changes (every write sits under the
  excluded memory/node trees). Exact command run:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_cycle2/.fractal/main.collatz.research.verify_cycle2/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_cycle2/.fractal/main.collatz.research.verify_cycle2/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
