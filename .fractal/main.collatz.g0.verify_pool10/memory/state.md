---
name: state
desc: Current isolation baseline, docket position, and verified findings for the pool10 steward.
created: 2026-08-01T00:12:53Z
updated: 2026-08-01T00:12:53Z
---

# state

Bounded-service verify steward (pool10), commissioned by `main.collatz.g0`
per `wiki/nodes/verify.md`. Product: the verdict-bearing report + preserved
harness for the four-lot docket. No solve-work, ever.

## Standing rules (read first, every PREPARE)

1. **Order of acts**: (1) read this file's standing rules, (2) `fractal node
   list` for active children — both BEFORE any git command beyond recording
   the PRE_MERGE hash. (This node has no children and may spawn none; the
   merge sweep is moot AND forbidden — see rule 2.)
2. **Isolation fence — never merge upstream.** Not the parent, not the
   mainline, not a sibling. The frozen artifact is the world judged. Any
   failed fence check is an isolation breach: fail-loud stop, radio the
   commissioner, no self-repair, no verification work over it.
3. **Inbox sealed** until the verdict is filed. List metadata only; log
   arrivals by UUID for the report's independence section. Sole exception:
   KILL/STOP from the commissioning parent. No subscriptions before the
   verdict files.
4. **Process-diagnostics fence**: no unfiltered ps/top/pgrep over the host —
   pid-files or own job table only. A breach is an isolation stop.
5. **Lots are read from committed bytes only** — the `git archive`
   extraction at `tmp/frozen/` (node scratch), never any working tree.
   Sanctioned live read: `git show main.collatz.g0:math/lemmas.md` at the
   frozen merge-base, read-only, for the foundations dependency check.
6. Every PREPARE: re-run the four fence checks, compare the merge-base hash
   literally against the baseline below, and write `tmp/prepare_notes.md`
   fresh with the current fleet stamp on line 1.

## Independence baseline

- PRE_MERGE / HEAD: `00703a1c78a4a18e7a8556277012b3b1a1ce92ce`
- Merge-base with `main.collatz.g0`: `00703a1c78a4a18e7a8556277012b3b1a1ce92ce`
  (equals HEAD — forked at parent tip; MUST NOT MOVE across iterations)
- Frozen pin: `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7` — `git cat-file -e`
  exit 0; `git archive` extraction to node `tmp/frozen/` succeeded (tree:
  AGENTS.md, CLAUDE.md, README.md, helm, lean, math, tools, wiki).
- Committed-clean baseline: `git status --porcelain` shows only the untracked
  node seed dir `.fractal/main.collatz.g0.verify_pool10/` (folds in at
  COMMIT); no MERGE_HEAD (`git rev-parse -q --verify
  MERGE_HEAD` exit 1); no conflict markers; `git log --merges
  main.collatz.g0..HEAD` empty.
- Subscription table EMPTY (`fractal radio subs` — header only, nothing
  auto-wired). Inbox 0 total — no arrivals to log.

## Docket position

Lot 1 (ANCHOR, `universal_ladder_lemma`) is delivered with verdict
**refutation-failed**. The complete argument, checklist, exact output, and
dependency audit are canonical at `report/report.md`; the keeper leg is
`report/harness/lot1_universal_ladder/verify_lot1.py`. Lots 2–4 remain pending
in dependency order, one per EXECUTE pass.

## Lot 1 durable findings

- The proof's uniformity is genuinely quantified: the word-to-partition
  bijection is exact, and values violating height or support cost at least
  `B_H` or `B_L`. The cap depends on `(A,K)` and is half-open; no common fixed
  cap is claimed.
- Independent mask/Horner versus recursively bounded-partition enumeration
  agrees on all 105 cells `1 <= K <= A <= 14`, including the author's omitted
  `K=1,2` and `A=K` edges. Exact controls catch closed-cap, wrong-anchor, and
  wrong-rung mutations.
- The page's corner line `T>t0` is stronger than needed. `T>=t0`, together
  with the strict exact comparison `X*/t0<767/500`, proves the required target
  bound without consuming tier-0 L619.
- The author engine gates with Python `assert`: an identity mutation exits 1
  normally but prints OK under `python3 -O`. Treat its evidence as tied to the
  ordinary invocation; keeper legs use explicit exceptions so optimization
  cannot erase verdict gates.
- The route consequence is a factorization, not avoidance: below cap the
  shape ruler is fixed as `U`, while literal target displacement still decides
  insertion and membership. The displacement-tautology fence remains live.
- Audit query carried to the remaining lots: test strict/closed boundaries and
  omitted small-parameter inventories, and require every planted control to
  traverse the same decision path as the normal verdict.
