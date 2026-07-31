---
name: audits
desc: |
  The audit ledger: one entry per iteration verdict on the central
  product, landed by the attached AUDIT seat.
tags: []
sources: []
created: 2026-07-31T06:36:59Z
updated: 2026-07-31T06:36:59Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-07-31T06:36:26Z — 90.1

**Central product:** the verdict-bearing verification report at
`.fractal/main.collatz.port.verify_rigidity/REPORT.md` (with harness at
`.fractal/main.collatz.port.verify_rigidity/harness/` and `RECORD.md`
pointing at both), filing eight per-component verdicts on the frozen
keyhole-rigidity docket: C1/C2/C3/C5/C6/C8 refutation-failed, C4/C7
refuted-as-stated.

**Verdict: SURVIVED** — not refuted by this pass.

Reasons, each re-derived from artifacts, never from the record's
self-assessment:

- **Contract complete.** The skeleton is exactly the 43 mandated
  second-level headings in the mandated order; every (b) section carries
  all 16 checklist items (8 canonical modes + 8 named patterns) with
  not-applicable filed as verdicts; (c) re-derives up to three weakest
  steps per component; (d) exhibits rather than asserts; (e) reads the
  live ledger; verdict words are spelled in full throughout; the header
  block names vehicle, branch, pin, and every rooted path; the
  independence section carries the four isolation facts, the subscription
  check, the empty inbox-arrival log, and the deliberate `helm/chart.md`
  exclusion ruling; the C8(e) L601 dual reading is filed per the seed's
  mitigation clause; batch-internal ordering is stated (C5 after C2).
- **Load-bearing evidence re-ran green in my hands.** Fresh
  `python3 .fractal/main.collatz.port.verify_rigidity/harness/run_all.py`
  (output at node `tmp/audit/run_all_fresh.out`): exit 0, all 8 legs
  pass, all 8 `--negative-control` mutations exit nonzero, both
  refutation exhibits printed live.
- **C7 exhibit verified independently of the harness** by direct
  `git show` reads of the pin: `main.py`'s `SPINE` carries 9 rungs;
  `question3_sharp.py`'s `both` list carries only (5,3),(8,5),(19,12) of
  them yet prints "contains the whole pinned transport spine"; the card's
  own L** display defines the spine as (5,3),(8,5),(19,12),(65,41),
  (84,53),…; the card's How-to-verify advertises only
  `python3 evidence/main.py`, and `main.py` neither imports nor invokes
  the sharp driver (its `question3_impossibility` is a local function,
  not the script). The five omitted rungs match the report exactly.
- **C4 exhibit verified by hand arithmetic.** At rung (5,3): D=5,
  5·6=30<32 so r(ν)=0 for ν∈{0..6}, and ν=7 gives 35 mod 32=3, r=3≠0 —
  the zero fiber on the pinned spine is exactly {0..6}; T(0)=0 forever
  while 1..6 all reach 1. The card's closing sentence "Collatz-truth is
  not invariant under ν↦ν+Δ" is unproved under the positive-domain
  reading its own L*-contrast sentence forces (under the Z_2 reading the
  noninvariance would be witnessed by (0,1), but then the same
  paragraph's "the bare iff is well-posed" on L* would be false by the
  identical pair — the paragraph fails under every consistent domain
  assignment, so refuted-as-stated stands; the report's chosen reading
  is the card-forced one).
- **Report-killers hunted, none found.** Both claimed attacks are
  computed with assertions inside legs (`leg_chaining.py` asserts
  `zero_fiber == [0..6]` and the reach-one facts;
  `leg_evidence_coverage.py` re-archives the pin and AST-parses it), not
  asserted in prose; every leg's docstring names its failing input and I
  watched each negative control exit nonzero.
- **(e) ledger reads verified**: `git show main.collatz.port:math/lemmas.md`
  rows match the report — L261 proved/2, L315 proved/2, L568 proved/0,
  L601 proved/0, L527 open, no standing marks.
- **Isolation held at this seat**: inbox 0 total, subscription table
  empty, no stray writer of this node's tracked paths running.

Observations (no label correction required, nothing overstated in
tracked text): the header block's sibling-surface disclosure lists the
section span read for locating the two in-scope sections plus the
dependency/How-to-verify sections needed for (e) and reruns — honest
disclosure, not a scope breach. Harness `__pycache__` is git-ignored and
cannot land in the commit.

**Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
empty-blob hash — the corpus surface carries no diff and no untracked
file; the entire product lives under the excluded node tree, exactly as
the verify profile requires). Exact command run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_rigidity/.fractal/main.collatz.port.verify_rigidity" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_rigidity/.fractal/main.collatz.port.verify_rigidity/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_rigidity/.fractal/main.collatz.port.verify_rigidity/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
