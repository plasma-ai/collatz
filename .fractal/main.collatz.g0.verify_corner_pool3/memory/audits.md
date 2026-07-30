---
name: audits
desc: Attached-audit verdict ledger for the verifier's report and harness.
tags: []
sources: []
created: 2026-07-30T06:50:24Z
updated: 2026-07-30T07:44:45Z
---

# audits

- **EXECUTE candidate presented for attached AUDIT — L575:**
  `refuted-as-stated`. The canonical mathematical fence survived, but the
  pinned `evidence/util/gap_bound.py:24` necessity sentence says \(s_2\ge150\);
  exact certified-bracket arithmetic gives the attained \(J=2\) G2 threshold
  \(s_2=139\). Central rerun:
  `python3 harness/L575/statement_strength_attack.py --controls --repo-root .`.
  This is the product under audit, not the attached AUDIT verdict.

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T06:58:19Z.
  Label `40.1`. Central product: `report/report.md` (header + independence +
  L575 parts (a)–(e), pre-adjudication verdict `refuted-as-stated`) with
  `harness/L575/`. Verdict: **SURVIVED** — not refuted by this pass, never
  "verified". Reasons, each from output produced fresh in this seat:
  (1) contract clause-by-clause: header block, four independence facts as
  command output, all 16 checklist modes filed item-by-item, three weakest
  steps re-derived (the (c)1 fence trichotomy, (c)2 run/carry/element laws,
  and (c)3 integer floors re-checked by hand in this audit), strongest attack
  exhibited with exact witnesses, (e) read from the live parent bytes;
  verdict words spelled in full everywhere. (2) Fresh reruns in
  `tmp/audit/`: `python3 harness/L575/main.py --repo-root .` exits 0 with all
  five legs PASS and figures matching the report (491,520 triples =
  442,380 + 49,140; caps 114@26/190@74/49/138@114; tail false@144 true@145;
  27 author PASS rows = 15 + 12); `--controls` prints exactly five
  `CONTROL FLIPPED` lines with the report's witnesses plus the explicit
  `CONTROL REJECTED AS DECORATIVE` for the plan's nonflipping `X*+1`
  mutation; both statement-attack runs reproduce the ±margins
  digit-for-digit and the 150→139 correction control flips. No leg passes
  regardless — each control names the input that makes it fail. (3) Byte
  confirmation from the pin, not the harness: `gap_bound.py:24` says
  "Theorem G needs s_2 >= 150" while lines 163–175 of the same frozen file
  compute the exact threshold 139 ("not a necessity"); `independent_caps.py:167`
  fires only at `>= 3^s(n+2^m) + 2^(s+m)`, one denominator lenient, as
  reported; parent ledger at `60088d04…`, SHA `54497dcb…`, zero
  `standing: stale` occurrences; extraction digests 5011c8c0/b4dc318c/3d3bb92b
  match. (4) The classification EXECUTE asked this seat to attack — filing
  the ROW as `refuted-as-stated` on a false pinned-artifact necessity
  sentence while the canonical proposition survived — is canon-consistent:
  the mission's row-1 brief places every "requires Y" sentence in audit
  scope, the verify checklist makes reproducibility notes claim surfaces
  with demotion on sight wherever found, and the report states the exact
  scope of what fell in its opening paragraph with no tier motion. Adjudication
  of repair-versus-demotion is the commissioner's, as the report itself says.
  No tracked-file label correction was needed (verdict not REFUTED; the only
  tracked surfaces are untouched corpus files).

- **Fingerprint for the 40.1 entry (audited-state token), recorded after
  all its writes:** `041d23e8310863fac747291ca3cb367b9050f7b4`, produced
  by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — empty — plus the
  untracked `harness/` and `report/` files, memory and the node tree
  excluded).

