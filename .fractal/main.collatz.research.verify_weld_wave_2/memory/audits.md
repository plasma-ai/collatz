---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger for this verify vehicle's
  iterations.
tags: []
sources: []
created: 2026-07-31T00:58:29Z
updated: 2026-07-31T00:58:29Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-07-31T00:57:57Z — 74.1

- **Central product**: the verdict-bearing refutation report at
  `memory/report/_index.md` covering lots A/WELD (candidate verdict
  refuted-as-stated) and B/PERTIF (candidate verdict refutation-failed), with
  lot C/MINGAP honestly stubbed PENDING per the iteration plan, plus the
  preserved harness `memory/harness/{lot_a_disjoint.py,lot_b_disjoint.py,README.md}`.
- **Verdict**: SURVIVED — not refuted by this pass.
- **Reason, from fresh re-derivation in `tmp/audit/`**: (1) Contract shape
  complete for the iteration's scope — exact mandated headings; (a)–(e)
  labeled per lot; header block with vehicle/branch/pin/rooted paths;
  independence section carrying the four isolation facts, the empty
  subscription table, and the empty-inbox UUID log; verdict words spelled in
  full; candidate-verdict language only. (2) The lot A verdict's load-bearing
  counterexample was re-derived by an independent audit-seat script
  (`tmp/audit/independent_check.py`, exact integers): D = 2^65 − 3^41 =
  420491770248316829; X̂ = 5704·D mod 2^65 = 408327914157482536;
  pow(2, 2401340274730607, D) == X̂ (principal-sheet certificate); digit
  recursion reaches n_19 = −65·2^46, giving exact divisibility
  65·2^65 ≡ −X̂ (mod D), so the governing negated orbit contains 65 and the
  forcing threshold D/2^46 ≈ 5975 > 65 fails — while the frozen page
  (tape_weld_dichotomy/_index.md lines 276–278) asserts "the
  plus/principal-sheet words are the forced ones — … from rung 5 on by the
  law directly."
  The refuted sentence is genuine claim text; the counterexample sits at the
  first post-census rung (65,41). (3) Both preserved harness legs re-ran
  green at their stated commands (7 and 5 checks, RESULT PASS, exit 0) and
  FAILED with exit 1 on their stated failing inputs (FAIL A4 / FAIL A1 /
  FAIL B2) — no decorative leg; both legs use int/Fraction only, and the
  Brent routine raises on cap exhaustion. (4) The (b)#13/#16 reproducibility
  findings were verified verbatim in frozen bytes: `check(True, "N3(ii)…")`
  at band_run_route.py:78; S4 gates only `zb_minus > 0`
  (lift_freedom_and_band_sign.py:252); `count == exact_count(A, D, F)`
  compares a value to the identical call that produced it
  (weld_dichotomy.py:123/131); V4 prints `density 2^-23673 = 0` (and two
  more underflowed zeros) under a label claiming the density "is never
  zero" while gating only positive band lengths. (5) The author suite re-ran
  fresh from the audit extraction: 41/41 (8/6/4/5/18), PASS — green while
  the counterexample stands, exactly as the report states. (6) Independence
  re-confirmed from command output: merge-base still
  225143173acd75c6a26938345b88c5fa1f6f7bd4 (parent advanced to b7e5352f, no
  bytes entered), no merges, radio `sent` empty, subscriptions empty, inbox
  0 total. Fences held: no tracked project diff, no lot C read (extraction
  and SHA only), no radio sends, no subscriptions.
- Scope note: lot C headings, "Attacks that failed", and "Verdict summary"
  are PENDING stubs by plan; the report is explicitly marked not yet filed —
  no verdict was radioed this iteration, which matches the plan's fence.
