---
name: isolation_checks
desc: Command-read isolation facts for the three-lot verification docket.
tags: []
sources: []
created: 2026-07-30T15:53:27Z
updated: 2026-07-30T16:55:14Z
---

# isolation_checks

Baseline recorded at iteration 54.1 PREPARE; later iterations re-run and
compare literal hashes. All values below read from command output, never
recollection.

## Iteration 54.1 (first iteration)

- Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1, no
  matches). No unfilled commissioning slots.

- Committed-clean: `git status` shows no modified tracked files, no
  `MERGE_HEAD`, no conflict markers. Sole untracked entry is
  `.fractal/main.collatz.research.verify_weld_wave/` — this node's own
  seed/write surface, present since spawn (matches the spawn-time status
  snapshot). No foreign edits.

- No merge commits: `git log --merges main.collatz.research..HEAD` printed
  nothing (exit 0).

- Merge-base (BASELINE, literal hash):
  `git merge-base HEAD main.collatz.research` =
  `89da162e0e860cd1f33198fa0d9eb0bb927b322a`
  (equals the frozen-artifact pin; HEAD also at
  `89da162e0e860cd1f33198fa0d9eb0bb927b322a` — no local commits yet).

- Seed pin intact: `git cat-file -e 89da162e0e860cd1f33198fa0d9eb0bb927b322a`
  succeeded (PIN_RESOLVES).

- Artifact read from committed bytes:
  `git archive 89da162e0e860cd1f33198fa0d9eb0bb927b322a <lot paths> | tar -x`
  into `tmp/pin/` succeeded (ARCHIVE_EXTRACT_OK); all three lot `_index.md`
  pages and evidence homes present under `tmp/pin/`.

- Subscription table EMPTY: `fractal radio subs` printed the CSV header
  only — no rows, nothing auto-wired, nothing consumed.

- Inbox at PREPARE: `fractal radio messages` → 0 unread (0 total). No
  arrival UUIDs to log this iteration. Seal intact — nothing opened, read,
  or replied to.

## Pre-delivery recheck

- Parent HEAD was `84404add41d6e05ae261a65ae2db6d8741db8acd`; its committed
  `math/lemmas.md` SHA-256 remained
  `c22b22d431c4c5b945d5a9d388b63a43794cf300e44b2b4f1a90ec7712f66046`.

- `HEAD` and `git merge-base HEAD main.collatz.research` both remained the
  frozen pin `89da162e0e860cd1f33198fa0d9eb0bb927b322a`; the pin still
  resolved with `git cat-file -e`.

- `fractal radio subs` again printed its header only. The sealed metadata
  listing again printed `0 unread (0 total)` and `[]`; there were no arrival
  UUIDs.

- `git status` still showed no path outside this node's own seed. The committed
  artifacts used for the report remained the archive extracted directly from
  the frozen pin.
