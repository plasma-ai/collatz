---
name: audits
desc: |
  The audit ledger: per-iteration verdicts on the central product,
  landed at AUDIT before COMMIT consumes them.
created: 2026-07-30T13:38:52Z
updated: 2026-07-30T13:38:52Z
---

# audits

## claude-fable-5 — Thu Jul 30 13:38:29 UTC 2026 — 47.1

**Central product:** the three-lot second-cycle verification report
(`REPORT.md`: L576 repaired Lemma-SZ bridge, L594, L596 — all three
`refuted-as-stated`), with `RECORD.md` pointers and the three disjoint
harness legs under `harness/`.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each from fresh
output produced at this audit:

- Contract completeness: header block + per-lot (a)–(e) + Independence +
  verdict words in full, all present; checklist covered item by item
  (8 canonical + 8 named patterns per lot), not-applicable filed as verdicts.
- All three carrier legs re-run fresh under `tmp/audit/` via their exact
  report rerun commands; outputs byte-identical to the preserved
  `tmp/execute/lot*_harness.out` (diff printed IDENTICAL ×3); terminal lines
  `LOT1_RESULT=PASS`, `LOT2_RESULT PASS`, `LOT3_ATTACK_RESULT PASS`.
- Lot 1 ground byte-verified in the frozen `_proof.md`: the lemma header
  "For j >= 4:" (line 283) vs the uniform bound "For j >= 6 (so q' >= 41)"
  (line 263), machine validation "exhaustive at j = 6, 7, 8" (line 277),
  Lemma AC's "at j = 3, 4, 5 the theorem ... consumes no collapse"
  (line 181), and the author evidence's own printed `Cond-int ... False
  [margin=17]` at j=5 — the j=5 per-predicate implications are stated but
  underived in the pinned dossier.
- Lot 2 grounds byte-verified: `_proof.md:70` consumes L579(iv) by name;
  the exact 152,980/16,632 census sits inside the statement box
  (`_index.md:28-32`) while three frozen surfaces say its generator is not
  committed; my own live-ledger read confirms L579 `proved` tier 0 (and
  L372/L328/L379/L561/L557 tier 1, L568 tier 0 dual-read, L428/L576 open).
- Lot 3 grounds re-derived with my own exact arithmetic: (d,m)=(1,3)
  satisfies the bare plus congruence at h=1 with actual gap 3; (d,m)=(1,5)
  satisfies the bare minus congruence for r=1 with actual target depth 3;
  a positive representative is least iff below its conductor (so the frozen
  "its iff-form false" is wrong under its only self-contained reading, and
  no equality-case list exists anywhere in the frozen lot tree); both
  exhibits' identities check; M6 prefix (365,319,131,472,59) min 59;
  M16 prefix min is 1497515 at k=6, not the exhibited M16(9)=1768513.
- Failing inputs named per leg (`*_FAILURE_INPUT` lines present in all
  preserved and fresh outputs). `RECORD.md` (stamped) and
  `memory/state.md` agree with the report's verdicts.

Minor observation, not a defect in the verdicts: lot 2's Leg C is a printed
derivation rather than an executable check — transparent in its own output,
and the lot 2 verdict rides the (e) dependency failure and the census
non-reproducibility, both independently verified here.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash: the corpus surface outside the node tree and memory
is untouched — no tracked diff, no untracked project files). Exact command
run, from the repo root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycle_b/.fractal/main.collatz.verify_second_cycle_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycle_b/.fractal/main.collatz.verify_second_cycle_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycle_b/.fractal/main.collatz.verify_second_cycle_b`)
