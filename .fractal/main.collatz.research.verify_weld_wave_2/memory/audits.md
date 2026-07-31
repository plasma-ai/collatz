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
