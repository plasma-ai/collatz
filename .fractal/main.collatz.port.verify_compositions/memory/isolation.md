---
name: isolation
title: Isolation record (verify blind — carried into the report's independence section)
desc: Baseline isolation facts (four blind checks, inbox seal, artifact extraction) read from command output; later iterations compare against these literals.
tags: []
sources: []
created: 2026-07-31T18:26:39Z
updated: 2026-07-31T18:26:39Z
---

# Isolation record (verify blind — carried into the report's independence section)

Baseline facts, each read from command output at the first PREPARE. Later
iterations re-run the same commands and compare against the literals here;
any drift is an isolation breach — fail-loud stop, radio the commissioning
parent, no self-repair.

**Standing:** every re-run to date matches the baseline literals exactly —
committed-clean/no-merge holds, merge-base unchanged, pin resolves, subs
table empty, inbox still 0 total (no arrival UUIDs to log). The blind holds.

## The four checks

1. **Committed-clean / no merges.** `git status`: clean except the node's own
   seed directory (spawner init output), committed autonomously as
   `604faf75` per the fractal seed exception; no `MERGE_HEAD`
   (`test -f .git/MERGE_HEAD` → "no MERGE_HEAD"); no conflict markers;
   `git log --merges main.collatz.port..HEAD` printed nothing (exit 0).
2. **Merge-base baseline (compare literal hash every iteration).**
   `git merge-base HEAD main.collatz.port` →
   `30cb19ae82bde6635850e2bb28df26d5979295f3`
   — identical to the frozen artifact pin.
3. **Seed pin resolves.**
   `git cat-file -e 30cb19ae82bde6635850e2bb28df26d5979295f3` → exit 0.
   Artifact read from committed bytes only:
   `git archive 30cb19ae82bde6635850e2bb28df26d5979295f3 <the two lead paths>`
   extracted into node `tmp/artifact/` (17 files, both `_index.md` cards and
   their `evidence/` trees present). Never read from any working tree.
4. **Subscription table EMPTY.** `fractal radio subs` initially showed two
   auto-wired rows (sub_id 396 public, 395 outbox, both target
   `main.collatz.port`, created 2026-07-31T18:20:39.918Z). No feed was ever
   read (`feed`/`read --feed` never run); both unsubscribed
   (`fractal radio unsub --node=main.collatz.port --channel=public|outbox`,
   "Removed 1 subscription." each); table now empty (header row only).

## Inbox seal

`fractal radio messages` → 0 unread, 0 total. No arrival UUIDs to log yet.
Seal held: no message opened, replied to, or acted on. Log every later
arrival's UUID here without reading; sole exception KILL/STOP from
`main.collatz.port`.

## Scratch artifact location

Frozen docket bytes live at node `tmp/artifact/math/...` (git-ignored
scratch). Re-extract with the `git archive` command above if tmp is ever
cleaned — never substitute working-tree reads.
