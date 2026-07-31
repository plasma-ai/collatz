---
name: prepare_isolation
title: Isolation record (verify_ratio_corridor2)
desc: ...
tags: []
sources: []
created: 2026-07-31T11:30:42Z
updated: 2026-07-31T11:30:42Z
---

# Isolation record (verify_ratio_corridor2)

First recorded at iteration 98.1 PREPARE. Every later PREPARE re-runs the
four checks and compares against this file; a delta is a breach.

## The four blind checks (98.1, all from command output)

1. **Committed-clean / no merge.** `git status`: only untracked
   `.fractal/main.collatz.verify_ratio_corridor2/` (this node's own dir,
   first iteration — expected). `git rev-parse -q --verify MERGE_HEAD`
   exit 1 (absent). `git log --merges main.collatz..HEAD` printed
   nothing. No conflict markers, no foreign edits.
2. **Merge-base (invariant hash):**
   `git merge-base HEAD main.collatz` =
   `fe05a1d6d8c611b19d03bf47916a36f6e64fb2b3`
3. **Seed pin resolves:**
   `git cat-file -e e6870cdc2986eeecde8f1314de3e7c2674313b85` exit 0;
   `git archive e6870cdc... math/lemmas.md | tar -t` exit 0 (extraction
   from committed bytes works — corpus reads go through this, never a
   working tree).
4. **Subscription table:** found TWO auto-wired subs at init
   (main.collatz public, sub 322; main.collatz outbox, sub 321; both
   created 2026-07-31T10:46:42Z). Inbox `fractal radio messages`: 0
   unread, 0 total — nothing consumed through them. Both unsubscribed at
   98.1 PREPARE; `fractal radio subs` now prints header only (EMPTY).

## Frozen-artifact integrity (FIRST ACT record)

- Scout commit pin: `git cat-file -e 02a6bcdb` exit 0; commit date
  2026-07-30T22:33:36-06:00. Ledger row read from committed bytes
  (`git show 02a6bcdb:.fractal/main.collatz.scout/memory/leads.md`,
  row `ratio_corridor_tif_kill` at line 3248; section header
  "Iteration 24.12 graded rows" at line 3244; freeze note lines
  3284-3295).
- **Seed-premise discrepancy (not a mismatch, radioed p7):** the seed
  says "verify the row's recorded shas match the frozen files" — the
  committed row records the custody PATHS
  (`tmp/experiment/04_fibonacci_mahler_ray/depth/{CANDIDATE_PROOF.md,output.json}`)
  and the freeze order, but NO sha values; names-only search of the
  whole pinned commit for the digests
  (`git grep -l <digest> 02a6bcdb`) exit 1 — no committed sha record
  exists anywhere in 02a6bcdb. Ground actually secured: custody paths
  match the frozen file set byte-for-byte reachable at those paths;
  frozen `output.json` self-records `"checks": 34903` which equals the
  count the commissioning seed independently states; file mtimes
  (Jul 31 03:09/03:10 local) precede the pinning commit.
- **Digests of the frozen bytes as audited (computed 98.1 PREPARE;
  re-hash every iteration — drift is a custody breach):**
  - `CANDIDATE_PROOF.md`
    `ddfd1b4c1b5ee4ea12ff7836c8f2cb14625e1d621f2314d9e168e66e88418664`
  - `output.json`
    `c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79`

## Perimeter incidents log (for the report's Independence section)

- Two locator greps over the seed-named committed file
  (`02a6bcdb:.fractal/main.collatz.scout/memory/leads.md` — the lot's
  named path) printed fragments of the author's OTHER ledger rows
  (garcia_tal_floor_close, pd_free_stratum_discharge,
  f5_deposit_cylinder_unification, widened_lemma_package, and older
  section lines). Path-scoped to the one named file — not a repo-wide
  `.fractal` grep; no sibling-verifier surface, no prior-cycle
  (`verify_ratio_corridor`) surface, and no verdict expectation about
  this lot was printed. Assessed: fence intact, incident logged.
  Subsequent reads of that file switched to exact line ranges only.
- Custody dir listing (`ls depth/`) showed the author's own chain-audit
  files (ADVERSARIAL_AUDIT.md, SECOND_AUDIT.md, independent_audit.py,
  gap_criterion_audit.py, overlap.txt, sources/, run duplicates). NONE
  read. Perimeter held to the two frozen files + the committed row.
- Inbox arrivals to date: none (0 total).

## Config read-back (never assumed)

`config.json`: max_cost 150.0, max_iter_cost 60.0, step_timeout 90m,
reserve_budget 15.0, max_children 0.
