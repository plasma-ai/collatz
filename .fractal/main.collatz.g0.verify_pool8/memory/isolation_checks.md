---
name: isolation_checks
desc: Per-iteration isolation-fence check results (command output, verbatim) for the report's independence section.
tags: [independence]
sources: []
created: 2026-07-31T06:54:03Z
updated: 2026-07-31T07:36:00Z
---

# isolation_checks

The verify isolation fence, checked each PREPARE from command output. The
report's independence section is assembled from these rows.

## Standing identities

- Branch: `main.collatz.g0.verify_pool8`; parent: `main.collatz.g0`.
- Frozen artifact (the world judged): `5204a79cc259b282121763f233f2bc7486dde708`
  (the 2.13 REVIEW filing on `main.collatz.g0`) — per NODE.md mission text.
  All lot reads go through `git archive 5204a79c...`, never a working tree.
- Merge-base recorded at iteration 1: `5204a79cc259b282121763f233f2bc7486dde708`
  (equals HEAD and the frozen artifact — the branch was cut at the freeze).
  Every later iteration compares its re-run against this literal hash.

## Seed pin discrepancy (noticed iteration 1, non-blocking)

The PREPARE profile's pin slot names `f5846e4a723a0204af3de740b1ea7deb75f726ec`
(the 2.10 REVIEW commit) as "the frozen artifact's pinned commit"; the mission
text pins `5204a79cc259b282121763f233f2bc7486dde708` (2.13 REVIEW). Both
resolve; `f5846e4a` is an ancestor of `5204a79c`; the docket's lots (the
carry_collapse package, the 2.13 L618 evidence repairs, the m=2 verdicts
section) exist only at `5204a79c`, whose commit subject matches the mission's
description exactly. The mission governs: the artifact is `5204a79c`. Likely a
stale fill carried from an earlier pool's seed. Parent notified by radio
(non-blocking notice); both pins checked each iteration anyway.

## Iteration 1 (2026-07-31T06:54Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status` | clean except untracked `.fractal/main.collatz.g0.verify_pool8/` (the node's own scaffolding); no MERGE_HEAD; no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` (recorded; first iteration) |
| Seed pin resolves | `git cat-file -e f5846e4a...` | resolves (2.10 REVIEW commit; ancestor of the artifact) |
| Artifact pin resolves | `git log -1 5204a79c...` | resolves; subject = the 2.13 REVIEW filing |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows, nothing auto-wired to unsubscribe |
| Inbox | `fractal radio messages` | 0 unread, 0 total — no arrivals to log |

All checks pass. No isolation breach. The blind holds.

## Iteration 2 (2026-07-31T07:36Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status --porcelain` | empty (iteration 1's scaffold now committed at 0ff6bf43); MERGE_HEAD absent (`git rev-parse -q --verify MERGE_HEAD` exit 1); no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` — literal match with the iteration-1 recorded hash |
| Seed pin resolves | `git cat-file -e f5846e4a...` | exit 0, type commit (known stale fill, see discrepancy note above) |
| Artifact pin resolves | `git cat-file -e 5204a79c...` | exit 0, type commit |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK (exit 0) |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows |
| Inbox | `fractal radio messages` | 0 unread, 0 total — no arrivals to log; seal holds |

All checks pass. No isolation breach. The blind holds.

## Iteration 4 (2026-07-31T09:04Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status --porcelain` | empty (exit 0); MERGE_HEAD absent (`git rev-parse -q --verify MERGE_HEAD` exit 1); no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing (exit 0) |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` — literal match with the iteration-1 recorded hash |
| Seed pin resolves | `git cat-file -e f5846e4a...` | exit 0 (known stale fill, see discrepancy note above) |
| Artifact pin resolves | `git cat-file -e 5204a79c...` | exit 0 |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK (exit 0) |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows |
| Inbox | `fractal radio messages` | 0 unread, 0 total — no arrivals to log; seal holds |

