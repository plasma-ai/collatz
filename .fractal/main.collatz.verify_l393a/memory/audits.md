---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration,
  model stamp, timestamp, central product, verdict, and the
  audited-state fingerprint.
tags: []
sources: []
created: 2026-07-30T06:45:24Z
updated: 2026-07-30T06:45:24Z
---

# audits

## Claude (Fable 5, claude-fable-5) — 2026-07-30T06:45:24Z — 39.1

**Central product:** the verdict-bearing verification report
`.fractal/main.collatz.verify_l393a/REPORT.md` (552 lines) over the frozen
L393(a)+(b) lot at pin `a4704788ed8a73ab7c6cef0aa2532ca27a86d24e`, filing
**refuted-as-stated**, with `RECORD.md` pointing at its decisive section and
the disjoint harness `scripts/verify_l393_ab.py`.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, leg by leg:

- **Contract completeness:** header block, (a) restatement (quantifiers, the
  one-direction fence, the dip display, and the refuted consequence sentence
  all carried), (b) all 8 canonical modes + all 8 named patterns with explicit
  per-item verdicts, (c) three weakest steps re-derived, (d) attack exhibited
  with rerun commands beside printed output, (e) live-ledger table,
  Independence with the four isolation results as command output. Verdict
  word spelled in full in three places. No missing part; not void.
- **Refutation fairness re-checked against frozen bytes:** frozen
  `_index.md:36-37` carries "the cell's emptiness is what makes the
  factorization exact, not just sufficient" inside clause (b)'s statement;
  frozen `_proof.md` derives `FLOOR <=> kill(DIV) AND kill(FD)` by pure
  partition logic (both divergent-sum cells empty) BEFORE asserting "EXACT
  rather than merely sufficient because of (b)". Under the page's own
  definitions the equivalence is a partition tautology; (b) (= fake-DIV cell
  empty) is consumed in neither direction. The charter's
  consequence-sentences-are-claim-surfaces pattern makes that sentence
  independently refutable, and it sits inside the lot. The report's reading
  is textually accurate (citations verified against the frozen bytes) and
  its verdict scope is honest: every mathematical display survives; the
  defect is the advertised dependency; two repair shapes filed; nothing
  repaired by the verifier.
- **Weakest steps re-derived by this seat:** the liminf dichotomy, the
  fake-DIV pigeonhole (x_p = x_0 P_p R_p bounded at tame indices +
  distinctness), the W-tame bridge (3^{O_k} <= 2^{N+W} at odd time k = e_p
  is exactly R_p <= 2^W), and the dip-cost chain (P_p >= 2^{d-W}/x_0, then
  sum >= 3 ln P_p from the live L325(c) lower constant) — all correct as
  reported.
- **Fresh re-runs (this seat's own scratch, `tmp/audit/`):** the normal
  harness command reproduced byte-identical output and exit 0
  (`tmp/audit/rerun_normal.txt`); `--mutation assert_b_required` printed the
  recorded [FAIL] at A,B,C,D=(1,0,0,0) and exited 1
  (`tmp/audit/rerun_assert_b_required.txt`); `--dip-constant 100` printed
  the certified violation at seed=31,p=29,W=6,d=11 and exited 1
  (`tmp/audit/rerun_dip_constant_100.txt`); `--log-terms-cap 1` exited 2.
  No claimed-but-unexhibitable attack; no toothless leg — the truth-table,
  dip, and bracket legs each fail on their named inputs.
- **Live ledger re-read at audit time** (parent commit
  `15954589c3541fc1fb38d7e903070c0ae51d9196`, `git show`, read-only): L325,
  L326, L330, L343 proved tier 1; L341, L346, L535, L565, L393 proved
  tier 0; no stale standing — the report's (e) table is exact.
- **Fences held:** no tracked project file changed; everything lives under
  the node's own directory; no merge, no subscription, inbox 0/0.

No tracked-file label correction needed: the verdict SURVIVED, and no tracked
text overstates the evidence.

Fingerprint command (run after all writes, exactly as run — `NODE_DIR` was
unset in the fresh shell, so it was exported first to the node directory):

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393a/.fractal/main.collatz.verify_l393a" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393a/.fractal/main.collatz.verify_l393a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393a/.fractal/main.collatz.verify_l393a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Fingerprint token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
empty-input hash: the claim-bearing corpus surface outside the node tree and
memory is untouched — no tracked diff, no untracked project files).
