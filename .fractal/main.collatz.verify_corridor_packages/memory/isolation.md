---
name: isolation
desc: PREPARE isolation baseline and current blind checks, with command output.
tags: [isolation, prepare]
sources: []
created: 2026-07-31T14:22:24Z
updated: 2026-07-31T14:22:24Z
---

# isolation

Every later pass re-runs the four checks and compares against this baseline;
the report's Independence section quotes the results as command output.

## Merge-base baseline (invariant hash)

Command: `git merge-base HEAD main.collatz`

```
009a3af42b189bd38eb6cf0a99a102c5c69b9313
```

The merge-base equals the pinned freeze commit itself.

## Current check results

1. **Committed-clean / no merge**: `git status` shows only the untracked
   node directory `.fractal/main.collatz.verify_corridor_packages/`
   (expected — the node's own scaffold); no modified tracked files.
   `git rev-parse -q --verify MERGE_HEAD` exits 1 (no MERGE_HEAD).
   `git log --merges main.collatz..HEAD` prints nothing (exit 0).
2. **Base unmoved**: `git merge-base HEAD main.collatz` printed
   `009a3af42b189bd38eb6cf0a99a102c5c69b9313` — recorded above as the
   baseline for all later iterations.
3. **Seed pin resolves**: `git cat-file -e 009a3af42b189bd38eb6cf0a99a102c5c69b9313`
   exits 0. `git archive 009a3af42b189bd38eb6cf0a99a102c5c69b9313 math/lemmas.md | tar -tf -`
   lists `math/lemmas.md` (exit 0) — pinned bytes readable via archive.
4. **Subscription table**: initially carried two auto-wired rows
   (sub 353 outbox, sub 354 public, both target `main.collatz`, created
   2026-07-31T14:17:04.864Z — node-creation auto-wiring). Inbox showed
   `0 unread (0 total)` and no feed read was ever run (first iteration),
   so no message was consumed through them. Both unsubscribed
   (`fractal radio unsub --node=main.collatz --channel=public|outbox`);
   `fractal radio subs` now prints the empty table (header only).

## Other PREPARE results

- Seed integrity: `grep -rn '{{' <node>/steps/` printed nothing (exit 1).
- Inbox: 0 unread, 0 total — no KILL/STOP, no arrivals to log.
- Budget read back from `config.json`: `max_cost: 150.0`,
  `max_iter_cost: 60.0`, `step_timeout: 90m` — matches the seed.

## 106.2 recheck and custody incident

All four checks re-passed at PREPARE (committed-clean, base unmoved at
`009a3af42b189bd38eb6cf0a99a102c5c69b9313`, pin resolves, subscriptions
empty; inbox 0 unread, 0 total).

Custody incident (EXECUTE, disclosed): three archive queries ran over the
pin's full file-name listing (`git archive <pin> | tar -tf - | grep ...`)
instead of being path-scoped — one hunting the pinch lead's path (printed
nothing), one counting `family_dimension.py` (printed `0`), one hunting
`RESOLUTION.md`/`resolve_r*` existence, which printed three path strings,
two under other nodes' `.fractal` trees:
`.fractal/main.collatz.g1.verify_supply_package/harness/logs/author_resolve_recheck.txt`
and
`.fractal/main.collatz.g2p/plans/2026-07-30T09:11:58.615Z-4.8-post_floor_dock_resolution.md`
(third: `math/g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py`).
No file content was read; no finding, verdict, or claim text of any other
node entered context.  Assessed as a scoping wobble, not a fired harm
trigger; quoted verbatim in the report's Independence addendum and radioed
to the commissioning parent at priority 8 in the same iteration.  Every
other search was path-scoped.
