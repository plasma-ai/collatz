---
name: audits
desc: The node's audit ledger — one entry per iteration verdict on the central product.
tags: []
sources: []
created: 2026-08-01T01:33:11Z
updated: 2026-08-01T01:33:11Z
---

# audits

## Claude (Fable 5) — 2026-08-01T01:33:11Z — 146.1

**Central product:** `REPORT.md` lots 1–3 of the six-lot
`digit_forcing_alignment_bridge` docket — lot 1 (THEOREM A)
`refutation-failed`, lot 2 (COROLLARY B + M=1 witness) `refutation-failed`,
lot 3 (THEOREM N1 + COROLLARY N1′) `refuted-as-stated` — plus `RECORD.md`
pointers and the three disjoint harness legs.

**Verdict: SURVIVED** — not refuted by this pass; no part of the contract
found missing, no claimed attack found unexhibitable, no tautological leg
found.

Reason, by the checks this seat ran fresh under `tmp/audit/`:

1. **Contract skeleton** — header block (vehicle, branch, pin, rooted
   paths), Independence section with the four isolation facts plus the
   subscription/inbox record, batch-internal citation ordering (backward
   only), and per-lot (a)–(e) with 16 checklist items each (8 canonical
   modes + 8 named patterns, N/A filed as verdicts). Verdict words spelled
   in full everywhere. No missing part.
2. **Legs reproduce** — all three stated rerun commands re-executed fresh:
   printed output byte-identical to the report's quoted blocks (lot 3
   including `ELIGIBLE_DELTA_WINDOWS=33493498`, `MAX_OPPOSITE_GAP=504`,
   the `VACUITY_PAIR_ROWS` integers; lot 2 including the exact 309-digit
   nominal product). Clean runs exit 0.
3. **Teeth fire** — each leg's named failing input re-run: lot 1
   `--delete-plus-one` TOTAL_BAD=560 exit 1; lot 2 `--perturb-representative`
   TOTAL_BAD=1040 exit 1; lot 3 `--overstrengthen` TOTAL_BAD=193 exit 1
   (reduced bounds; nonzero counts + nonzero status = not decorative).
4. **Lot-3 refutation is real and as-stated** — the pinned page (audit's own
   `git archive` extraction) carries the attacked sentences verbatim: N1's
   header "the archimedean deficit is one scalar, and it decides", N1(4)
   "One lane, not two", N1′ "every such argument is a statement about the
   sign of one scalar … their two deaths are one death". The counterexample
   family (strict past `0^(t-8) 1^7 0`, maximal window `11`, exit `0`) was
   hand-re-derived by this seat: O_t = 7, C_t = 2059·2^(t−8),
   Λ_t = 2187 + 2059·2^(t−8) ∈ [2^(t+3), 2^(t+4)) for t ≥ 9, so δ(t,2) = 1
   constant while δ̂(t,2) = ⌊7·log₂3⌋ − t − 2 = 9 − t; signs differ for
   every t ≥ 10 and δ − δ̂ = t − 8 is unbounded, on N1(4)'s own maximal
   zero-flanked domain. The harness checks this family as an invariant
   (`O == 7`, `C == 2059·(1 << (t-8))`) — exhibited, not asserted.
5. **The reproducibility ground also holds** — frozen
   `evidence/deficit_trend.py` (98 lines) read statically: argv is a block
   count (`NB = int(sys.argv[1]) if len(sys.argv) > 1 else 20`), zero
   asserts/exits/failure accumulators; behavioral run at NB=8 prints the
   table and exits 0. The frozen evidence page's sentence "Each driver
   takes its output-report path as argument and is exit-determining in the
   content sense" is false for this driver, as the report files.
6. **Frozen evidence re-runs** — `bridge_driver.py`:
   `PASS CHECKS=15 FAILURES=0 abstract_runs=2764 orbit_runs=23739`, the
   nine w* beta values, 25/25 packets; `dictionary_deficit_driver.py`:
   `CHECKS=32 FAILURES=0`, T5 margins `-17 1 57 192 491 1125 2435 5105
   10505` bit-for-bit; both generated JSONs semantically equal the pinned
   reports.
7. **Dependency checks verified against the live ledger** — L260 tier 2,
   L577 tier 1 with zero `stale` occurrences and live row byte-equal to
   the pinned row (diff empty), L601 tier 0 with only definitional material
   consumed (the page's Setting section re-derives O/C/R/ν locally); the
   page's L577 consumption sentence is on the pinned page and the seed
   omission was radioed (C1B21083, priority 9, in the sent log).
8. **Structural disjointness real** — lot 1 leg solves the terminal
   endpoint mod 3^O and inverts branches; lot 2 leg is direct integer
   T-dynamics; lot 3 leg grows strict-past states as a branch tree — none
   re-implements the authors' closed carry formulas.

Non-blocking note (scratch, untracked, no label correction owed): the
execute record `tmp/execute/RECORD.md` says "three Python drivers, and four
JSON reports"; the frozen inventory is four `.py` and three `.json`.
`REPORT.md`'s own counts are correct.

**Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
hash: the corpus surface outside the excluded memory and node tree is
untouched — no tracked diff, no untracked project files). Exact command run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_df_bridge2/.fractal/main.collatz.verify_df_bridge2" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_df_bridge2/.fractal/main.collatz.verify_df_bridge2/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_df_bridge2/.fractal/main.collatz.verify_df_bridge2/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
