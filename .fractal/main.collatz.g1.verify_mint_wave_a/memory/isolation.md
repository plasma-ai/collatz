---
name: isolation
desc: Current frozen-artifact isolation record, subscription state, and sealed-inbox UUID inventory.
tags: []
sources: []
created: 2026-07-30T03:20:07Z
updated: 2026-07-30T05:49:35Z
---

# isolation

## Frozen baseline

- The judged branch is `main.collatz.g1`.
- The frozen pin and initial merge-base are both
  `70354aa19b6aa4987e52373e1a79f5f6dce4df49`.
- Judged claim bytes are read only from a `git archive` extraction at that
  pin. The live parent ledger is read only with `git show
  main.collatz.g1:math/lemmas.md`.
- No merge, pull, rebase, or checkout is permitted.

## Current checks

- `git status --short` prints only this verifier's `harness/`,
  `memory/report.md`, and current `plans/` surfaces, pending its authorized
  commit; there are no changes outside the node scope.
- The resolved `MERGE_HEAD` path is absent.
- `git log --oneline --merges main.collatz.g1..HEAD` prints no merge commit.
- `git merge-base HEAD main.collatz.g1` prints the frozen pin.
  `git rev-parse HEAD` prints
  `78a2b8a124a19f2c156932f7b89771905723da6d`; `git rev-parse
  main.collatz.g1` prints
  `50899090312dc8f9b7c58a5a8370ece59bca76c8`. No parent integration entered
  the vehicle.
- The pin resolves as a commit. The fresh 36.3 archive extraction lists the
  exact L598/L597 claim, proof, evidence, and cited-door trees; its sorted
  listing is `../harness/logs/L598_L597_pin_extraction.txt`.
- `fractal radio subs --json` prints `[]`. No subscription has been created.
- The inbox remains sealed. Its only observed unread arrival is UUID
  `89CBF5E6`, from `main.collatz.g1`, priority 6, subject
  `Commissioning: docket #2A (L591,L592,L593,L598,L597) @ pin 70354aa1`.
- The three commissioned PDFs authenticate against the pinned manifest before
  reading. Their 3/3 `OK` output is preserved at
  `../harness/logs/L591_source_authentication.txt`.

The complete current filing-time output is preserved at
`../harness/logs/L598_L597_independence_filing.txt`; the preceding L591 and
L592/L593 filing outputs remain beside it. The docket-closing sanctioned live
ledger read is `../harness/logs/L598_L597_live_ledger_filing.txt`.

***
