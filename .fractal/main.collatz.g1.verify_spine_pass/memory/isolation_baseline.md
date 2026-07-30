---
name: isolation_baseline
desc: PREPARE isolation checks per iteration, read from command output — the blind's record across iterations.
tags: []
sources: []
created: 2026-07-30T09:26:29Z
updated: 2026-07-30T09:26:29Z
---

# isolation_baseline

Baseline recorded at iteration 44.1 PREPARE (first iteration), every fact
read from command output:

- **Merge-base** `git merge-base HEAD main.collatz.g1` =
  `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` (equals the pinned commit).
  Every later PREPARE re-runs and compares the literal hash — a moved base
  is drift unless the pre-adjudicated cause (outward integration of this
  node's own commits, nothing upstream entered, blind checks green) is
  established by own probes.
- **Committed-clean**: `git status` shows only the untracked node seed dir
  `.fractal/main.collatz.g1.verify_spine_pass/`; no MERGE_HEAD
  (`git rev-parse -q --verify MERGE_HEAD` empty); no conflict markers seen.
- **No merges**: `git log --merges main.collatz.g1..HEAD` printed nothing.
- **Pin resolves**: `git cat-file -e 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`
  exit 0. Artifact to be read only via `git archive` of that pin.
- **Subscriptions EMPTY**: `fractal radio subs` printed the header row only;
  nothing auto-wired, nothing to unsubscribe, nothing consumed.
- **Seed integrity**: `grep -rn '{{' .../steps/` printed nothing (exit 1).

## Inbox seal log (UUIDs only, unread)

- `B2ADA3C7` — from `main.collatz.g1` (commissioning parent), priority 7,
  subject "Commission: spine-pass docket #4 (L577-L580, L428), pin
  3b0c8dd0", arrived 2026-07-30T09:28:25Z. Not KILL/STOP — seal held,
  not opened. Subject matches NODE.md's mission (same docket, same pin).

## Iteration 44.2 re-check (all read from command output)

- Merge-base re-run = `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` — literal
  match to baseline; base unmoved.
- Committed-clean: `git status` = "nothing to commit, working tree clean"
  (44.1's seed dir now committed at `581b496d`); no MERGE_HEAD; merges
  query printed nothing.
- Pin resolves (`git cat-file -e` exit 0); frozen extraction intact at
  `tmp/frozen-3b0c8dd0/`.
- Subscriptions still EMPTY (`fractal radio subs` header row only).
- Inbox unchanged: sole arrival remains `B2ADA3C7`; no new UUIDs; seal held.
- Seed integrity grep printed nothing (exit 1).

***
