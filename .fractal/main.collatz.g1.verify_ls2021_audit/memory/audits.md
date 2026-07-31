---
name: audits
desc: The node audit ledger — one verdict entry per iteration, landed before any correction or fingerprint.
tags: []
sources: []
created: 2026-07-31T12:36:33Z
updated: 2026-07-31T12:36:33Z
---

# audits

***

## Claude Fable 5 (claude-fable-5) — Fri Jul 31 13:23:45 UTC 2026 — 102.1

**Central product:** `REPORT.md` at the node root — the LS-2021
(arXiv:2101.12747v1) Theorem 1 adversarial audit carrying the verdict
`GAP-AT-REAL-TO-2-ADIC-APERIODICITY`.

**Verdict: SURVIVED** — not refuted by this pass.

Concrete grounds, each re-derived from artifacts, never from the record's
self-assessment:

- **Fetch record re-verified.** All three hashes recomputed and identical
  (PDF `e4c5bc…584b9a`, source archive `167331…f56771`, unpacked TeX
  `6a60a8…4cf49`); `file` reprints "PDF document, version 1.4"; the abs
  page's submission history block shows `[v1]` Fri, 29 Jan 2021 18:58:24
  UTC and no v2 anchor exists — sole version v1 confirmed.
- **Statement fidelity confirmed.** Theorem 1 sits at TeX lines 218–224
  exactly as the report cites; the report's transcription matches the TeX
  word-for-word including the display's trailing comma and the paper's
  own title typo ("Conjeture").
- **The attacked passage is quoted faithfully — no strawman.** Read
  independently in the pdftotext extraction: after (15) the paper prints
  "If ΦR(v) is an irrational number, then the inverse limit lim← ΦR(v) is
  a 2-adic integer which is aperiodic, because the irrational ΦR(v) does
  not admit an eventually periodic 2-adic expansion"; after (16) it
  prints "ΦR(v) ∉ Q\\Qodd, because numbers of Q\\Qodd have no 2-adic
  expansion"; and the proof of Theorem 1 prints "which implies ΦR(v) ∉
  Qodd. From (15) and (16) it follows that the 2-adic Φ(v) is aperiodic"
  — exactly the B4/B6/B7 characterization. The report's gap is the
  paper's printed inference, load-bearing in the high-density branch.
- **No printed rescue exists.** A whole-paper search for "eventually
  periodic"/"2-adic expansion" turns up only the audited passage, a later
  restatement, and background — no lemma stating or proving the needed
  real-to-2-adic transfer for Φ-prefix sums, matching the report.
- **Machine legs re-run fresh** in `tmp/audit/` (rerun_bridge.out,
  rerun_completion.out, rerun_lemma23.out): all three byte-identical to
  the preserved outputs after stripping the transcript command line
  (printed diffs empty). Scripts read line-by-line: exact
  Fraction/integer arithmetic only, and none is vacuous — each leg's
  failing input is real (Example-2 value or residue-compatibility
  mismatch fails the bridge leg; a wrong valuation, even denominator, or
  broken error bound fails the counterexample leg; the paper's
  same-height equality holding at the L=4 witness fails the Lemma-23
  leg). The counterexample families check out by hand: v2(2^n/(2^{n+1}−1))
  = n with real error 1/(2(2^{n+1}−1)); v2(r_n−1) = n with real limit
  1/2; the √2 family's exact squared-error bound holds.
- **Sub-claims verified in the primaries.** Lemma 23's printed proof does
  assert "reach the same height h = ⌈(L−1)α⌉" (refuted at the witness:
  2 ≠ 3, while minimality actually gives ≤ ⌊(L−1)α⌋, as the report
  says); Lemma 24's Qodd branch does assert "Thus the function Tvi does
  the same as the map T, and v is the aperiodic parity vector of ζ" with
  no printed derivation; Monks–Yazinski Theorem 2.7(b) in the fetched
  primary states ln2/ln3 ≤ liminf κn(x)/n for divergent x ∈ Qodd, as the
  report's chain item 2 claims.
- **Contract check** (verify.md report contract mapped onto the
  mission-fixed shape): restatement — verbatim, stronger than (a);
  checklist — the mission's three named two-completion failure modes each
  explicitly dispatched, clean ones included; weakest steps re-derived —
  B1/B2 and Lemma 23's conclusion, in the report's own words; strongest
  attack exhibited, not asserted — exact printed counterexample families;
  dependency check — the report consumes ZERO corpus claim rows (fence
  honored; nothing to check against the ledger; filed explicitly in
  "What this report is not", never silence). Verdict token single,
  fixed-vocabulary, spelled in full on the first nonblank Verdict line.
  Independence section carries the four PREPARE isolation facts, the
  subscription removal, and the zero-arrival inbox seal. No tier word,
  no machine-local path in the report (grep clean).
- **Report-killer hunt negative.** The claimed attack is exhibited
  (faithful quotes + exact families, re-run); no leg passes independently
  of what it tests (failing inputs named above).

**Findings outside the product (no label correction owed; for COMMIT's
outbox line):**

1. Seed defect (non-blocking, worked around correctly): the deployed
   step charge `steps/02-EXECUTE.md` carries a different commission's
   docket (L260/L601/L577 word-residue rows) and never names LS-2021;
   NODE.md and the iteration plan govern, and EXECUTE followed them.
   PREPARE's `{{`-grep cannot catch a filled-with-wrong-content slot.
2. Committed out-of-fence baseline defect, reproduced fresh this pass:
   `tools reflint` prints duplicate ladder slug
   `clearance_carry_digit_correlation` (routes/ vs leads/ under
   `math/spine_potential/L527_g1_tower_kill/`). The tracked diff here is
   empty, so it is the frozen baseline's; not repaired (fence).

No tracked-file label overstates the evidence, so no correction addendum
is owed: the report claims a printed proof gap, explicitly disclaims
refuting Theorem 1, and asserts no tier.

**Audited-state fingerprint** (command run verbatim as recorded below,
after all writes):

- command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_ls2021_audit/.fractal/main.collatz.g1.verify_ls2021_audit/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_ls2021_audit/.fractal/main.collatz.g1.verify_ls2021_audit/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input
  hash: the corpus surface carries no tracked diff and no untracked file
  outside the excluded memory/node tree, i.e. the token certifies an
  untouched corpus, exactly as this steward's fences require. The
  verdict-bearing product itself lives under the node tree, outside this
  hash by design; its post-audit integrity is the commissioner's to
  grade.
