---
name: isolation
desc: |
  Command-read blind-state facts for the frozen Zone-II verification vehicle.
tags: []
sources: []
created: 2026-07-31T01:05:04Z
updated: 2026-07-31T01:05:04Z
---

# isolation

Node: `main.collatz.port.verify_zone_ii`, a verify-profile blind leaf.
Frozen artifact: branch `main.collatz.port`, pin
`8c826aa4b8410e5b7d226684be1f33d2228056a4`.

## Vehicle

- `git rev-parse HEAD`:
  `8c826aa4b8410e5b7d226684be1f33d2228056a4`.
- `git merge-base HEAD main.collatz.port`:
  `8c826aa4b8410e5b7d226684be1f33d2228056a4`.
- Parent reference at verdict filing:
  `0ce87e9bc90befd348c97ef86544552f85121948`.
- `git status --porcelain` shows only the node's own untracked seed directory.
  There are no unmerged paths, no branch merge commits, and no `MERGE_HEAD`.
- The pin resolves as a commit.

## Frozen input

The subject was extracted only with `git archive` from the pin. A fresh
nine-file extraction was compared byte-for-byte against `git show PIN:path`;
the printed result was `compared=9 mismatches=0`.

## Blindness

- `fractal radio subs` prints the CSV header only: subscription table empty.
- `fractal radio messages --all --csv` prints the header only: no arrivals.
- Inbox UUIDs: `[]`.
- No KILL/STOP directive was received or opened.

The report carrying these facts is
`.fractal/main.collatz.port.verify_zone_ii/memory/report.md`.
