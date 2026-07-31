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

## 55.4

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-30T22:16:48Z
**Central product:** the lot-4 (DE dossier) verdict section of
`report/report.md` — per-page verdicts `refutation-failed` on
`delta_adjacent_window.md` and `fixed_horizon_selector.md` (explicitly
conditional theorems), `refuted-as-stated` on `h4_level_free.md`
(checker-description witness), `selector_l328_obstruction.md` (unqualified
finite-prefix quantifier + certified-cap witnesses), and `renewal_reach.md`
(certified-cap witness), with the shared `de_b_certificate.py` carrier
`refuted-as-stated` (central-result and certified-length gates) — plus the
`harness/lot4/` exhibit and the RECORD.md/independence-section updates.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Parts (a)–(e) all
  substantive per page: (a) restates each page with its conditionality and
  scope fences; (b) covers every canonical mode and named pattern
  item-by-item with not-applicable filed as verdicts, plus the
  evidence-tests-its-own-clauses discipline checked at its homes; (c)
  re-derives three weakest steps per page — this seat re-checked the
  arithmetic itself: γ(1+γ)−1 = 18919/100, C_2 = 120449/50, the C5 endpoint
  F_27−21−4C_2−72·B_2 = 699092/125, the renewal absorbed constant
  10+4(m−2) = 4m+2 with coefficient (8/5)(1+γ)+4 = 672/25, the low-run
  q_i <= 3q_{i−1} chain via 3^5 < 2^8, the obstruction domination
  1/((A+2)q²) >= 1/(360q^{143/10}) at A+2 <= 360, and the residue
  countermodel's λ < 2^7 from 128²−127·128−1 = 127 > 0 — each sound; (d)
  exhibits every attack with stated rerun commands; (e) is filed
  dual-reading from the sanctioned `git show main.collatz.g0:math/lemmas.md`,
  re-read this pass: L328|1, L372|1, L375|2, L337|0, L618|0 — identical to
  the report's claims. Verdict words spelled in full throughout.
- **Extraction integrity.** All five frozen pages plus `de_b_certificate.py`
  in `tmp/frozen` byte-match the pin (`diff` against
  `git show 89b835b8…:<path>`: BYTES_MATCH ×6).
- **Refutation witnesses verified at source with this seat's own reads.**
  (1) H4: frozen `h4_level_free.md:83-91` attributes six valuation pairs
  (6,8),(6,9),(8,10),(8,11),(8,12),(8,13) and a 498-tie/1200-seam census to
  the sole cited checker; the frozen `h4_level_free_check.py:407` defines
  `pairs = [(6, 8), (8, 11), (8, 12), (13, 16)]` and a grep finds no `498`
  or `1200` anywhere in it (absence masks nothing: the finding requires
  absence, so a digit-run false positive could only hide, not fabricate).
  (2) Obstruction: the frozen page's bold Statement (lines 32–35) quantifies
  over "a finite prefix" unqualified; the "Precisely" clause (line 37 on)
  carries the `digits at most 358` restriction, and the domination step's
  failure outside it is exact (at A = 359, q = 1: 1/361 < 1/360).
  (3) de_b carrier: the frozen `de_b_certificate.py` appends to `failures`
  only obstruction-side items (lines 228/230); the central certificate
  result (`cert`, lines 126–127) never reaches `failures`, and
  `JMAX = len(cf) − 2` shrinks silently with no length gate — both
  structural reads match the behavioral findings. (4) Door map:
  frozen `_index.md:257-259` says "the enemy is exactly the 1-heavy runs";
  the period (1,2,1,2,1,2,2) has average 11/7 > 3/2 with transfer-matrix
  trace 127, det −1, hence Perron root < 2^7 — the "exactly"
  characterization is false as this seat's own arithmetic confirms.
  (5) `residue_shape.py` carries zero gate tokens (no failures/assert/exit).
- **Load-bearing evidence re-run fresh** (`tmp/audit/rerun_lot4.txt`,
  printed output read this pass):
  `tmp/venv/bin/python harness/lot4/run_all.py --frozen-root tmp/frozen`
  ended `LOT4 HARNESS PASSED: 9/9 independent/finding legs passed and 16/16
  planted controls/repairs flipped to nonzero`, all 25 RUNNER VERDICT rows
  PASS, exit 0. The two carrier attacks reproduced live in this rerun:
  all-certificates-erased mutant returned 0 with `status=pass, failures=[]`;
  cap-truncated mutant certified 12/120 digits, tested only j = 8..9, and
  returned 0; both planted repairs flipped to 1 with named witnesses.