- **EXECUTE candidate presented for attached AUDIT — L573:**
  `refuted-as-stated`. The repaired fixed-cell nonintegrality theorem, the
  exceptional-only interval scope, the exact threshold 145, and the
  candidate-relevance arithmetic all survived; the row fell on the frozen
  `_proof.md` §3 reproducibility sentence ("the evidence certifies
  primitivity by the exhaustive log table") which is false against the
  committed `evidence/main.py` (prime-cofactor exponent tests + per-target
  BSGS, no exhaustive orbit). Separately, part (e) fails under both the
  current-ledger and strict batch readings (L575 tier 0 live;
  batch-internal L575 filed refuted-as-stated in row 1). Central rerun:
  `python3 harness/L573/statement_surface_attack.py --repo-root .`. This
  is the product under audit, not the attached AUDIT verdict.

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T07:44:45Z.
  Label `40.2`. Central product: the L573 section of `report/report.md`
  (opening verdict paragraph + parts (a)–(e), pre-adjudication verdict
  `refuted-as-stated`) with `harness/L573/` and the report header's L573
  path/isolation extensions. Verdict: **SURVIVED** — not refuted by this
  pass, never "verified". Reasons, each from output produced fresh in this
  seat under `tmp/audit/`:
  (1) Contract clause-by-clause: header block extended with the nine L573
  frozen paths and preserved code; the independence section carries the
  40.2 continuation facts (clean/no-merge at `1171b539`, invariant
  merge-base `cc80536b…`, resolving pin, per-file extraction digests
  including the known-stale `dce08c37…` blob, subs `[]`, inbox 0);
  L573 (a)–(e) all present; exactly 16 checklist bullets (counted 16 by
  grep over lines 381–454) plus the two pointed-elsewhere disciplines
  filed where they bite; three weakest steps re-derived — (c)1's 478 and
  91,226,277 partial sums re-checked by hand in this seat, (c)3's 2/3
  ratio-persistence argument read and accepted; verdict words spelled in
  full everywhere (no spaced variants anywhere in the report); no
  machine-local paths in report or harness; no tier motion (disclaimed in
  both opening paragraphs).
  (2) Fresh reruns: `python3 harness/L573/main.py --repo-root . --out-dir
  <audit scratch>` exits 0 in 3.9 s with ALL INDEPENDENT L573 LEGS PASS —
  the forward-log leg is a real exhaustive `range(ORDER)` sweep into a
  17.2M-slot array (read in source), all 337,650 substitutions pass, the
  OWN-route class table hashes to the pinned
  `ef716079…3cef`/337651 rows (two-route byte agreement), minimum first
  admissible exception (154, 5846, 11) with the eight smallest all >= 154,
  floor(T) and all 25 base floors with minimum cent-edge margin ~0.0195,
  tail threshold false@144/true@145, witness (2,2,16) class 13018640 /
  residue 6995964 / tail > 1472594141654944482236956672/43046721, docket
  reconciliation 2999134612042387894158. `--controls` prints 11 CONTROL
  FLIPPED lines spanning legs A–F (including the (5846,11,154) cap
  witness, the integral (2,2) failing-side word, and the invalid-digest
  rejection) and ends ALL PLANTED CONTROLS FLIPPED — no decorative leg.
  `--author-evidence` reruns the frozen author program: exit 0, ALL
  CHECKS PASS, regenerated table digest/rows/header match the pin.
  (3) The verdict-bearing attack re-ran fresh: REFUTATION EXHIBITED with
  the exact byte facts; the accurate-sentence control prints CONTROL
  FLIPPED. Confirmed from this seat's own PLAN-time extraction of the
  frozen bytes, independent of the harness: `_proof.md` §3 carries the
  exhaustive-log-table parenthetical verbatim, and `evidence/main.py`
  certifies primitivity via `pow(z, ORDER//q, p) != 1` checks and solves
  every target with `bsgs_solve` — the described route does not exist in
  the committed program.
  (4) Classification is canon-consistent: the checklist's
  "reproducibility notes are claims" rule makes harness-coverage
  statements refutable exactly like mathematical statements, matching row
  1's precedent (filed refuted-as-stated on a false artifact sentence,
  audit SURVIVED); the report states the exact scope (method description
  only; the mathematics survived) in its opening paragraph. The strict
  (e) dual reading is contract-faithful: this seat re-ran
  `git show main.collatz.g0:math/lemmas.md` (commit `60088d04…`, SHA
  `54497dcb…`) and confirmed L2 tier 2, L119/L183/L229/L370 tier 1, L575
  tier 0, zero `standing: stale` — both (e) readings fail as the report
  says, with adjudication left to the commissioner. No tracked-file label
  correction was needed (verdict not REFUTED; the only tracked change is
  the report itself plus node memory).

- **Fingerprint for the 40.2 entry (audited-state token), recorded after
  all its writes:** `f0338be2aa2012600c969b23324cb4fe13ca1a93`, produced
  by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — the report's L573
  extension — plus the untracked `harness/` files, memory and the node
  tree, including the gitignored `harness/L573/__pycache__/`, excluded).
