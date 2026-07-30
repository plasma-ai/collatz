---
name: audits
desc: Audit ledger — one verdict entry per iteration on the central product.
tags: []
sources: []
created: 2026-07-30T19:50:59Z
updated: 2026-07-30T19:50:59Z
---

# audits

## claude-fable-5 — 2026-07-30T19:50:59Z — 56.1

**Central product:** the verdict-bearing report `REPORT.md` (node dir root)
on the repaired L393(a)+(b) docket at pin
`363fde285d4b853069cfe1c820ea5d7b50278498`, verdict **refutation-failed**,
carrier `harness/verify_l393_repaired.py`.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each from
printed output produced fresh in `tmp/audit/`:

- Contract check clause by clause against `wiki/nodes/verify.md`: header
  block (vehicle, branch, pin, rooted read paths) present; (a)
  whole-statement restatement carries the (a)/(b) clause split, the
  one-direction-only fence on (b), the partition-only exactness sentence,
  the quantified dip cost, and out-of-verdict (c)/(d) for whole-row
  fidelity; (b) files all 16 checklist verdicts (8 canonical + 8 named),
  not-applicable as verdicts, the two pointed-elsewhere disciplines
  checked at their home rules; (c) three weakest steps re-derived; (d)
  strongest attack exhibited with exact rerun commands beside printed
  output; (e) dependency table read from
  `git show main.collatz:math/lemmas.md`; Independence carries the four
  isolation results as command output; verdict word spelled in full. The
  six named docket checks each have their own section. Zero machine-local
  paths in the report (`grep -c '/Users/'` = 0).
- Load-bearing carrier re-run at its exact stated command
  (`tmp/audit/disjoint_rerun.txt`): byte-identical PASS lines — claim/proof
  SHA-256 `9a6e974c.../42ba0161...`, seed digest `ac63a089...`, 3578
  affine rows, 45472 tame/dip checks, `ALL DISJOINT REPRODUCTION LEGS
  PASS`, exit 0.
- Teeth fired fresh: `--mutation assert_b_required` exits 1 with the
  A-only counterexample `{'A': 1, 'B': 0, 'C': 0, 'D': 0}`
  (`tmp/audit/mut_b.txt`); `--mutation offset_recurrence` exits 1 failing
  first at `seed=192469,p=1,lhs=577408,rhs=577409`
  (`tmp/audit/mut_o.txt`); `--mutation dip_shift` and wrong `--pin
  a4704788...` print `DISJOINT REPRODUCTION FOUND A FAILED ASSERTION`
  (`tmp/audit/mutation_teeth_rerun.txt`). No decorative leg found: every
  leg's failing input is named in the report and the ones exercised fail.
- (e) re-verified independently at audit time against parent head
  `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`: L325 tier 1 (sole (a)/(b)
  premise), L330/L343/L683 tier 1, L341/L346/L535 tier 0 ((c)/(d)-only,
  disclosed), L260/L261 tier 2, L393 tier 0, zero `stale` hits — matches
  the report's table exactly. Pinned `depends_on` = {L325, L330, L341,
  L343, L346, L535}, consistent with the report's classification.
- Harness discipline: no float/log/Fraction usage in
  `harness/verify_l393_repaired.py` (sole grep hit is a SHA-256 constant)
  — exact integers only.
- Frozen primary leg re-run quick mode: identical twelve `[ok]` lines,
  `ALL CHECKS PASS (12 checks)`, exit 0
  (`tmp/audit/primary_quick_rerun.txt`). Pinned card spot-checks: the
  partition-only exactness sentence is in the statement; the historical
  defect sentence appears only inside the card's explicit
  refuted-as-stated repair record.

**Named open item (not a report defect; next seat's to close before
finish):** the branch-committable `RECORD.md` pointer is missing.
`tmp/execute/RECORD.md` satisfies the step canon's pointer duty (stamped
56.1, points at `REPORT.md` → `## Verdict` and the harness leg) but
`tmp/` is git-excluded (`.git/info/exclude:86`), so it can never reach
the branch, while completion requirement 1 pairs `RECORD.md pointing at
it` with `REPORT.md on this node's branch`. The plan's done-condition 4
(node-dir-root `RECORD.md`) is unmet as written; the execute record's
"every item in PLAN's EXECUTE done-condition is present on disk" line
overstates by exactly this item (untracked scratch, left as-is). The fix
is a two-line pointer file at the node dir root; this seat's pen is
labels only, so it is not created here.

**Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
hash — the claim-bearing corpus surface outside memory and the node tree
is untouched, as a verify steward's must be). Exact command run, from the
worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393a_regrade/.fractal/main.collatz.verify_l393a_regrade &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393a_regrade/.fractal/main.collatz.verify_l393a_regrade/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393a_regrade/.fractal/main.collatz.verify_l393a_regrade/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
