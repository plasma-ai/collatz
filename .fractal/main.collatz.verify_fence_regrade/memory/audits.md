---
name: audits
desc: Audit ledger — per-iteration verdicts on the node's central product.
tags: []
sources: []
created: 2026-07-31T19:15:27Z
updated: 2026-07-31T19:15:27Z
---

# audits

## 116.1

Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
Timestamp: `2026-07-31T19:15:27Z`. Label: `116.1`.

Central product: the verdict-bearing repair-regrade report at
`.fractal/main.collatz.verify_fence_regrade/REPORT.md` (Lot 1
`refutation-failed`; Lot 2 `refuted-as-stated` on the EXTREMAL
approached-from-below clause), with keeper harness under
`.fractal/main.collatz.verify_fence_regrade/harness/` and pointers in
`RECORD.md`.

Verdict: **SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts, never from the record's self-assessment:

- Contract check, clause by clause against `wiki/nodes/verify.md`: header
  block (vehicle/branch/pin/rooted paths) present; Independence carries the
  four isolation facts, the subscription and inbox checks, the seed-defect
  carry (UUID 105D47E4), and the blind attack-ordering commit `5ac83925`;
  both lots carry (a)–(e), 16 explicit checklist line items each
  (not-applicable filed as verdicts), weakest steps re-derived, strongest
  attack exhibited with exact integers, dependency check against the live
  ledger (`git show main.collatz:math/lemmas.md`; L260 tier 2 is the only
  load-bearing external premise); verdict words spelled in full; cross-lot
  ETCF import section present. No missing part, so no voiding defect.
- Report-killer 1 (attack claimed but not exhibited): ABSENT. The attacked
  clause exists on the pinned bytes exactly as characterized — the EXTREMAL
  paragraph of the pinned Lot 2 page asserts the limit along `K_i=d_i+2` is
  "approached from below (finite-ladder deficit `≈ (9/10)(3/5)^m`)", with no
  executed-range fence.
- Report-killer 2 (leg passes regardless): ABSENT. Fresh audit reruns in
  `tmp/audit/`: `harness/lot2/disjoint_lp_and_automaton.py` reproduced the
  report's printed output byte-for-substance (counterexample `i=58`,
  `10p−19K=4`, `EVENTUALLY_ABOVE_19_10_FROM_I=58`, `OVERALL=PASS`, exit 0);
  its named red input `--drop-hereditary` printed Case B minimum `3/4`,
  `OVERALL=FAIL`, exit 1. `harness/lot1/disjoint_schedule_space.py`
  reproduced its printed block (126/126, 17325, 4032, `OVERALL=PASS`,
  exit 0); `--mutate-head` printed `OVERALL=FAIL`, exit 1.
- Independent third-route arithmetic (audit-authored,
  `tmp/audit/independent_check.py`): brute-force substring enumeration on
  the actual word `1^{d_0}0 1^{d_1}0…` agrees with the page's exact factor
  formula at `K∈{23,37,64,128}` (24/39/91/215), and direct formula
  evaluation gives `10p−19K = −11,−6,−1,4,6,6` at `i=55..60` — the
  crossover at `i=58` with exact integers matching the report
  (`d_58=157782180676562`, `K=157782180676564`, `p=299786143285472`).
- Author-leg rerun artifacts under `tmp/execute/` all carry the tails the
  report quotes (green legs 0 failures; both copy-mutations `failures=1`;
  ETCF mutant assertion-stop).
- The open completion gate is real: `wiki update --path math --check`
  reprints "Would update: …escape_time_complexity_floor/evidence/_index.md;
  1 file would change" — a frozen-corpus defect outside this node's write
  fence, correctly routed to the claim owner by priority-8 radio
  (UUID FD2BD48D) with no finish claimed.

No tracked-label correction was needed; no tier is asserted anywhere in the
product.

Fingerprint (recorded last, after all writes): token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — every
change this iteration lives under the excluded node tree and memory, so the
corpus claim-bearing surface is untouched). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_regrade/.fractal/main.collatz.verify_fence_regrade`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_regrade/.fractal/main.collatz.verify_fence_regrade/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_regrade/.fractal/main.collatz.verify_fence_regrade/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
