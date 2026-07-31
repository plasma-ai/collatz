---
name: isolation
desc: PREPARE isolation record — the four blind checks, per iteration.
tags: []
sources: []
created: 2026-07-30T22:00:00Z
updated: 2026-07-30T22:00:00Z
---

# isolation

The blind's ledger. Every PREPARE re-runs the four checks and appends its
row; the report's Independence section is written from these command
outputs, never recollection.

## The freeze (binding)

- Mission pin (NODE.md): `77fe4b83` → full hash read at PREPARE 68.1 via
  `git rev-parse 77fe4b83`:
  `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`
  ("reconcile math index link rows after parent+child merges (1.14 PREPARE)")

- Step-template pin slot (steps/00-PREPARE): `363fde285d4b853069cfe1c820ea5d7b50278498`
  ("reconcile math index link rows after child merges (1.13 PREPARE)") — an
  ancestor of 77fe4b83, one reconcile earlier. DISCREPANCY, resolved: the
  scoped diff `git diff --stat 363fde..77fe4b83 -- math/ helm/ wiki/ lean/`
  shows lots 2 and 3 (`tif_demand_law_reduction/`, `pd_ladder_and_h1_reach/`)
  and the imported carrier (`height_complexity_collision/`) exist ONLY at
  77fe4b83, and lot 1's pages changed between the two; the node branch is cut
  at 77fe4b83 (= merge-base). The mission text pins 77fe4b83 twice and
  instructs the rev-parse. All artifact reads use
  `git show 77fe4b8304f45bb94eb23b21da2a21d18b096cc3:<path>`. Discrepancy
  radioed to the commissioning parent informationally; not an isolation
  failure (both pins resolve; nothing upstream entered).

## Iteration 68.1 (first iteration)

1. Committed-clean / no-merge: `git status` → "nothing added to commit but
   untracked files present"; only untracked path is this node's own
   `.fractal/main.collatz.verify_wstar_chain/` scaffold (first iteration,
   pre-COMMIT). No `MERGE_HEAD` (`ls .git/MERGE_HEAD` → no such file). No
   conflict markers. `git log --merges main.collatz..HEAD` → prints nothing.
   PASS.
2. Merge-base recorded (first iteration, the reference hash):
   `git merge-base HEAD main.collatz` →
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`
   Later iterations compare their literal output against this line. PASS.
3. Seed pins resolve: `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498`
   → exit 0 ("pin 363fde... resolves"); `git rev-parse 77fe4b83` → resolves
   as above. Artifact read from committed bytes confirmed:
   `git archive 77fe4b8304f45bb94eb23b21da2a21d18b096cc3 -- math/lemmas.md | tar -tv`
   → `-rw-rw-r-- ... 1270931 Jul 30 13:18 math/lemmas.md` ("git archive
   extraction OK"). PASS.
4. Subscription table: `fractal radio subs` found TWO auto-wired rows
   (sub 221 main.collatz/outbox, sub 222 main.collatz/public, both created
   2026-07-30T21:52:45Z at node creation). Removed both BEFORE any `feed`
   or `read --feed` ran — no message was ever listed or consumed through
   them (this is the node's first agent session; inbox shows `0 unread
   (0 total)`). `fractal radio subs` after: header only, EMPTY. PASS
   (auto-wire removed, no consumption).

Inbox arrivals log (UUIDs, unread, for the Independence section): none —
`fractal radio messages` → `0 unread (0 total)`.

## Iteration 68.2

1. Committed-clean / no-merge: `git status` → "nothing to commit, working
   tree clean" (68.1's commit landed the node scaffold). No `MERGE_HEAD`.
   `git log --merges main.collatz..HEAD` → prints nothing. PASS.
2. Merge-base: `git merge-base HEAD main.collatz` →
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3` — literal match with the
   68.1 reference hash. Base UNMOVED. PASS.
3. Seed pins resolve: `git cat-file -e 363fde28...` → exit 0;
   `git rev-parse 77fe4b83` → `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`.
   Artifact read from committed bytes confirmed:
   `git archive 77fe4b83... -- math/.../leads/pd_ladder_and_h1_reach | tar -t`
   → lists the lot-3 lead's `_index.md`, `evidence/main.py`, outputs. PASS.
4. Subscription table: `fractal radio subs` → header only, EMPTY. PASS.

Inbox arrivals log 68.2: none — `fractal radio messages` → `0 unread
(0 total)`. No KILL/STOP; seal holds.
