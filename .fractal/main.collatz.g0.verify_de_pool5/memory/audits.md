---
name: audits
desc: >
  The attached AUDIT seat's verdict ledger: one entry per iteration, model
  stamp, timestamp, central product, verdict (REFUTED / SURVIVED / UNRESOLVED /
  NO-OP), reason, and the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-30T18:33:26Z
updated: 2026-07-30T18:33:26Z
---

# audits

## 55.1

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-30T18:32:52Z
**Central product:** the lot-1 (`s1_size_lemma`) verdict section of
`report/report.md` — verdict `refuted-as-stated` on the pinned page's
reproducibility-note surface, mathematical S1/S2/Corollary-D package surviving
— plus the report scaffold (header, independence, six-lot skeleton) and the
`harness/lot1/` exhibit.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Header block carries
  vehicle, branch, pin, and the rooted read set. Independence section carries
  all four isolation facts as command output, the subscription self-check
  (two auto-wired rows removed before any read; `[]` at filing), and the
  empty-inbox log. Lot 1 files substantive (a)–(e); parts (b) covers all eight
  canonical modes and all eight named patterns item-by-item with
  not-applicable filed as verdicts, plus the two pointed-elsewhere
  disciplines; (c) re-derives three weakest steps in the verifier's own words
  (the matching-dominance route, S2's exact constants from 2/3 < ln 2 < 3/4
  and 3^5 < 2^8, Corollary D's cancellation and the m = 2 shape — each checked
  by this seat and sound); (d) exhibits the strongest attack with a stated
  rerun command; (e) reads `git show main.collatz.g0:math/lemmas.md`. Lots 2–6
  are explicit NOT-YET-AUDITED skeletons. Verdict words spelled in full
  throughout.
- **The refutation witness verified at source.** Frozen page
  `s1_size_lemma.md` glue item 1 states "The checker now pins this EXACTLY
  ... E_s - alpha·s ∈ (alpha-2, alpha-1) ... for the horizon it is now
  exact"; the frozen checker's section 3b sets `ALPHA = math.log2(3)` and
  gates only `-1.0 < mn and mx < 1.0`, and a grep of the whole frozen checker
  finds no exact-interval gate anywhere. The witness d = 9/10 is exact:
  3^5 < 2^8 gives alpha − 1 < 3/5 < 9/10 < 1. The classification
  `refuted-as-stated` is correct under the checklist's
  reproducibility-notes-are-claims mode, and the report scopes it honestly
  (not a counterexample to the three inequalities; lots 2/4 may not treat the
  page as verified support).
- **Load-bearing evidence re-run fresh** (`tmp/audit/rerun_lot1.txt`, printed
  output read this pass):
  `tmp/venv/bin/python harness/lot1/run_all.py --frozen-root tmp/frozen`
  ended `LOT1 HARNESS PASSED: 4/4 clean/finding legs passed and 4/4 planted
  controls/repairs flipped to nonzero`, exit 0. The verifier's exact-gate
  replacement leg passed all 429,614 seams; the independently certified CF
  digits match the known expansion of log2 3.
- **No decorative leg.** Each control fails at its named witness (S1 mutant
  first fails n = 4; S2 mutant fails from j = 2 across all rows; Corollary-D
  cap 5 fails at eps_0 = 6; the `exact_gate` planted repair flips
  `evidence_gate_gap.py` to exit 1 — the leg fails exactly when the defect is
  absent, including if the frozen carrier line were repaired). No floats in
  any verifier leg (grep clean).
- **Part (e) re-read this pass:** L328 tier 1, L372 tier 1, L375 tier 2,
  L337 tier 0, L618 tier 0, zero stale marks — identical to the report's
  claims.
- **Fences held.** `git status` shows only the node dir untracked; no tracked
  corpus file touched; no merge; inbox `0 unread (0 total)`; subscriptions
  `[]`. RECORD.md at the node root is current and names lot 2 next.

No tracked-text correction needed: no overstated label found — the report,
RECORD.md, and the execute record all state exactly what the reruns support.

**Fingerprint** (command run verbatim as recorded below; the whole product
lives under the node tree, so the token certifies the corpus surface alone):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
claim-bearing corpus surface is untouched, as the verify fence requires; the
entire product lives under the excluded node tree).