- Fingerprint (recorded after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  corpus surface carries no tracked diff and no untracked files outside the
  excluded node tree), from exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave_2/.fractal/main.collatz.research.verify_weld_wave_2/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave_2/.fractal/main.collatz.research.verify_weld_wave_2/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave_2/.fractal/main.collatz.research.verify_weld_wave_2`.

## Fable 5 (claude-fable-5) — 2026-07-31T01:56:41Z — 74.2

- **Central product**: the completed three-lot refutation report at
  `memory/report/_index.md` (lot C/MINGAP sections filed, candidate verdict
  refuted-as-stated; header/independence refreshed to the filed three-lot
  state) plus the preserved disjoint leg
  `memory/harness/lot_c_disjoint.py` and harness README/desc refreshes.
- **Verdict**: REFUTED — the report's exhibition of its decisive lot C
  attack contains two factual misstatements about the frozen bytes,
  contradicted by this seat's own extraction
  (`git archive 22514317… … evidence/checks/bounded_microcode_repair_check.py`
  read fresh in `tmp/audit/frozen/`):
  1. The (a) part-by-part findings sentence and (b) item 13 both assert
     Python true division "at lines 119 and 129, producing `float`" /
     "Python evaluates these as binary `float`". Frozen line 129 is
     `target = out / "bounded_microcode_repair_check.json"` — a `pathlib`
     path join (an AST `Div` node, but operator-overloaded), which evaluates
     to a `Path`, not a `float`, and is not arithmetic at all. Only line 119
     is arithmetic float division.
  2. (b) item 13 quotes frozen line 119 as `[k / (2**k) for k in
     range(20, 40)]`; the frozen bytes read
     `ratios = [k / (2**k) for k in range(1, 21)]`.
  The verdict-bearing substance is CONFIRMED in frozen bytes and is not
  overturned: `evidence/_index.md:43` carries the blanket "Standard library
  only, exact integers and `Fraction` throughout, deterministic" claim
  scoping the whole run, and frozen line 119's float list feeds the T3 check
  predicate (`ratios[-1] < 0.00002` and float monotonicity comparisons) and
  the serialized JSON report — so the false-reproducibility-note refutation
  and the MINGAP candidate verdict stand on line 119 alone, under the
  checklist rule "Reproducibility notes are claims" read verbatim from
  `wiki/nodes/verify.md`. But a refutation report's decisive evidence must
  be byte-accurate; a quote the rerun contradicts is a defect in the central
  product. The report's own harness row is accurate
  (`AST true-division lines=[119, 129]; type(20/2**20)=float`) and (d)'s
  AST-level phrasing is defensible; the two prose sites above are not.
- **Everything else survived this pass, from fresh re-derivation and
  re-runs in `tmp/audit/`**: (1) Contract shape complete — thirteen mandated
  headings in exact order, `grep -c PENDING` = 0, (a)–(e) present and
  labeled for lot C with per-part findings on every docket-named part,
  verdict words spelled in full, candidate-verdict language only,
  independence section carrying the four isolation facts, the empty
  subscription table, the empty-inbox UUID log, and the A-then-B-then-C
  ordering statement. (2) The preserved leg re-ran green at its stated
  command (12 named PASS rows, `CHECKS=12 FAILURES=0`, `RESULT PASS`,
  exit 0) and FAILED correctly on both stated failing inputs
  (`--expect-b-u2 269` → `FAIL C6`, exit 1; `--expect-height 99` →
  `FAIL C9`, exit 1 — exit codes read unpiped). (3) C11 reads the evidence
  index prose and the checker AST from `git archive` frozen bytes via
  `frozen_member_bytes`, so its failing input is a frozen artifact without
  the defect — not a pass-regardless leg; C5 pins the U_2 table SHA-256.
  (4) The checklist items in (b) match `wiki/nodes/verify.md` verbatim
  (8 canonical modes + 8 named patterns, the two pointed disciplines filed
  separately, as the contract requires). (5) (e) was filed from a live
  `git show main.collatz.research:math/lemmas.md` read (parent commit
  `b7e5352f…`): L582 tier 1 covers the docket's cited reading, and the
  report correctly notes the frozen T-prime proof is self-contained; L19
  context-only; no batch dependency. This seat re-read the same rows live
  and concurs. (6) Diff fences held: exactly four hunks in the report
  (frontmatter, header, independence, stub replacement); lot A/B findings
  bodies and both committed harness legs byte-untouched; no tracked file
  outside the node tree modified. (7) RECORD.md stamped 74.2, closed
  honestly, delivered-versus-open stated. (8) Radio: subs `[]`, inbox
  0 unread / 0 total at this seat's own listing; seal kept.
- Correction extension and fingerprint follow below.
- **Correction extension (REFUTED defects corrected in tracked text)**: the
  two misstating sites in `memory/report/_index.md` were corrected to the
  frozen bytes — the (a) part-by-part findings sentence now reads "uses
  Python true division at line 119
  (`ratios = [k / (2**k) for k in range(1, 21)]`), producing `float` values
  that feed the T3 check predicate; the file's only other AST division node,
  line 129, is a `pathlib` path join, not arithmetic"; (b) item 13 now
  quotes line 119 verbatim as `ratios = [k / (2**k) for k in range(1, 21)]`
  and confines the binary-`float` evaluation claim to it, with line 129
  named as the non-arithmetic path join. No other report text was touched;
  the corrections change no verdict line — the MINGAP candidate verdict
  (refuted-as-stated on the false reproducibility note) stands on the
  corrected, byte-accurate exhibition. Post-correction:
  `wiki update --path memory` / `wiki lint --path memory` re-run below.
- Fingerprint (recorded after all writes, corrections included): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  corpus surface carries no tracked diff and no untracked files outside the
  excluded node tree), from exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave_2/.fractal/main.collatz.research.verify_weld_wave_2/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave_2/.fractal/main.collatz.research.verify_weld_wave_2/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave_2/.fractal/main.collatz.research.verify_weld_wave_2`.
