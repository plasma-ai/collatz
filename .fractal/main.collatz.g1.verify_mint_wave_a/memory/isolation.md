---
name: isolation
desc: Current frozen-artifact isolation record, subscription state, and sealed-inbox UUID inventory.
tags: []
sources: []
created: 2026-07-30T03:20:07Z
updated: 2026-07-30T04:32:00Z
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

- `git status --short` prints only this verifier's own seed tree, pending its
  authorized commit; there are no changes outside the node scope.
- `.git/MERGE_HEAD` is absent.
- `git log --merges main.collatz.g1..HEAD` prints no merge commit.
- `git merge-base HEAD main.collatz.g1` prints the frozen pin.
  `git rev-parse HEAD` prints
  `2b11cc20e585c084cf812c1844a163b406e7e256`, the vehicle's prior committed
  L591 filing; no parent integration entered it.
- The pin resolves as a commit. Its archive lists the exact L592
  `_index.md`, `_proof.md`, and two evidence legs, plus the exact L593
  `_index.md` and evidence tree.
- `fractal radio subs --json` prints `[]`. No subscription has been created.
- The inbox remains sealed. Its only observed unread arrival is UUID
  `89CBF5E6`, from `main.collatz.g1`, priority 6, subject
  `Commissioning: docket #2A (L591,L592,L593,L598,L597) @ pin 70354aa1`.
- The three commissioned PDFs authenticate against the pinned manifest before
  reading. Their 3/3 `OK` output is preserved at
  `../harness/logs/L591_source_authentication.txt`.

The complete current filing-time output is preserved at
`../harness/logs/L592_L593_independence_filing.txt`; the preceding L591
filing output remains beside it.

***
