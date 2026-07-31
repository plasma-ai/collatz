---
name: audits
desc: The attached-seat audit ledger — one verdict entry per iteration on the detached seat's central product.
tags: [audit]
sources: []
created: 2026-07-31T07:29:54Z
updated: 2026-07-31T09:01:35Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T09:01:35Z — 91.3

**Central product:** the lot-3 verdict in `report/report.md` — the L588
repaired-dossier regrade adjudicated **refuted-as-stated** (the repaired
mathematics, the four-count repair, and the license-bounded repair breadth
all survived; the residual refutation surfaces are the stale keeper README
still presenting x = 1 as a current counterexample, the pool6-licensed
current-statement leg never added, and — secondary — the unqualified
residue-necessity sentence), with the preserved harness
`harness/lot3_l588_regrade/` and six planted controls.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts re-derived and re-run fresh (auditor scratch
`tmp/audit/`, own extraction `tmp/audit/frozen_91.3/`, capture
`tmp/audit/harness_rerun_91.3.log`):

- **Contract check, clause by clause:** lot 3 (a)–(e) complete —
  restatement with verdict, four named repair shapes, and the pool6 license
  quoted at its exact lines; all 8 canonical modes + all 8 named patterns
  item-by-item with not-applicable filed as verdicts; three weakest steps
  re-derived (the auditor independently re-derived the word-descent
  threshold identity, the unimodular lattice-lemma sign argument, and the
  (123,195) carry inequality — `3^122(1+2^73) − 2^195 ≥
  11235001691093021257303(2^195 − 3^123)` and `3^123 < 2^195` both True by
  exact integer arithmetic); strongest attack exhibited with the rerun
  command; dependency check dual-read. Verdict word spelled in full. Lot-3
  PENDING stub gone; lots 4–6 PENDING intact. Nothing missing → not void.
