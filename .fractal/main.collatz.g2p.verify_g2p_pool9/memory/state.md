---
name: state
desc: Standing rules and current isolation facts for this sealed verifier node.
tags: []
sources: []
created: 2026-08-01T02:34:29Z
updated: 2026-08-01T02:34:29Z
---

# state

## Standing rules

- PREPARE order of acts, every iteration: (1) read this page's standing
  rules, (2) `fractal node list` and identify ACTIVE children — both
  BEFORE any git command beyond recording the PRE_MERGE hash. This node
  is a 0/0/0 leaf verifier: no children will ever exist, and NO merge is
  ever performed (sealed-verifier isolation — the frozen artifact is the
  world judged).
- SEALED-VERIFIER FENCE: path-scoped searches only — no repo-wide
  rg/grep; no unfiltered process listings (ps/top/pgrep); no unscoped
  LISTING greps (sibling filenames are seeded surfaces). A breached
  fence is an isolation stop: record, radio commissioner priority 8,
  stop.
- Inbox sealed until the verdict files: list metadata only, log UUIDs,
  never read bodies; sole exception KILL/STOP from `main.collatz.g2p`.
- No subscriptions before the verdict files.
- Read the frozen artifact from committed bytes only
  (`git show d89c1ec9:<path>` / `git archive d89c1ec9`), never a
  working tree.
- Dependency check at verdict-filing time reads
  `git show main.collatz.g2p:math/lemmas.md` (read-only, never merge).
- No `math/`, `wiki/`, `helm/` writes ever; report lives on this node's
  seed pages + scratch; findings route by radio.
- Outbox liveness: one line per COMMIT, progress only, no findings
  detail before the verdict files.
- Commit authorization: commits on this branch at COMMIT step and
  mid-iteration when a step calls for it; never push.

## Current isolation facts

- Merge-base invariant: `git merge-base HEAD main.collatz.g2p` prints
  `d89c1ec9aba791c8e7fdc355204e46a030fc7fde`, a literal match to the
  first recorded isolation hash. The current committed head differs only by
  this node's own completed-lot filing.
- Committed-clean at the latest PREPARE check: `git status --porcelain=v1`
  empty; `git rev-parse -q --verify MERGE_HEAD` exit 1;
  `git log --merges main.collatz.g2p..HEAD` printed nothing.
- Pin resolves: `git cat-file -e d89c1ec9…` exit 0; archive extraction
  streams (`git archive d89c1ec9… | tar -t`).
- Subscriptions: two auto-wired parent rows found before node start,
  ZERO messages consumed, both unsubscribed pre-mission;
  `fractal radio subs` prints an empty table at every later check.
- Inbox metadata: 0 total at every check — no UUIDs to log; zero bodies read.
- Seed integrity: `grep -rn '{{' <node>/steps/` printed nothing
  at the latest PREPARE check.
- Docket pin: commit `d89c1ec9aba791c8e7fdc355204e46a030fc7fde` on
  `main.collatz.g2p`; five lots per NODE.md. Lots (a), (b), and (c) are
  filed `refuted-as-stated`; lots (d)–(e) remain (see `docket.md`).

***
