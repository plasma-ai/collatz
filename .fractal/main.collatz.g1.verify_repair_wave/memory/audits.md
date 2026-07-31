---
name: audits
desc: The audit ledger — one verdict entry per iteration on the central product.
tags: []
sources: []
created: 2026-07-30T20:36:12Z
updated: 2026-07-30T20:36:12Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-30T20:36:12Z — 62.1

**Central product:** the verdict-bearing docket-#6 report
`.fractal/main.collatz.g1.verify_repair_wave/REPORT.md` (all four binding
rows L600/L601/L599/L428 refuted-as-stated; s1 spares L578/L579/L580
refutation-failed; s2/s3 handed up by name), with the preserved harness
`harness/` and the report-ready radio `0A999CA2`.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts, never the record's self-assessment:

- Contract: all 45 mandated headings present in the exact order; (a)-(e)
  per claim; all 16 checklist items (8 canonical modes + 8 named patterns)
  verdict-per-item against the pinned `wiki/nodes/verify.md` text, with the
  two pointed-elsewhere disciplines filed outside the (b) line items;
  verdict words spelled in full throughout; header block and independence
  section complete (four isolation facts from command output, inbox UUID
  `7069B892` logged unread, subscriptions `[]`).
- Law: the L599/L428 (e)-refutations rest on the pinned contract sentence
  "a tier-0 load-bearing citation fails the claim's audit outright" — read
  verbatim at the pin; the L428 dual reading and the cited-before-citing
  batch rule are applied exactly as written.
- Facts re-verified fresh in `tmp/audit/`: frozen L599 card declares
  `depends_on: [L527, L577, L578, L579, L379]` with L578(a)-(d)/L579(vi)
  statement imports; frozen L428 card declares L579 and "FRAGMENT IN HAND
  (L579, unconditional, fence-free)" at `_index.md:63`; live parent ledger
  (`git show main.collatz.g1:math/lemmas.md`) has L578/L579/L580 at
  numeric cell 0, all other cited premises at 1 (L315 at 2), the only
  `stale` marks on uncited L302/L303; `tmp/pin` bytes byte-match
  `git show` at the pin for the four key files.
- Load-bearing attacks reproduce under my own fresh runs:
  `surface_attacks.py` → L600 stale excised clause found AND four false
  3-adic rows + two false access rows accepted under exit 0 `ALL CHECKS
  PASS`; L601 reversed samples decreasing yet "rising without bound"
  survives under exit 0. `disjoint_docket.py --claim L600` → PASS with 12
  boundary-family rows and named failing input (q=5→69 rejected). Fresh
  outputs in `tmp/audit/surface_attacks.json`, `tmp/audit/L600_disjoint.json`.
- Report-killer hunt: no claimed-but-unexhibited attack found (every
  refutation leg reproduces or is confirmed from frozen bytes + live
  ledger); no decoration verdict-leg found (failing inputs named per leg;
  the frozen print-only legs are themselves the finding, not the harness).
- Radio trail: findings `ABF68F2E`, `F8AE7EE2`, `C63FC8C0`, `8F4E0449`,
  `45AF703F` (priority 9) and report-ready `0A999CA2` (priority 7, all
  seven verdicts in subject) all present in the sent listing.

Minor non-verdict observations for the next PLAN: the report's closing
UUID list omits `8F4E0449` (present in the sent listing and the record);
the spine_pass report of record was read at
`.fractal/main.collatz.g1.verify_spine_pass/report/verdict_report.md`
(the seed's `REPORT.md` name differs — the report states what it read).
Neither affects any verdict.

**Fingerprint:** recorded in the addendum below, after all writes.

### Fingerprint addendum (last write)

Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
empty-input hash — the claim-bearing corpus surface outside memory and the
node tree is untouched, as the verify profile requires; the report and
harness live under the node's own tree, outside this hash by design).
Exact command run:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_repair_wave/.fractal/main.collatz.g1.verify_repair_wave; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_repair_wave/.fractal/main.collatz.g1.verify_repair_wave/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_repair_wave/.fractal/main.collatz.g1.verify_repair_wave/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
