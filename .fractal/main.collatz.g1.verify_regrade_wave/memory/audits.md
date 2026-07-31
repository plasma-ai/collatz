---
name: audits
desc: The audit ledger — one entry per iteration, verdict landed before any downstream consumption.
tags: []
sources: []
created: 2026-07-31T00:08:22Z
updated: 2026-07-31T00:08:22Z
---

# audits

## fable-5 — 2026-07-31T00:08:22Z — 73.1

- **Central product:** the verdict-bearing report
  `.fractal/main.collatz.g1.verify_regrade_wave/REPORT.md` (L591 and L610
  sections, both verdicts `refuted-as-stated`), with the preserved harness
  under `.fractal/main.collatz.g1.verify_regrade_wave/harness/`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason.** Contract check clause by clause: header block (vehicle,
  branch, pin, rooted paths) present; independence section carries the four
  isolation facts from command output, the two removed auto-wired
  subscriptions, and zero inbox arrivals; (a)–(e) filed per claim with all
  16 checklist items answered per claim and the two pointed-elsewhere
  disciplines addressed separately; verdict words spelled in full; batch
  ordering stated (L591 first, no cycles); L611/L612/L613 and spares s1–s6
  carried forward explicitly. Load-bearing evidence re-run fresh in
  `tmp/audit/`: (1) both L591 refutation surfaces verified directly from
  pinned bytes — the card's line-400 sentence "The row consumes no corpus
  claim" against degenerate-ledger item 3's L381 consumption,
  `depends_on: [L381, L328]`, and Current standing's own "statement's real
  consumption" sentence; and `evidence/main.py`'s unconditional payload
  scope string "finite checks certify source bytes" against its default
  run's `source_bytes_verified: SKIPPED` — my fresh author rerun (23/23
  PASS, `all_pass=True`) plus `harness/audit_l591_surface.py` reproduced
  both (`RESULT REFUTATION_REPRODUCED`, exit 0), and a repaired-card
  negative control flipped it to `NO_REFUTATION` exit 1 (the leg can
  fail). (2) All four L591 math-leg mutations exit 1 at exactly the
  report's named first-failing inputs ((a,b,r,s)=(1,3,1,1), m=5, d+r=2,
  (mu,mu',a,b)=(3,2,2,2)); the green leg passes on a
  Darboux/positive-series route disjoint from the author's atanh. (3) L610:
  fresh author `main.py` 15/15 PASS with the 9.4e13 grid coefficient and
  the 7.5e13 control False; `harness/audit_l610_repair.py` 7/7 PASS on my
  fresh JSON; adopted keeper leg 37 PASS (27 Leg-A + 5 Leg-B + 5 Leg-C)
  exit 0; disjoint inverse leg green at the exact reported counts
  (1,557 backward + 759 saturation tuples) with `carry-minus` mutation
  exit 1 failing first at boundary input 2^4−1, tuple (4,1,1,3,4),
  identity (0.1). (4) The L610 verdict's dependency logic is the contract's
  iff-passes batch rule applied correctly, with fragment survival honestly
  recorded. (5) L381 read live (`git show main.collatz.g1:math/lemmas.md`):
  `proved`, tier 1, blank stale field — the report's (e) claims hold.
  (6) Both finding radios exist outbound with the reported UUIDs and
  priorities (6074226C at 9, 1B79DEB7 at 10). Report-killer hunt: no
  claimed-but-unexhibited attack; no pass-regardless leg (every leg has a
  demonstrated failing input or control). Minor non-defect noted:
  `audit_l591_surface.py` aggregates the two contradictions with AND —
  conservative; the per-check lines carry each fact and both hold on the
  frozen subject. Moved merge-base independently probed: caused by the
  parent merging this node's own init commit (`feb09986`) outward; nothing
  upstream entered; the standing pre-adjudication applies.
- **Audited-state fingerprint** (run after all writes, exact command text
  as executed):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_regrade_wave/.fractal/main.collatz.g1.verify_regrade_wave/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_regrade_wave/.fractal/main.collatz.g1.verify_regrade_wave/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input
  hash: every 73.1 product lives under the node's own tree, which the
  token excludes by design; the corpus surface is untouched.

***
