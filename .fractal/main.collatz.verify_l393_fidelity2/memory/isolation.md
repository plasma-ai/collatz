---
name: isolation
desc: Current fresh-context isolation facts for the L393(a)+(b) verify steward.
tags: []
sources: []
created: 2026-07-31T10:44:47Z
updated: 2026-07-31T10:44:47Z
---

# isolation

Isolation remains intact for the L393(a)+(b) transcription-fidelity
commission.  Each fact below is read from command output rather than inferred.

- **Merge-base invariant:** `git merge-base HEAD main.collatz` is
  `fe05a1d6d8c611b19d03bf47916a36f6e64fb2b3`.
- **Committed project surface:** `git status` shows only this node's untracked
  seed directory; `MERGE_HEAD` is absent and
  `git log --merges main.collatz..HEAD` is empty.
- **Pins:** `5b452fa9fb5e61463189df82519fdd0ab2ec0603` and
  `d058271760b9f342a0d1643258633452f47d7818` both resolve as commits.  All
  subject reads use `git archive` or `git show` at those pins.
- **Radio blind:** the subscription table is empty.  The inbox has zero total
  messages and no UUIDs to log; it has never been opened for content.
- **Scope:** no sibling or predecessor node tree was read.  The sole outside
  node-tree read is the expressly authorized Pin B staging directory, extracted
  from committed bytes.  Searches remain path-scoped and no process command
  displaying other command lines is used.
- **Seed and budget:** the deployed steps contain no unfilled brace token;
  configured caps are 150.0 overall, 60.0 per iteration, with a 90-minute step
  timeout and 15.0 reserve.
