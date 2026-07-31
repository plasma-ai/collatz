---
name: isolation
title: Isolation record (verify blind; facts read from command output)
desc: Command-backed freeze, merge, subscription, inbox, and archive facts for the keyhole-renderings verification report.
tags: []
sources: []
created: 2026-07-31T11:38:37Z
updated: 2026-07-31T11:38:37Z
---

# Isolation record (verify blind; facts read from command output)

Every fact below was read from command output, never recollection. This page is
the command-backed source for the report's `## Independence` section.

## Merge-base of record

```
$ git merge-base HEAD main.collatz.port
fefd0171547395d888c6c7c82e43a5f1462ac5a1
```

The base equals the frozen artifact's pin: the verifier branch forks at the
pinned commit itself.

## Pre-attack committed-clean / no-merge evidence

- `git status` → "nothing to commit, working tree clean" (branch
  main.collatz.port.verify_renderings).
- `git rev-parse -q --verify MERGE_HEAD` → exit 1 (no MERGE_HEAD).
- `git log --merges main.collatz.port..HEAD` → prints nothing (no merge
  commits on this branch).
- No conflict markers in this worktree's own files (git status clean is the
  governing check; a filename-only scan hit other nodes' committed docs and
  `wiki/math_authoring.md`, which contain literal marker strings as content —
  not conflicts here).

## Seed pin

- `git cat-file -e fefd0171547395d888c6c7c82e43a5f1462ac5a1` → exit 0 (pin
  resolves).
- Artifact read discipline: committed bytes only, via
  `git archive fefd0171547395d888c6c7c82e43a5f1462ac5a1` extracted into node
  tmp scratch — never any working tree. The exact extraction was
  `git archive fefd0171547395d888c6c7c82e43a5f1462ac5a1 math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_coordinate_intrinsics | tar -x -C .fractal/main.collatz.port.verify_renderings/tmp/execute/artifact_reextract`.
  A recursive byte comparison against the PREPARE extraction printed no
  differences; the fresh archive contained twelve files.

## Subscription independence

- `fractal radio subs` at first PREPARE showed two auto-wired subscriptions:
  sub_id 326 (main.collatz.port / public), sub_id 325 (main.collatz.port /
  outbox), created 2026-07-31T11:27:42Z.
- Both unsubscribed immediately ("Removed 1 subscription." x2) BEFORE any
  feed listing or read — zero feed messages consumed through them.
- `fractal radio subs` after → empty table (header row only).

## Inbox blindness

- `fractal radio messages --all --json` → `[]` at every seat of the verdict
  iteration — PREPARE, PLAN, EXECUTE, AUDIT, and COMMIT alike. Zero inbox
  arrivals across the whole blind window: no arrival UUIDs exist. The seal
  held from init through verdict filing.

## Seed integrity

- `grep -rn '{{' <node>/steps/` → no output, exit 1 (no unfilled slots).
