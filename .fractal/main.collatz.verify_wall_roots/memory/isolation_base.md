---
name: isolation_base
desc: ...
tags: []
sources: []
created: 2026-07-29T11:38:41Z
updated: 2026-07-29T11:38:41Z
---

# isolation_base

merge-base HEAD main.collatz (iteration 1, 2026-07-29T11:05Z): 5a653c701af5d55cf8c7e46b001febf8b2d43c72

## Iteration 7.2 PREPARE observation (2026-07-29T11:41Z) — NOT a re-record

merge-base HEAD main.collatz re-run prints 9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba
— literal hash differs from the iteration-1 baseline above → failed check, filed
fail-loud as ISOLATION BREACH per profile; radioed parent (msg DC55338E, prio 9).
Cause read from command output: main.collatz tip 2a737a8 is
"merge main.collatz.verify_wall_roots" — the parent absorbed this node's OWN init
commit 9e55073 (outward integration); 8cbc883 (iter 7.1) is NOT an ancestor of
main.collatz. Worktree itself uncontaminated: status committed-clean, no
MERGE_HEAD, `git log --merges main.collatz..HEAD` empty, pin 5a653c70 resolves,
subscription table empty, inbox 0 arrivals. Baseline line above left untouched;
reset-versus-proceed is the commissioner's call.