- **All witnesses verified against frozen bytes, auditor's own
  extraction:** README `evidence/verify/README.md:26-29` ("exhibits the
  exact consequence-surface counterexample at `x = 1`") and `:62-64` ("Its
  `x = 1` witness attacks the card's consequence sentence") are present
  tense with NO historical disclaimer anywhere in the README (auditor read
  its full header), while the card `_index.md:40-48` expressly qualifies
  the consequence to x > X_w and records x = 1 as the non-removable
  boundary; `_index.md:65-73` asserts "frame deletion past 122 needs
  residue-class information" while `:248-261` proves only the caps-family
  wall and marks the general question **open**; the roadmap `:356-363`
  ends "Both surfaces repaired in place." Pool6 license lines
  (`.fractal/main.collatz.g0.verify_pool6/report.md:706-724, 745-752`)
  match the report's quotes verbatim, including the "relabel … **and add a
  current-statement leg**" repair shape.
- **Repair breadth verified from the frozen artifact's own history:**
  exactly one dossier-touching commit (`fbee6358`) in
  `f5846e4a..5204a79c`, touching exactly `_index.md` (14+/2−), keeper
  `_index.md` ("three flipping controls" → "four flipping controls"), and
  `frame_scope.py` (docstring + comment lines only — the auditor read every
  hunk; no executable line changed, no new file added). The licensed "add"
  half therefore did not land — the report's central missing-leg witness
  holds; `_proof.md` and the author engine untouched — license breadth
  holds. (An initial empty-diff scare was the auditor's own cwd error —
  pathspec resolved relative to a deep cd; re-run from the worktree root
  produced the three-file diff.)
- **Load-bearing evidence re-run fresh:** `bash
  harness/lot3_l588_regrade/run.sh` exit 0 — AUTHOR_REPRO PASS with
  summary SHA-256 `babad860…` reproduced; adopted suite four ordinary
  `VERDICT=PASS` + four controls `VERDICT=FAIL` + `SUITE=PASS`;
  `RUNNER_RUN_FAIL_ROWS=4`; all six `CONTROL_FLIP … observed`
  (count_regression, readme_page_copy_repair, current_leg_added,
  caps_narrowed, history_core_change, word_modulus) with failing outputs
  visible; disjoint word-first `WORD_ROWS=24309/24309`,
  `PREDICATE_COUNTS=ascent=953 framed=922 first_descent=609`;
  `VERDICT_SURFACE refuted-as-stated`; `LOT3_RESULT PASS`.
- **Report-killer hunt:** both residual attacks are exhibited, not
  asserted — every quoted sentence re-read at its stated frozen location
  from the auditor's own extraction. No tautological leg: each detector's
  failing input is demonstrated in the fresh run — the stale-README leg
  flips on an on-disk page-copy repair (the 91.1 page-mutation calibration
  honored literally), the missing-leg detector flips when a page-coupled
  current leg is planted, the caps detector flips when the sentence is
  narrowed, the breadth leg flips on an injected proof change, the word
  leg flips on a wrong modulus. `surface_audit.py` reads extracted page
  bytes (`read_text`), so post-repair reruns will flip.
- **Dependency dual-read re-run by the auditor:** frozen and live
  (`git show main.collatz.g0:math/lemmas.md`, parent at `cb8b2a14…`) agree
  on all seven rows — L1/L2 proved tier 2, L369–L371 proved tier 1 with
  zero stale marks, L588 open with empty tier, L619 proved tier 0 with the
  verbatim fence "L588's OPEN candidate frame — recorded on the roadmap,
  not here".
- **No tracked-text correction needed:** the corpus surface is untouched
  (`git status`: all changes under the node's own tree); the verdict
  refutes nothing that tracked files assert.

**Fingerprint (recorded after all writes):** token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash: the
claim-bearing corpus surface has no tracked diff and no untracked files
outside the excluded node tree and memory). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Claude Fable 5 (claude-fable-5) — 2026-07-31T08:12:32Z — 91.2

**Central product:** the lot-2 verdict in `report/report.md` — the L587
repaired-dossier regrade adjudicated **refuted-as-stated** (narrowly, on two
residual dossier surfaces; the central divisibility exclusion, the
output-index repair, the docstring repair, and the license-bounded repair
diff all survived), with the preserved harness `harness/lot2_l587_regrade/`
and six planted controls.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts re-derived and re-run fresh (auditor scratch
`tmp/audit/`, own extraction `tmp/audit/frozen/`, capture
`tmp/audit/harness_rerun.log`):

- **Contract check, clause by clause:** lot 2 (a)–(e) complete — restatement
  with verdict and three named repair shapes; all 8 canonical modes + all
  8 named patterns item-by-item with not-applicable filed as verdicts; three
  weakest steps re-derived (seam transport/two-monomial collapse, repaired
  odd-wrap estimate, exact magnitude inventory 466,572 = 2(41·11 + 306·185 +
  665·265) hand-checked by the auditor); strongest attack exhibited with the
  rerun command; dependency check dual-read. Verdict words spelled in full.
  Header carries the lot-2 read paths; independence section updated (both
  seed discrepancies, the plan-inventory correction, final fence facts);
  lots 3–6 PENDING stubs intact. Nothing missing → not void.
- **Both witnesses verified against frozen bytes, auditor's own
  extraction:** (1) card `_index.md` (~line 231) reads "the verifier's
  922-row exact scan is now corroboration, not the warrant" while the keeper
  index `evidence/verify/_index.md:30-31` reads "the exhaustive 922-row wrap
  scan that is the wrap seams' current warrant" — opposite present-tense
  descriptions of the same scan, against the card's own repair claim "keeper
  index brought current" (line 242); the keeper script
  `uniform_and_surface.py` contains zero `open(`/`read_text` calls
  (page-blind, as the report states). (2) card ~114–116 asserts overlap
  "verified exactly through `j = 22`" while the cover engine builds
  `cf_and_convergents(14)` (line 65), loops imports over `range(3, 11)`
  (line 209), and certificates only `LEVELS = (5, 7, 8)` (line 187); an
  auditor sweep of every dossier `.py` found no j=22 leg; the adopted
  historical (pool2-era) report records the same mismatch at its lines
  168–174.
- **Pool6 license verified from the actual frozen pool6 report**
  (`.fractal/main.collatz.g0.verify_pool6/report.md`, lines 292–303 and
  347–354, extracted by the auditor): exactly three licensed surfaces
  (open/discharged wrap status; rerun deleting the committed census index;
  "exact integer arithmetic" vs Decimal seeds) + exclusion-core survival —
  matching the report's license extraction. Pool6's pinned commit is
  `f5846e4a…` (its line 8), so `history_scope.py`'s BASE is exactly the
  adjudicated pin; the auditor's own `git log`/`git diff --stat` confirm one
  dossier-touching commit (`fbee6358`) in the range, touching exactly the
  four named files (32+/8−), never `_proof.md` or an exclusion engine.
- **Load-bearing evidence re-run fresh:** `bash
  harness/lot2_l587_regrade/run.sh` exit 0 — AUTHOR_REPRO PASS (all probes
  green, `FAILS: none`), `INDEX_PRESERVATION PASS files=14` with the exact
  committed index hash, all six `CONTROL_FLIP … observed` with the failing
  outputs visible, `PASS LICENSE_BREADTH`, `PASS
  DISJOINT_DIRECT_REPRODUCTION`, `VERDICT_SURFACE refuted-as-stated`,
  `LOT2_RESULT PASS`.
- **Report-killer hunt:** both attacks are exhibited, not asserted — the
  auditor re-read every quoted sentence at its stated frozen location. No
  tautological leg: each leg's failing input is demonstrated in the fresh
  run — the two witness legs are page-coupled and flip when the page defect
  is repaired in a mutated copy (the 91.1 calibration note landed), the two
  repair legs flip when the repair is reverted, the license leg flips on an
  injected `_proof.md` change, the census leg flips on a corrupted j=4
  modulus.
- **Dependency dual-read re-run by the auditor:** frozen and live
  (`git show main.collatz.g0:math/lemmas.md`, parent at `cb8b2a14…`)
  L328/L372 rows agree (`proved`, tier 1, blank stale fields); L587 `open`
  in both.
- **No tracked-text correction needed:** the corpus surface is untouched
  (`git status`: all changes under the node's own tree); the verdict refutes
  nothing that tracked files assert.

**Calibration note for the next PLAN (not a defect in this verdict):** the
actual pool6 report lives at `.fractal/main.collatz.g0.verify_pool6/report.md`
in the frozen commit — lot 3 (L588) is also a pool6 regrade, and any
in-dossier adopted `evidence/verify/report.md` may again be an older pool's;
name the pool6 path directly in the lot-3 plan inventory.

**Fingerprint (recorded after all writes):** token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash: the
claim-bearing corpus surface has no tracked diff and no untracked files
outside the excluded node tree and memory). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Claude Fable 5 (claude-fable-5) — 2026-07-31T07:29:54Z — 91.1

**Central product:** the lot-1 verdict in `report/report.md` — the
unconditional corner m-floor lead adjudicated **refuted-as-stated** (survivor
scope: the repaired m ≥ 92 computation and the saturation numbers), with the
preserved harness `harness/lot1_corner_m_floor/` and five planted controls.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts re-derived and re-run fresh (auditor scratch
`tmp/audit/`, capture `tmp/audit/harness_rerun.log`):

- **Contract check, clause by clause:** header block (vehicle, branch, pin,
  rooted paths) present; independence section carries the subscription check
  (zero rows), inbox arrivals (none), the four isolation facts from command
  output, and both seed discrepancies (PREPARE pin `f5846e4a` vs mission
  `5204a79c`; EXECUTE charge naming `verify_corner_pool4`); lot 1 (a)–(e)
  complete — restatement, all 8 canonical modes + all 8 named patterns
  item-by-item with not-applicable filed as verdicts, three weakest steps
  re-derived, strongest attack exhibited with exact witnesses and rerun
  command, dependency check dual-read against the live ledger; verdict words
  spelled in full; lots 2–6 PENDING stubs. Nothing missing → not void.
- **Witness verified against frozen bytes** (fresh `git archive` extraction,
  auditor's own): the false inequality `\log_2(1 + 2^{-73}) < 2^{-73}` is on
  the pinned page verbatim (lot `_index.md` line 106–107; true direction is
  `>` since ln(1+u) > u/(1+u) > u·ln 2 — re-derived by the auditor); the
  displayed climb cap `cap(w,n) = wG_n − (G_n−n)/(δ−1)` is slack-free while
  the recurrence it iterates carries `+2^{-73}` (auditor re-derived the n=2
  gap = ε exactly); the quoted "m = 91 excluded even at the bare floor" is
  verbatim at author `evidence/main.py:219`; the author engine's
  `EPS = Decimal(2)**-70` (line 41) confirms the display/execution mismatch.
- **Load-bearing evidence re-run fresh:** the preserved rerun command
  (`bash harness/lot1_corner_m_floor/run.sh`) printed AUTHOR_REPRO PASS, all
  four verifier legs PASS, all five `CONTROL_FLIP … observed` rows with the
  failing outputs visible (mutated t₀ literal, mutated floor expectation,
  reversed allocation verdict, forced slack direction, planted `XSTAR`), the
  exact block witness, `VERDICT_SURFACE refuted-as-stated`, and
  `LOT1_RESULT PASS (verdict witness reproduced: refuted-as-stated)`.
- **Report-killer hunt:** the claimed attack is exhibited, not asserted — page
  quote + exact arithmetic + in-regime block witness, all reproduced. No
  tautological leg: every leg's failing input was demonstrated in this fresh
  run. The auditor hand-checked the ν-split control count (2,898 matches the
  grid Σ 3^ν·2^{m−ν}, m ≤ 6) and the (e) reruns (L2 tier 2, L3 tier 1, no
  `standing: stale` live).
- **No tracked-text correction needed:** the corpus surface is untouched
  (`git status`: only the node's own `.fractal/` tree); the verdict refutes
  nothing that tracked files assert.

**Calibration notes for the next PLAN (not defects in this verdict):**

1. `slack_attack.py` verifies the witness's mathematics exactly but never
   reads the extracted page bytes (`--root` unused for reads) — after a page
   repair the leg would still print the refutation surface. A page-coupled
   sentence check would make post-repair reruns flip. The verdict itself is
   unaffected: the page coupling is exhibited in the report and was verified
   by the auditor from a fresh extraction.
2. The containment discrepancy (the deployed EXECUTE charge names the old
   `verify_corner_pool4` seed) is recorded in the report; COMMIT's outbox
   line should carry it to the commissioning parent alongside the lot-1
   verdict.

**Fingerprint (recorded after all writes):** token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash: the
claim-bearing corpus surface has no tracked diff and no untracked files
outside the excluded node tree and memory). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