All checks pass. No isolation breach. The blind holds.

## Iteration 3 (2026-07-31T08:15Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status --porcelain` | empty; MERGE_HEAD absent (`git rev-parse -q --verify MERGE_HEAD` exit 1); no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing (exit 0) |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` — literal match with the iteration-1 recorded hash |
| Seed pin resolves | `git cat-file -e f5846e4a...` | exit 0 (known stale fill, see discrepancy note above) |
| Artifact pin resolves | `git cat-file -e 5204a79c...` | exit 0 |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK (exit 0) |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows |
| Inbox | `fractal radio messages` | 0 unread, 0 total — no arrivals to log; seal holds |

All checks pass. No isolation breach. The blind holds.

## Iteration 5 (2026-07-31T09:40Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status --porcelain` | empty (exit 0); MERGE_HEAD absent; no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing (exit 0) |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` — literal match with the iteration-1 recorded hash |
| Seed pin resolves | `git cat-file -e f5846e4a...` | exit 0 (known stale fill, see discrepancy note above) |
| Artifact pin resolves | `git cat-file -e 5204a79c...` | exit 0 |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK (exit 0) |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows |
| Inbox | `fractal radio messages` | 0 unread, 0 total — no arrivals to log; seal holds |

All checks pass. No isolation breach. The blind holds.

## Iteration 6 (2026-07-31T10:19Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status --porcelain` | empty (exit 0); MERGE_HEAD absent (`git rev-parse -q --verify MERGE_HEAD` exit 1); no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing (exit 0) |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` — literal match with the iteration-1 recorded hash |
| Seed pin resolves | `git cat-file -e f5846e4a...` | exit 0 (known stale fill, see discrepancy note above) |
| Artifact pin resolves | `git cat-file -e 5204a79c...` | exit 0 |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK (exit 0) |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows |
| Inbox | `fractal radio messages` | ONE arrival logged UNREAD, seal held: UUID `28612D68` (id 1619), from `main.collatz.g0` (commissioning parent), priority 3, subject "Re: 91.4: lot 4 verdicted, docket at lot 5", created 2026-07-31T09:46:06Z — a reply to our own 91.4 status radio; not a KILL/STOP by subject and priority, so not opened per the verify seal. For the report's independence section. |

All checks pass. No isolation breach. The blind holds.

## Iteration 7 (2026-07-31T11:08Z, PREPARE)

| Check | Command | Result |
| --- | --- | --- |
| Seed integrity | `grep -rn '{{' <node>/steps/` | no hits (exit 1) — no unfilled slots |
| Committed-clean | `git status --porcelain` | empty (exit 0); MERGE_HEAD absent (`no MERGE_HEAD`); no conflict markers |
| No merge commits | `git log --merges main.collatz.g0..HEAD` | prints nothing (exit 0) |
| Base unmoved | `git merge-base HEAD main.collatz.g0` | `5204a79cc259b282121763f233f2bc7486dde708` — literal match with the iteration-1 recorded hash |
| Seed pin resolves | `git cat-file -e f5846e4a...` | exit 0 (known stale fill, see discrepancy note above) |
| Artifact pin resolves | `git cat-file -e 5204a79c...` | exit 0 |
| Committed-bytes read | `git archive 5204a79c... math/lemmas.md \| tar -tf -` | extraction OK (`archive-read-ok`) |
| Subscriptions EMPTY | `fractal radio subs` | header only — zero rows |
| Inbox | `fractal radio messages` | ONE arrival, same as iteration 6: UUID `28612D68` (id 1619), from `main.collatz.g0`, priority 3, subject "Re: 91.4: lot 4 verdicted, docket at lot 5" — still unread here, not a KILL/STOP; seal holds (its body was passively exposed once at 91.5 EXECUTE-start via `--json --body`, disclosed in the report). No new arrivals. |

All checks pass. No isolation breach. The blind holds.
