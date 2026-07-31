---
name: audits
desc: The audit ledger — one verdict entry per iteration's central product
tags: []
sources: []
created: 2026-07-31T05:46:02Z
updated: 2026-07-31T05:46:02Z
---

# audits

***

## Claude Fable 5 — 2026-07-31T05:46:02Z — 87.1

**Central product:** the pooled verification report scaffold at
`.fractal/main.collatz.verify_repair_regrade/REPORT.md` (exact seven-lot
contract skeleton, header block, Independence) with two closed lots: Lot 1
`floor_forced_word_law` verdict `refuted-as-stated`; Lot 2
`dual_completion_demand_law` verdict `refutation-failed`; runnable disjoint
harnesses under `harness/lot1/` and `harness/lot2/`; `RECORD.md` pointing at
sections and legs.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each checked from
artifacts and fresh re-runs in `tmp/audit/`:

- Contract, clause by clause: skeleton headings exact (7 lots × 7
  subsections + header + Independence + cross-lot + summary); lots 3–7 carry
  the verbatim PENDING line; verdict words spelled in full everywhere.
- Lot 1's verdict-bearing leg re-run fresh:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py`
  reproduced the report's nine-line block byte-identically, exit 0. The
  pinned Band lemma (frozen `_index.md`, "Band lemma" display) was read from
  `git show e6870cdc...:...floor_forced_word_law/_index.md` and carries NO
  initial-error fence; the counterexample (τ≡0 through j=10 then slope α/2,
  all-two prefix ⇒ ρ₁₀ = 10α, and 9^10 = 3486784401 > 2147483648 = 2·8^10 so
  10α > 1) satisfies every pinned hypothesis and violates the conclusion at
  j = J = J₀ = 10. Restatement fidelity confirmed against pinned bytes; the
  harness computes the comparison exactly (Fraction units of α), no
  hardcoded verdict.
- Lot 2's verdict-bearing leg re-run fresh:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot2/verify.py`
  reproduced its block byte-identically, exit 0. Fourth-lane exclusion span
  verified against the pinned page (section heading at ~line 109); batch
  dependency subtlety handled correctly in (e) — lot 2 consumes only the
  separately-certified c=2 band fragment (N≥74), not lot 1's refuted
  universal lemma, with the dual reading filed.
- Live-ledger (e) re-checked directly: L260 tier 2; L10, L115, L268, L325,
  L379, L440, L577, L579, L683 all proved tier 1, no stale marks — matches
  both lots' dependency sections.
- Report-killer hunt: no claimed-but-unexhibited attack (both attacks print
  exact integers, reproduced fresh); no tautological leg (every leg names
  its failing input; mutation teeth show printed witnesses, e.g. lot 2's
  eight red witnesses, lot 1's fresh mutation fields).

**Recorded deviation (not a refutation, commissioner grades it):** EXECUTE
read inbox message `077F7D02` (priority 8, from `main.collatz`) although the
verify seal's sole exception is KILL/STOP. Forensics run at this audit: the
message is the commissioner's reply to this node's own PREPARE
pin-discrepancy query `6FF7A12C`; its full body (re-read at audit, already
receipted) contains only the freeze confirmation
(`e6870cdc2986eeecde8f1314de3e7c2674313b85`), the seed-defect
classification of the stale `363fde28...` literal, and an instruction to
record the UUID beside the Independence pin resolution — no route, verdict,
or expectation content. The freeze resolution it confirms was established
independently at PREPARE from pinned bytes before the message existed. The
read is disclosed in REPORT.md's Independence section with an accurate
content characterization. The blind substantively held; the letter-level
seal deviation is on record for the commissioner's grading.

**Nit for COMMIT:** `harness/lot1/__pycache__/` and
`harness/lot2/__pycache__/` are py_compile artifacts — exclude or remove
before committing the node tree.

**Audited-state token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash: the corpus surface outside the node tree and memory is
untouched — no tracked diff, no untracked project files). Exact command run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