## 55.2

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-30T19:54:35Z
**Central product:** the lot-2 (`selector_theorem` post-surgery +
`selector_reduction`) verdict section of `report/report.md` — verdict
`refuted-as-stated` on both pages (checker-description surfaces; the
conditional selector mathematics, H4 surgery, exact +3 repair, and the 8–117
decision surviving the independent exact legs) — plus the `harness/lot2/`
exhibit and the RECORD.md/independence-section updates.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Parts (a)–(e) all
  substantive: (a) restates both pages in the verifier's own words; (b)
  covers every canonical mode and named pattern item-by-item with
  not-applicable filed as verdicts and the two pointed-elsewhere disciplines
  checked at their homes; (c) re-derives three weakest steps (this seat
  re-checked each: the v_3(K) dichotomy and letter-invalid tie route, the
  (A)-rule log form whose exact family `K·2^{b−E_A+1} < |D_j|/4` is
  equivalent to `E_A > log2 K + b + 3 − log2|D_j|` — the +3, not +2 — and
  the eleven-family/inverse-free chain); (d) exhibits both successful
  evidence attacks with a stated rerun command; (e) is filed dual-reading
  from the sanctioned `git show main.collatz.g0:math/lemmas.md`, re-read
  this pass: L328|1, L372|1, L375|2, L337|0, L618|0, no stale mark on those
  five rows (the ledger's stale marks sit on unrelated L302/L303). Verdict
  words spelled in full throughout.
- **Extraction integrity.** All four lot-2 inputs in `tmp/frozen` byte-match
  the pin (`diff` against `git show 89b835b8…:<path>`: BYTES_MATCH_FROZEN ×4).
- **Both refutation witnesses verified at source.** (1) The frozen page's
  zero-hit clause (`selector_theorem.md:244-245`) sits inside the
  `## Precise result` block (lines 44–285), and the page's verification
  contract (line ~654) advertises "the mandatory five-test battery against
  this page's precise-statement block"; the frozen checker's census section
  (`selector_certify.py:715-732`) gates only formal counts (8·C(q,3),
  8·C(q−1,3)) and phrase presence — no phrase covers the zero-hit clause.
  (2) The reduction page claims "**every** `0 <= r < j <= 13`" twice
  (`selector_reduction.md:109-110,158-159`); the frozen driver loops
  `range(4,14)` × `range(1,j−1)` — 65 pairs against 91 literal / 78
  charitable, `(0,2)` an exact omitted witness — and retains the obsolete
  `+2` in its docstring (lines 8–10) and `A_pred` (line 213).
- **Load-bearing evidence re-run fresh** (`tmp/audit/rerun_lot2.txt`,
  printed output read this pass):
  `tmp/venv/bin/python harness/lot2/run_all.py --frozen-root tmp/frozen`
  ended `LOT2 HARNESS PASSED: 3/3 clean/finding legs passed and 5/5 planted
  controls/repairs flipped to nonzero`, 8/8 runner verdicts PASS, exit 0.
  The mutation leg reproduced live: opposite zero/seven clause accepted by
  the frozen checker (rc 0, `failures=[]`); the genuinely gated census count
  80→81 rejected (rc 1).
- **No decorative leg.** The clean leg computes genuinely (exact integer
  search for A, eleven-family rational scans, direct j=8 rebuilds; any
  failure exits 1). The mutation leg is fully behavioral with a real
  gated-clause control. The coverage leg parses the actual frozen loops by
  regex; its planted "repaired" control models the repair by flag-override,
  so this seat additionally demonstrated the natural flip: a genuinely
  patched copy of all three defect surfaces (widened loops, +3 docstring and
  predictor, a gate phrase in the checker) run through the leg's real
  detection path returned exit 1 (`tmp/audit/repaired_root`). The report's
  sentence "removing the three source findings makes the finding leg
  nonzero" is therefore true behaviorally, not just by the override. No
  floats in any harness leg (grep clean); the mathematical leg imports no
  author code; the two finding legs invoke (never copy) the frozen checker,
  which is their purpose.
- **H4 binding note held.** The three surgery sites read clean at source
  (deleted-with-notation-retained at :101-120, the carried inequalities now
  conclusions of the level-free lemma at :152-173, the §5 branch at
  :560-577 consuming the lemma at candidate standing with the m=2, a_j=1
  pattern closed by `u_3 <= E_tau < b`); 12 literal H4 hits match the
  report's seven-site classification; no site asserts H4 holds.
- **Fences held.** `git status` lists only node-local files; no tracked
  corpus file touched; no merge; merge-base still the pin; inbox
  `0 unread (0 total)`; subscriptions header-only. RECORD.md is current and
  names lot 3 next; its 65/91/78 counts match the verified witnesses.

No tracked-text correction needed: no overstated label found — the report,
RECORD.md, and the execute record state exactly what the reruns support.
Quality observation (not a defect requiring correction): the clean leg's
three planted controls are short-circuit falsifiers on clean-leg witnesses
(disclosed in the execute record and report); the coverage control's
flag-override shape is compensated by this pass's behavioral demonstration.

**Fingerprint** (command run verbatim as recorded below; the whole product
lives under the node tree, so the token certifies the corpus surface alone):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash again —
the claim-bearing corpus surface is untouched; the entire lot-2 product lives
under the excluded node tree, whose post-audit integrity is the
commissioner's to grade).

## 55.3

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-30T20:58:42Z
**Central product:** the lot-3 (`j8_frame_rule` + `horizon_frame_rule`)
verdict section of `report/report.md` — verdict `refuted-as-stated` on both
pages (the j8 checker's unwatched precise-statement threshold; the horizon
exact-data table's floor logarithms labeled as logarithms; the finite frame
mathematics, both threshold triples, Lemmas E/R/V surviving the independent
exact route) — plus the `harness/lot3/` exhibit and the
RECORD.md/independence-section updates.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Parts (a)–(e) all
  substantive per page: (a) restates both frame rules with the four staircase
  cases and scope fences; (b) covers all eight canonical modes and all eight
  named patterns item-by-item with not-applicable filed as verdicts, plus the
  two pointed-elsewhere disciplines (evidence-tests-its-own-clauses failing on
  `j8_frame_rule.md` at its home rule); (c) re-derives three weakest steps per
  page (this seat re-checked the corner-reduction/threshold shape, the
  Lemma-R convergent-grid argument, and the F_0 parity/tie route — each
  sound); (d) exhibits both source-surface attacks with stated rerun
  commands; (e) is filed dual-reading per verify.md's sanctioned mitigation —
  strict-reading FAIL on the declared tier-0 L618(i)/(iii) consumption
  (verified at source: frozen `j8_frame_rule.md` lines 20 and 138 consume
  L618 explicitly), pending-reading clear, page verdicts riding the source
  witnesses either way. Verdict words spelled in full throughout.
- **Both refutation witnesses verified at source with this seat's own
  arithmetic.** (1) The frozen `rule_certify_j8.py`'s `kill_tests` gates
  census strings and fence phrases in the precise-statement block but never
  compares the F_0 threshold to its hard-coded 64; the mutation target
  `F_0&S_1\ge64` (page line 76) sits inside the PRECISE STATEMENT sentinels
  (lines 26–134). The mutation is genuinely false: with K_{6,8} read from
  this seat's fresh author-checker JSON (571 bits), exact integer comparison
  gives 4·K_{6,8}·2^468 > |D_8| = 3^665 − 2^1054, E_63 = 100 via
  2^101 < 3^64 < 2^102, and the minimal admissible m_2 is exactly 100 — the
  threshold is one-bit sharp exactly where the theorem puts it. (2) The
  frozen `horizon_frame_rule.md` line 187 headers read `log2|D_j|` and
  `log2 K_{8,j}`; the frozen `horizon_rule_prove.py` computes
  `bit_length() - 1` at lines 275/503/510-511/538; this seat's exact check:
  |D_10| = 3^31867 − 2^50508 is odd, not a power of two, floor log2 = 50490 =
  the table entry — false as labeled.
- **The intake-attribution finding verified.** The commissioned `797/797` and
  `120/120` counts live in `selector_certify.py` (docstring line 14, count
  assignment line 826, summary lines 868–869); `rule_certify_j8.py` prints no
  797-count (the grep hit is a digit run inside a large integer) and
  `horizon_rule_prove.py` no 120/120. The target pages' own counts
  (599/27,342/84,588/291 endpoint rows, LCG 600/600, structured 4,449/4,449;
  horizon 154/146/155/157 with boxes 678/679/679/683 and shared triple
  (683, 8132, 15581)) all match this seat's fresh reruns of both checkers
  (exit 0 each, transcripts `tmp/audit/author_j8.txt`,
  `tmp/audit/author_horizon.txt`, JSON `tmp/audit/j8_out.json`).
- **Load-bearing evidence re-run fresh** (`tmp/audit/rerun_lot3.txt`, printed
  output read this pass): `tmp/venv/bin/python harness/lot3/run_all.py
  --frozen-root tmp/frozen` ended `LOT3 HARNESS PASSED: 4/4 clean/finding
  legs passed and 7/7 planted controls/repairs flipped to nonzero`, 11/11
  runner verdicts PASS, exit 0.
- **No decorative leg.** The four frame_exact controls are parameter
  perturbations through the real computation path (`j8_A = 63`,
  `shared_A = 682`, slope `p + q`, cap `p8` — read at source, not
  short-circuits); `dossier_mutation.py` invokes the frozen checker
  behaviorally with the genuinely gated census phrase as its flipping
  control; the table-label repair inserts floors through the real detection
  path; `checker_attribution.py` fails iff the counts sit other than where
  claimed. Each leg has a nameable failing input. No floats in verifier legs
  (grep clean).
- **Fences held.** `git status` lists only node-local files; no tracked
  corpus file touched; no merge; inbox `0 unread (0 total)`; subscriptions
  header-only. RECORD.md is current, names lot 4 next, and its lot-3 summary
  matches the verified witnesses. The report's independence section carries
  the 55.3 isolation re-checks.

No tracked-text correction needed: no overstated label found — the report,
RECORD.md, and the execute record state exactly what the reruns support.
Quality observation (not a defect requiring correction): the same frozen
"exact finite data" table prints two-decimal ratios (975.05 / 196.74 /
138.06 / 1.443) in its `|D_j|/(4M)` column — the same imprecision class as
the flagged floor-label columns, unflagged by the report; the page is
already refuted-as-stated on that very table, so the verdict is unaffected,
but the commissioner may want the observation at grading.

**Fingerprint** (command run verbatim as recorded below; the whole product
lives under the node tree, so the token certifies the corpus surface alone):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash again —
the claim-bearing corpus surface is untouched; the entire lot-3 product lives
under the excluded node tree, whose post-audit integrity is the
commissioner's to grade).