- **No decorative leg.** Controls perturb real computation/detection paths:
  the H4 attribution repair rewrites the page text to the checker's actual
  four-pair/40-of-51 scope and re-detects through the same comparison path;
  the DE(b) gate repair adds the missing central `failures` entry; constant
  perturbations (j* = 949, strengthened 21000 target, obsolete +2,
  undercut k_3, all-tails-coprime, wrong sign, false uniformity,
  invalid ties) flip through the legs' own exact arithmetic. No floats in
  any verifier leg (`import math` appears once, `math.gcd` only).
- **Fences held.** `git status` lists only node-local paths (RECORD.md,
  memory, report.md modified; harness/lot4 and the 55.4 plan untracked); no
  tracked corpus file touched; no merge; inbox `0 unread (0 total)`;
  subscriptions header-only. RECORD.md is current, carries the five
  sub-verdicts plus the carrier verdict matching the report, and names
  lot 5 as the next binding lot.

No tracked-text correction needed: no overstated label found — the report,
RECORD.md, and the execute record state exactly what the reruns support.
Quality observations (not defects requiring correction): (1) the frozen
`renewal_reach.py` does carry a coarse `len(cf) < 60` gate (lines 187–188),
which the report's renewal (b) row does not mention; the refutation stands
regardless — the driver requests 120 digits, accepts 74, and silently
shrinks its sweep from 110 to 64 levels — but the commissioner should grade
the violation as requested-length fail-loud, not total gate absence (the
report's de_b "no length gate" sentence is about de_b_certificate.py, where
it is true). (2) The obstruction page's bold Statement could charitably be
read as prose summarized by its "Precisely" clause; the report already
scopes this honestly ("may be true by a different model construction, an
unresolved proof obligation"), so the refuted-as-stated classification is
the checklist's correct outcome either way.

**Fingerprint** (command run verbatim as recorded below; the whole product
lives under the node tree, so the token certifies the corpus surface alone):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash again —
the claim-bearing corpus surface is untouched; the entire lot-4 product lives
under the excluded node tree, whose post-audit integrity is the
commissioner's to grade).

## 55.5

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-30T23:01:56Z
**Central product:** the lot-5 (`adjacent_cluster_transport`) verdict section
of `report/report.md` — verdict `refuted-as-stated` on the arbitrary-width
candidate proof (the `delta <= 3` step and the width-independent H envelope)
and on two evidence surfaces (missing exit gate; docstring/loop scope), with
the exact three-move instantiation surviving disjoint reproduction — plus the
`harness/lot5/` exhibit and the updated durable `RECORD.md`.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Lot-5 section carries
  parts (a)–(e): the restatement matches the frozen page's Statement and
  instantiation bullets; part (b) carries all 16 canonical checklist rows
  with per-row verdicts; part (c) re-derives the coalescence identity, the
  budget step, and the three-move-only H constants; part (d) exhibits the
  attack rather than asserting it; part (e) reads the parent branch's
  committed `math/lemmas.md` via `git show` (I re-ran it: L328 tier 1,
  L372 tier 1, L375 tier 2, L337/L618 tier 0 — matches the report). Verdict
  words spelled in full. No lot-6 content touched (its section still reads
  `NOT YET AUDITED`).
- **Frozen-surface fidelity.** I re-read the pinned page and both evidence
  sources at `89b835b8…`: the Statement quantifies over seams `r..r+k` with
  no bound on `k` while the proof paragraph asserts `q - B = r + delta with
  delta <= 3` (with `B = q_j - r - k - 1`, `delta = k + 1`, a width-3 fact);
  the certificate bullet says "closes **every** site at j = 7 (558 sites)";
  `new_cluster_envelope.py` accumulates `allok`, prints `FAILURE` on failure,
  and has no exit gate (always returns 0); `new_adjacent_cluster.py`'s
  docstring claims the coalesced route at every level 3..13 while its loop
  breaks at `j >= 9`; `mixed_rung.md` self-identifies as author-recorded
  tier 0. Every quoted refutation surface is really in the frozen bytes.
- **Load-bearing evidence re-run fresh.** The preserved harness at its stated
  command (`run_all.py --frozen-root tmp/frozen/lot5`) re-ran clean in my own
  scratch: twelve `RUNNER VERDICT: PASS` rows, `5/5` independent/finding legs,
  `7/7` planted controls flipped to nonzero, exit 0 (transcript:
  `tmp/audit/55_5/harness_rerun.txt`). Both wider-cluster witnesses are
  exhibited in the output with full exact data, and the planted three-move
  scope repair makes the finding leg return nonzero — the finding legs are
  not decorative; each leg's flipping input is demonstrated.
- **Independent recomputation of the verdict's core.** My own
  definition-level script (`tmp/audit/55_5/audit_witness_check.py`, no
  harness or author code) reproduced both witnesses exactly: (j=7, r=52,
  four +1 seams) is letter-valid with c'=85, V=83, B=250, q-B=56=r+4,
  budget and (5/4)q_j satisfied, non-hit — delta=4 violates the page's
  `delta <= 3`; (j=8, r=317, nine seams) is letter-valid with c'=401,
  V=502, B=339, q-B=326, all stated hypotheses satisfied, non-hit, and
  3^326 > 2·3^316·15601 — the first H term exceeds the widened H envelope.
  The report's arithmetic is confirmed digit-for-digit.
- **Report-killer hunt.** No claimed-but-unexhibited attack: the two
  witnesses, the cyclic counts (566/1,230 vs 558/1,224 with the first
  omitted row named), the CMAX mutation, and the docstring/loop finding are
  all present in the harness output or the frozen sources. No decorative
  leg: 7/7 controls flip. The reproduction route imports no author code
  (only the harness's own `cluster_exact`); the evidence-gate leg touches
  the author sources only to mutate/attack them, which is its purpose.
- **Durable record.** `RECORD.md` now lists lot 5 filed with a faithful
  summary (survival of the three-move package separated from the refuted
  general proof and evidence surfaces) and Open pointing at lot 6 alone.
  The execute record `tmp/execute/RECORD.md` is stamped `55.5`.

No label correction needed: the tracked text claims exactly what the
evidence supports (refutation of the pinned candidate proof and
reproducibility surfaces, explicitly not of the unproved conclusion), and
no tier or door-bar motion was made anywhere.

**Audited-state fingerprint (recorded last, after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, as
expected: every 55.5 change lives under the node's own tree, which the token
excludes; the corpus surface is untouched. Exact command run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 55.6

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-31T00:20:07Z
**Central product:** the lot-6 (L618 size-law addendum) verdict section of
`report/report.md` — verdict `refuted-as-stated` (false base-window
consequence, false perfect-matching/odd-term sentence, 75-of-135 sandwich
coverage against an all-135 claim, ungated exception lists, a checksum
manifest naming three absent files, the undefined F-cap inventory, and a
strict part (e) failure on the declared tier-0 L618(ii) premise; the central
Dirichlet-only two-sided law, rescaled dual, valuation law, 135-pair finite
arithmetic, and both fixtures surviving the independent exact route) — plus
the `harness/lot6/` exhibit and the RECORD.md/independence-section updates
closing the six-lot docket.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Parts (a)–(e) all
  substantive: (a) restates the T-form law, valuation law, conductor
  estimate, rescaled dual, F-cap, M-formula, and fixtures — each display
  verified against the frozen page this pass; (b) carries all sixteen
  canonical checklist rows with per-row verdicts, not-applicable filed as
  verdicts, and the evidence-tests-its-own-clauses discipline checked at its
  home; (c) re-derives the three weakest steps in the verifier's own words —
  this seat re-checked each: the telescoping 3-exponent/2-slip matching
  argument with the stronger `c_{r,j} < 3` tail (two parity tails of
  `1/q_k` under `q_{k+2} >= 2q_k`), the rescaled-digit perturbation bound
  `|log2(a*_n/a_n)| <= |delta_n| + a_n|delta_{n-1}|` summing under
  `7/q_{r+1}`, and the two-base valuation induction with strict ultrametric
  minima — each sound; (d) exhibits every attack with stated rerun commands;
  (e) is filed dual-reading — strict FAIL on the page's express derivation of
  its law from tier-0 L618(ii) (honestly labeled, no silent promotion),
  pending same-filing reading recorded for the commissioner's ordering.
  Verdict words spelled in full throughout. No `NOT YET AUDITED` text
  remains anywhere in the report (grep count 0).
- **Refutation witnesses verified at source with this seat's own third
  route** (`tmp/audit/55_6/audit_witness_check.py` — CF digits extracted by
  exact Moebius power comparisons, disjoint from the author's hard-coded
  list and the harness's atanh intervals; transcript
  `tmp/audit/55_6/audit_witness_check.out`, ends `ALL AUDIT WITNESSES
  VERIFIED`):
  (1) the frozen page's "Base honesty" bullet asserts the `j = 4, 5` windows
  are "EMPTY by the law", derived from failure of the sufficient pass
  condition — an invalid converse whose conclusion is exactly false: this
  seat's own enumeration gives the depth->=2 windows `j=5: {3}` raw
  (`4·K_{3,5} = 812529386124876 < |D_5| = 420491770248316829`) and
  `j=4: {2}` stripped (`4·T_{2,4} = 1996 < 7153`), matching the report's
  table digit-for-digit (a first enumeration by this seat that naively
  included the vacuous depth-1 pairs also breaks the EMPTY sentence — the
  refutation is convention-robust);
  (2) the frozen derivation-of-(2) paragraph calls the unique perfect
  matching at odd m "the unique odd term" — false: at `(0,3)`,
  `B_3 = 64` is even, the unique odd term is the all-unmatched
  `A_3·A_2 = 153`, `K_{0,3} = 217` (own arithmetic);
  (3) the O(3) hard reading of the M-formula is false at `(11,13)`:
  `b_11 = 301992`, `M = 125764`, `p_11 − M = −21`, and
  `2^24·q_12 < q_13·q_14 < 2^25·q_12` puts the main-term excess strictly in
  (3,4) bits (own arithmetic);
  (4) evidence at source: frozen `probe.py:14` defines
  `TARGET_JS = {6,8,10,11,12,13,15}` gating the sandwich (75 = 6+8+10+11+12
  +13+15); the frozen `pairs.tsv` counts 135 rows with exactly 75 nonblank
  `sandwich_checked` (this seat's own awk count) against the page's "all
  135 rows" sentence; the three exception lists are serialized but never
  exit-determining (sole hard gate: the factor-two `AssertionError`);
  `SHA256SUMS.txt` names `SUMMARY.md`, `run.stdout`, `run.stderr`, all
  absent from the frozen archive;
  (5) "configuration"/`m2`/`m3` have no definition anywhere in the frozen
  L618 subtree (grep of `_index.md`/`_proof.md`).
- **Load-bearing evidence re-run fresh**
  (`tmp/audit/55_6/harness_rerun.txt`, printed output read this pass):
  `tmp/venv/bin/python harness/lot6/run_all.py --frozen-root
  tmp/frozen/lot6` ended `LOT6 HARNESS PASSED: 5/5 independent/finding legs
  passed and 5/5 planted controls/repairs flipped to nonzero`, 10/10 RUNNER
  VERDICT rows PASS, exit 0. The (14,11) wall fixture reproduces exactly in
  the rerun output (bits 16,609,676 / 16,911,668 / 16,785,897, excess
  125,771, unit-depth excess 46, gcd 1), as do the j=11 ladder
  `[24706, 1514, 459, 120, 36, -4]`, the raw-K −14 slack, and the exact
  deviation maximizer `(11,13)`.
- **No decorative leg.** The runner read at source fails any control that
  does not flip (`failures` list; the `n/n` sentence prints only on the
  all-pass path where it is true by construction). Each leg has a nameable
  failing input: the independent leg's factor-one strengthening control
  fails at the real factor-two boundary; the parity leg detects the actual
  frozen sentence and its control repairs that sentence through the same
  detection path; the coverage control widens `TARGET_JS` through the real
  probe run; the exit-gate control installs the missing gate on the real
  mutant; the manifest control rewrites the receipt to present-only files
  through the real hash-verification path. The verifier's exact legs carry
  no float calls (`log2_three_bounds` returns Fractions); the frozen-root
  bytes the harness ran against byte-match this seat's own `git archive`
  pin extraction (`diff -r`, sole extra file `lemmas.md`, itself
  pin-matching).
- **Part (e) re-read this pass** from
  `git show main.collatz.g0:math/lemmas.md`: L375 tier 2; L372, L328, L5,
  L118, L167 tier 1; L337, L618 tier 0; the only stale marks sit on
  unrelated L302/L303 — identical to the report's claims, and the frozen
  ledger agrees on every consulted row.
- **Fences held.** `git status` lists only node-local paths (RECORD.md,
  memory, report.md modified; harness/lot6 and the 55.6 plan untracked);
  no tracked corpus file touched; no merge; inbox `0 unread (0 total)`;
  subscriptions header-only. RECORD.md is current: lot 6 filed with a
  faithful summary separating the surviving mathematics from the refuted
  consequence/proof-sentence/evidence surfaces, and the Open section names
  no remaining lot — the six-lot docket is complete pending the
  COMMIT/completion tail.

No tracked-text correction needed: no overstated label found — the report,
RECORD.md, and the execute record state exactly what the reruns and this
seat's own arithmetic support, and no tier or door-bar motion was made
anywhere.

**Audited-state fingerprint (recorded last, after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, as
expected: every 55.6 change lives under the node's own tree, which the token
excludes; the corpus surface is untouched. Exact command run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
