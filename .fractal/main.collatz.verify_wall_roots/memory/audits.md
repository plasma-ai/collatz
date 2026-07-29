---
name: audits
desc: |
  The node's audit ledger: one entry per iteration from the attached
  AUDIT seat, each with model stamp, timestamp, iteration label, central
  product, verdict, and the audited-state fingerprint.
created: 2026-07-29T11:38:41Z
updated: 2026-07-29T11:38:41Z
---

# audits

## 7.1 — 2026-07-29T11:38:02Z — claude-fable-5 (attached AUDIT seat)

- **Central product**: the draft verification report
  `memory/report.md` (marked `DRAFT — not yet filed`) with Header,
  Independence, and the complete L195 section (a)–(e) carrying the
  provisional per-claim verdict `refuted-as-stated`; plus the runnable
  harness under `memory/harness/` (keeper `verify_l195.py`, README with
  extraction/venv/rerun instructions, frozen outputs for three author
  reruns, legs A–D, and the L200 singleton stretch probe).
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each from my
  own fresh artifacts under `tmp/audit/`:
  - Author L195 evidence re-run fresh from `tmp/pin_tree/` printed
    `ALL CHECKS PASS (12 checks)` with the 371/192 counts
    (`tmp/audit/author_L195_rerun.txt`).
  - Keeper harness re-run fresh (`--leg all`) printed all four legs green
    with named WOULD_FAIL_IF conditions and the refutation witness
    (`tmp/audit/keeper_l195_rerun.txt`).
  - The load-bearing witness re-derived from committed bytes myself:
    `git show <pin>:.../L195_instrument_crosscheck/evidence/main.py`
    shows `if rng.random() < 0.5: x0 += 1` inside the 400-attempt loop
    whose corpus count (371), reach (2^201/64), and MATCH-EXACT agreement
    are checker-asserted claim content — the float decides corpus
    membership, so the pinned statement clause "floats appear nowhere on
    a claim-bearing path" is falsified as stated. The same committed loop
    skips on `1 in orbit(x0, k)`, confirming Leg D's overbroad-rationale
    finding (13 of 29 skips end at 2 with all endpoint reads defined).
  - Report contract spot-check for the filed section: mandated skeleton
    headings exact; L195 (a)–(e) all present; all 16 checklist items
    carry per-item verdicts; ≤3 weakest steps re-derived; strongest
    attack exhibited (witness line + committed bytes), not asserted;
    (e) filed with the dual reading against the live-ledger read
    (L167 `proved`, tier 1); verdict word spelled in full.
  - Report-killer hunt: the claimed attack is exhibited (verified in
    committed bytes independently); no tautological leg found — Leg C
    fails loudly if the float signature vanishes (signature pinned to
    `[(258, "0.5")]`), Leg A carries the o+1 negative control.
  - Fences: `git status` shows writes only under the node seed; radio
    `sent` empty, subscription table empty, inbox 0 total; no merges;
    no pushes.
- **Notes for the next PLAN** (no repair owed — observations, not
  defects): (1) `NODE.md` carries the commissioner's uncommitted
  operator-repair edit (the Escalation term section) and
  `scripts/test.sh` now holds the node's gate battery — both node-seed
  surfaces, COMMIT's to carry. (2) The author reruns used `--quick`; the
  pinned evidence pages state quick = full and the printed battery
  counts confirm it — no gap, but the final report should name that
  equivalence when it cites the reruns. (3) The provisional
  `refuted-as-stated` rests on reading the corpus-selection path as
  claim-bearing; the report argues this explicitly and honestly records
  that the instrument's core agreement survived the disjoint leg — the
  commissioner grades the reading; iteration 2's filing should keep both
  statements adjacent, and could strengthen (d) by one sentence
  preempting the narrow reading ("the clause's own sentence scopes the
  whole evidence calculus, and the corpus identity is checker-asserted
  content"). (4) The L200 singleton probe is a preserved candidate only;
  its confrontation with L200's consequence sentences (the k0 > B strict
  inequality vs the k0 = B = 2t family, and what "L7-style family"
  requires beyond singleton scale-intersection) is iteration 2's
  mathematics.
- Fingerprint (after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  claim-bearing surface outside the node tree is untouched), produced by
  exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots`.
