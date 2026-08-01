---
name: state
desc: Current isolation baseline, docket position, and verified findings for the pool10 steward.
created: 2026-08-01T00:12:53Z
updated: 2026-08-01T01:08:00Z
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

- Fork point / merge-base with `main.collatz.g0`:
  `00703a1c78a4a18e7a8556277012b3b1a1ce92ce` (MUST NOT MOVE across
  the node's lifetime; HEAD may advance only through this node's own commits,
  and the current PREPARE check confirms the base is unmoved).
- Frozen pin: `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7` — `git cat-file -e`
  exit 0; `git archive` extraction to node `tmp/frozen/` succeeded (tree:
  AGENTS.md, CLAUDE.md, README.md, helm, lean, math, tools, wiki) and the
  extraction re-verifies (`git archive <pin> | tar -tf -` exit 0).
- Committed-clean baseline: `git status --porcelain` empty (node seed dir
  committed); no MERGE_HEAD (`git rev-parse -q --verify MERGE_HEAD` exit 1);
  no conflict markers; `git log --merges main.collatz.g0..HEAD` empty.
- Subscription table EMPTY (`fractal radio subs` — header only, nothing
  auto-wired). Inbox 0 total across all PREPARE checks — no arrivals to log.

## Docket position

Lots 1 and 2 are delivered. Lot 1 (ANCHOR, `universal_ladder_lemma`) has verdict
**refutation-failed**; its keeper is
`report/harness/lot1_universal_ladder/verify_lot1.py`. Lot 2
(`padic_depth_wall`, Theorems 1–7 whole) has verdict
**refuted-as-stated**; its keeper is
`report/harness/lot2_padic_depth_wall/verify_lot2.py`. The complete arguments,
checklists, exact outputs, and dependency audits are canonical at
`report/report.md`. Lots 3–4 remain pending in dependency order, one per
EXECUTE pass.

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

## Lot 2 durable findings

- Theorem 5(iii)'s “least pinning depth 47” is false on its stated corner
  window. Exactly `3^46 < t0 < X* < 2*3^46`, so every window integer is
  `3^46 + (x mod 3^46)` and the top 46 co-depths already pin it. Depth 45 does
  not pin even after oddness: `11235001691093021257303` and
  `17143627104194688654589` are odd window integers differing by `2*3^45`.
- Theorems 1–4, 5(i),(ii),(iv), 6, and 7 survived the stipulated mathematical
  attacks. Theorem 4's safe lower constants are `9.8155e19` and `28.70`; the
  author's nearest-rounded `9.8156e19` and `28.71` displays are not safe lower
  bounds.
- `main.py` and `resolve_check.py` gate explicitly and still reject planted
  failures under `python -O`. `sieve_calibration.py` always prints pass and
  returns 0; mutating its positive cycles from 1 to 1001 did not flip it.
- The page-wide local-closure synthesis is not supplied by Theorem 6 above
  `A/6`, and its unconditional reading consumes tier-0 L573/L619 prose. Keep
  theorem verdicts separate from that route synthesis.
- Audit query carried to Lots 3–4: for every “least threshold” check both
  interval endpoints, not merely `modulus > upper` or `modulus < lower`; mutate
  the actual reported quantity and require the engine's terminal verdict to
  flip.
