---
name: audits
desc: Audit ledger — one verdict entry per iteration on the iteration's central product.
tags: []
sources: []
created: 2026-07-30T01:14:46Z
updated: 2026-07-30T01:14:46Z
---

# audits

## 28.1

**Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
**Timestamp:** Thu Jul 30 01:14:46 UTC 2026.
**Central product:** `REPORT.md` (node directory) — the Lot 1 verdict-bearing
section `# Lot 1 — reset-toll ceiling`, closing verdict `refuted-as-stated`,
carried by the disjoint harness `harness/lot1/verify_lot1.py`.

**Verdict: SURVIVED** — not refuted by this pass. Reason, concretely:

- Contract check, clause by clause, passed: header block (vehicle, branch,
  pin, rooted paths) present; (a) whole-statement restatement carries the
  quantifiers and fences I cross-read on the frozen bytes; (b) files a
  verdict on all 8 canonical modes, all 8 named patterns, and the docket's
  tie-INCLUSIVE named check in its own item (survived, with the seed-27
  anchor-18 tie witness I re-traced by hand on the actual orbit:
  x_18 = 175, A = 891 = 3^4·11, g = 1, d' = 1, m' = 223, reset = carry = 1);
  the two pointed-elsewhere disciplines are filed under their home rules in
  (d), not as (b) line items; (c) re-derives three weakest steps; (d)
  exhibits the attack with printed output, exact rerun command, and per-leg
  failing inputs; (e) reads the live parent ledger — my fresh read agrees:
  L577/L578/L579/L393 tier 0, L29/L379/L325/L326 tier 1, L428/L527/L528
  open; Independence carries the four isolation results as command output;
  the verdict word is spelled in full.
- Load-bearing re-runs, fresh in `tmp/audit/`: the harness at its stated
  rerun command printed byte-identical output to `harness/lot1/output.txt`
  (`diff` empty, exit 0); the named negative control `--actual-max-seed 62`
  exited 1 with the advertised FAIL line; the author's frozen
  `evidence/main.py` reran to SHA-256
  `6f5c8c1946e04594ce3531ecf5e69da84e0e2113093e96a1f70437a4b947a0a8`,
  equal to the frozen `output` byte-for-byte, and the four counts the
  report quotes (48028/36059/11493/25496) appear in the fresh output.
- Report-killer hunt, negative: no claimed-but-unexhibited attack — I
  re-derived both countermodel words' admissibility by hand under the
  one-block recursion Q_j = max(0, 3d_{j+1}−2g_j, Q_{j+1}−2g_j−2d_{j+1})
  (V=1: Q=(4,7,13,19,25); V=0: Q=(0,4,7,13,19,25)) and re-checked the
  exact certificates 3^17 > 2^22, 2^40 > 3^18 (⟺ 9 > 5/(5−2log2 3)),
  32/27 > 1, and seed 63's 3^11 = 177147 > 2^16 = 65536 with
  2E = 10 < 15 = 3(O−d_source); no tautological leg — every leg is
  require()-guarded with a named failing input, and the mutation controls
  fire (negative control demonstrated live this step).
- The fatal finding is real on the frozen bytes: the vacuity paragraph
  (page lines 133–147) sums toll (a) over "an anchor subsequence" and
  concludes on the average SAMPLED depth, while toll (a) controls only each
  sampled anchor's consecutive successor; the page's own H2 bridge (lines
  201–219) supplies only cofinally many bounded-clearance pd anchors, and
  the absorption needs a consecutive tail. The nonfatal wrong-direction
  inference at lines 126–128 ("dropping log_2 P > 0 leaves Σ Q_j ≥ S1") is
  verbatim on the frozen bytes and correctly scoped as repairable.
- Fences held: `git status` shows only this node's untracked scaffold; no
  corpus surface touched; Lot 2 not adjudicated, no verdict formed on it.

**Fingerprint** (recorded after all writes; exact command text below):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_seam_chain/.fractal/main.collatz.verify_seam_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_seam_chain/.fractal/main.collatz.verify_seam_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (run with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_seam_chain/.fractal/main.collatz.verify_seam_chain`;
the claim-bearing corpus surface is empty — the tracked project diff has no
lines and the only untracked path is the excluded node tree, so the token
hashes empty input, as expected for a verify node whose product lives under
its own tree).

***
