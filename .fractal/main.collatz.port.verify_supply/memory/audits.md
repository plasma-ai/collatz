---
name: audits
desc: Audit ledger — per-iteration verdicts on the central product.
tags: []
sources: []
created: 2026-08-01T03:21:47Z
updated: 2026-08-01T03:21:47Z
---

# audits

## Claude (Fable 5) — Sat Aug 1 03:21:47 UTC 2026 — 149.1

**Central product:** the verdict-bearing report
`.fractal/main.collatz.port.verify_supply/REPORT.md` (with RECORD.md and the
harness beside it).

**Verdict: REFUTED.**

Reason, precisely: the report's three component-verdict labels for C1/C2/C3
("refuted-as-stated") misapply the charter's verdict vocabulary and override
the seed's explicit (e) disposition. The defect is in the labels alone; the
findings beneath them are sound.

- `wiki/nodes/verify.md` (checklist, "Verdict words spelled in full") defines
  the two words as opposites: refutation-failed = "the claim survived attack";
  refuted-as-stated = "the pinned statement fell". No pinned statement fell:
  the report's own body says the C1 lemma and sharpness "survived", every C2
  count "reproduced", the C3 split "reproduced", and each (d) says the
  mathematical attack failed. My fresh rerun of the preserved harness
  (`tmp/audit/harness_rerun.log`) printed `VERIFY SUPPLY HARNESS: PASS legs=4
  failed=none` with every advertised number reproduced live and every named
  mutation dying (46 coefficient-128 kills; gap-5 DP 1856; gap-7 240 readers;
  designated-only 92 vs 83; nine quantifier-delta heads; both witnesses).
- The seed (NODE.md, "The (e) dependency check") pre-classified exactly this
  situation: "where a consumed row sits at tier 0, say so plainly — the
  commissioning chain classifies." The report said it plainly (correct) and
  then classified it itself by folding it into the verdict word (defect). The
  contract's own escape for classification questions is the dual reading with
  "the commissioning chain classifies". The commissioner commissioned this
  docket knowing L568 sat at tier 0 — under the report's reading the three
  verdicts were predetermined at commissioning, which is absurd.
- The tier-0 facts themselves are CONFIRMED and stay as (e) findings: at
  filing and at this audit's rerun, L568 stands `proved | 0` (no stale mark),
  the endpoint_height_reach reading coordinate is tier-0 author-recorded,
  L582 `proved | 2`, L260/L261 `proved | 2`.

Correction owed (labels only, this seat's pen): C1/C2/C3 component verdicts
become refutation-failed with the part (e) tier-0 dependency finding filed
plainly beside each for the commissioning chain to classify; the echo copies
in RECORD.md, memory/state.md, the report's opening summary, and the three
(d)/one (e) sentences that assert "the dependency attack succeeds / is
decisive / C1 does not pass" are reconciled to the same reading. C4
refutation-failed stands. All (a)-(e) findings, checklist tables, weakest
steps, attacks, and independence facts stand untouched.

**Correction extension.** Applied in full, same step. Defect: three
component-verdict labels ("refuted-as-stated") contradicted the charter's
definition of the word and the seed's (e) disposition, while the bodies
beneath them reported survived attacks. Corrections made: REPORT.md opening
summary reconciled; C1/C2/C3 (d) closing sentences no longer assert a
succeeded/decisive "dependency attack"; C1/C2/C3 (e) conclusions now state
the strict-clause finding with "per the seed, the finding is filed plainly
and the commissioning chain classifies" (C2's also carries the batch-internal
C1 note); the `## Verdicts` section now files refutation-failed on all four
components with the (e) findings beside C1-C3; RECORD.md standing-verdict
list and memory/state.md verdict list reconciled identically. Verified after
correction: zero occurrences of "refuted-as-stated" remain across REPORT.md,
RECORD.md, state.md; the 23 mandated H2 headings are unchanged; no (a)-(e)
finding, checklist row, count, or independence fact was altered. The next
seat's duty: COMMIT's findings radio must carry the corrected verdicts with
the (e) findings named per component.

**Fingerprint.** Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-surface hash: no tracked project diff, no untracked project file
outside the excluded node tree and memory — the verify profile's product
lives under the node's own tree, outside this hash by design). Exact command
run, with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_supply/.fractal/main.collatz.port.verify_supply`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_supply/.fractal/main.collatz.port.verify_supply/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_supply/.fractal/main.collatz.port.verify_supply/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
