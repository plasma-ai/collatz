---
name: isolation
desc: Current frozen-artifact isolation record, subscription state, and sealed-inbox UUID inventory.
tags: []
sources: []
created: 2026-07-30T13:26:24Z
updated: 2026-07-30T16:33:02Z
---

# isolation

## Frozen baseline

- The judged branch is `main.collatz.g1`.
- The frozen pin is `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`; its commit
  message records "docket 5 steward staged", and the commissioning radio
  subject names the same freeze.
- The initial merge-base `git merge-base HEAD main.collatz.g1` is
  `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`, one commit behind the pin
  by construction. The pin is an ancestor of the parent tip
  (`git merge-base --is-ancestor` confirms), and judged claim
  bytes are read only from a `git archive` extraction at the pin, never
  from this working tree.
- The live parent ledger is read only with
  `git show main.collatz.g1:math/lemmas.md`, at verdict-filing time.
- No merge, pull, rebase, or checkout is permitted.

## Seed-pin discrepancy

- The seed's preparation step carries pin
  `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` in its
  `git cat-file`/`git archive` check commands. That commit's message says
  "pins dockets #3/#4", and
  `git ls-tree` at it shows NONE of L610–L613 (only L591). NODE.md's
  mission pin `837cce4d` states the freeze three times, contains all four
  docket card trees, and matches the commissioning radio subject. The step
  slot is a stale carryover from the docket #3/#4 seed; the NODE.md pin
  governs. Both hashes resolve.

## Current checks

- L613's final filing-time `git status` prints only this node's authorized
  `.fractal/main.collatz.g1.verify_supply_package/` report/memory,
  harness/log, README, and plan changes; no project path outside the seed is
  changed, and there is no `MERGE_HEAD` or conflict marker.
- `git log --merges main.collatz.g1..HEAD` prints nothing.
- At verdict filing, `git merge-base HEAD main.collatz.g1` still printed
  `4baa7f02…`; `git rev-parse HEAD` printed
  `ce179cf4a9ca5cfa2fa29e4cc0d0b08c16d73db2`, the prior L612 report commit,
  and the filing dependency read saw parent tip `cb89e6c3…`.
- After filing, the parent advanced to `0cf09ed5…` and the merge base advanced
  to unchanged vehicle HEAD `ce179cf4…`. The graph shows parent merge
  `acebacb8` integrating this vehicle's already committed L610–L612 history
  outward; HEAD is an ancestor of the current parent, no parent commit entered
  the vehicle, and no `MERGE_HEAD` exists. This is the standing
  pre-adjudicated outward-integration case. The full command output is
  `harness/logs/post_filing_parent_integration_l613.txt`.
- `git cat-file -e 837cce4d…` succeeds. L610's fresh archive is recorded in
  `harness/logs/frozen_listing.txt`. L611's separate archive contains its five
  claim/evidence files, the pinned ESS PDF, the library index, and the ledger;
  its filing output is `harness/logs/filing_isolation_l611.txt`. L612's fresh
  claim/proof/evidence archive is listed in
  `harness/logs/frozen_listing_l612.txt`, and its separately archived
  L29/L379/L580/L611 premise trees are listed in
  `harness/logs/frozen_l612_dependency_listing.txt`; the filing output is
  `harness/logs/filing_isolation_l612.txt`. L613's fresh
  claim/proof/evidence archive is listed in
  `harness/logs/frozen_listing_l613.txt`, and its separately archived
  L29/L379/L580/L611/L612 premise trees are listed in
  `harness/logs/frozen_l613_dependency_listing.txt`; the filing output is
  `harness/logs/filing_isolation_l613.txt`.
- `fractal radio subs --json` prints `[]`; no subscription exists.
- The inbox remains sealed. Observed arrivals are UUIDs `9D82A4D4`,
  `2CA15BF1`, and `B47D6761`, all from `main.collatz.g1` (`9D82A4D4` and
  `2CA15BF1` at priority 7, `B47D6761` at priority 5). None has a
  KILL/STOP subject, so all bodies remain unread.

***
