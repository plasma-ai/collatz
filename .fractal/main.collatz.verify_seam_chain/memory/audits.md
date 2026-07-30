---
name: audits
desc: Audit ledger — one verdict entry per iteration on the iteration's central product.
tags: []
sources: []
created: 2026-07-30T01:14:46Z
updated: 2026-07-30T01:14:46Z
---

# audits

## 28.2

**Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
**Timestamp:** Thu Jul 30 02:05:46 UTC 2026.
**Central product:** `REPORT.md` (node directory) — the Lot 2 verdict-bearing
section `# Lot 2 — even-bank ledger cap`, closing verdict `refuted-as-stated`,
carried by the disjoint harness `harness/lot2/verify_lot2.py`.

**Verdict: SURVIVED** — not refuted by this pass. Reason, concretely:

- Contract check, clause by clause, passed: header block (vehicle, branch,
  pin, six rooted frozen paths with byte-verification) present; (a)
  whole-statement restatement carries the quantifiers and fences I
  cross-read on the frozen bytes (half-open cut, constant-2 cap, fence word
  with κ_j and the <31 / <45 chain, clause (f) with the bank on the
  restrictive left, the four-way dichotomy BOTH directions, the epsilon
  clause as infinitely-often necessary only, grammar words fenced from orbit
  realization); (b) files a verdict on all 8 canonical modes and all 8 named
  patterns in verify.md's order plus the four docket-specific named hunts,
  not-applicable filed as a verdict; (c) re-derives the three weakest steps;
  (d) exhibits the attack with printed output, exact rerun command, and
  three live negative controls each naming its failing input; (e) reads the
  live parent ledger at `d07c755a` — my fresh read agrees row for row
  (L577/L578/L579/L393/L341/L535 tier 0; L29/L259/L325/L326/L330/L343/
  L378/L379/L521 tier 1; L527/L528 open); Independence carries the four
  isolation results as command output; the verdict word is spelled in full.
  The REPORT.md diff is a single pure-insertion hunk after Lot 1's close —
  Lot 1's closed section is untouched.
- Load-bearing re-runs, fresh in `tmp/audit/`: the harness at its exact
  stated command printed byte-identical output to `harness/lot2/output.txt`
  (`diff` empty, exit 0); negative controls `--cut-mode include-next`
  (FAIL telescope-window-cut A=3 g=1, exit 1) and `--stage-extra-gains 0`
  (FAIL stage-extra-gain n=0, exit 1) fired live with the advertised lines;
  the frozen author driver reran to `OVERALL PASS`, all eight mutations
  fired, output BYTE_MATCH against frozen `run.log`, SHA-256
  `a4cc554cf1c34e8f50cae8263b67ea753faa720c6bfccaaa1ca77b6d42c5e309` equal
  to the report's citation.
- Report-killer hunt, negative: no claimed-but-unexhibited attack — I
  re-derived the fatal series bound by hand (gain blocks multiply 2^{-R} by
  8/9, loss blocks by 4/3; A_n = floor(rB_n)+2 with the harness-certified
  exact margin rα−β > 346109/186833174528 > 0 gives T_{n+1} < (8/9)T_n;
  gain run < 8T_n, reversed loss run < 4T_{n+1}, total < 108) and confirmed
  both defects on the frozen bytes: evidence builds the word as
  `[(2,1)]*A + [(1,1)]*B` per stage (batched), never sums the series, yet
  page lines 211–219 assert `R_j = Θ(log_2 j)` and `Σ2^{−R_j} = ∞`
  unconditionally — interior peaks are Θ(j), the series converges; and
  evidence lines 303–304 cross-pair the enclosure endpoints
  (`net_lo = A*up_lo + B*dn_hi`, `net_hi = A*up_hi + B*dn_lo`), neither a
  valid bound, exact missing widths 1/16 at stage 8. No tautological leg:
  the certifying leg's requires (stage-extra-gain, frozen-stage-A,
  fixed-stage-rule margin, cross-pair inequalities, exact 8/4/108 geometric
  identities) each fail under a named input, two demonstrated live this
  step.
- The surviving-clause scoping is honest: telescope cut, factorization, cap,
  fence-witness <31/<45, both equivalence legs, epsilon direction, and the
  L393 cell identification survived on my re-derivation; the refutation
  rides only the stage-doubled witness sentence, exactly as located, with
  repair shape filed and not applied.

**Fingerprint** (recorded after all writes; exact command text below):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_seam_chain/.fractal/main.collatz.verify_seam_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_seam_chain/.fractal/main.collatz.verify_seam_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (run with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_seam_chain/.fractal/main.collatz.verify_seam_chain`;
the claim-bearing corpus surface is again empty — the tracked project diff
has no lines outside the excluded node tree and memory, and every untracked
path lives under the excluded node tree, so the token hashes empty input, as
expected for a verify node whose product lives under its own tree).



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
