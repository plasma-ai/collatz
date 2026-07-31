---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration,
  model stamp, timestamp, iteration label, central product, verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP), reason, and the
  audited-state fingerprint token.
created: 2026-07-31T15:25:27Z
updated: 2026-07-31T15:25:27Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-07-31T15:26 UTC — 108.1

- **Central product:** the lot-1 verdict filing — `report/report.md`
  (header, independence, lot-1 parts (a)–(e), checklist, harness section,
  verdict **refuted-as-stated** for the degree_two_carry_forms page's
  Theorem D), root `RECORD.md`, and the preserved harness
  `harness/lot1_degree_two_carry_forms/` with `extract.sh`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** every load-bearing surface reproduced fresh in
  `tmp/audit/`. (1) The stated rerun command
  (`PYTHON=python3 bash .../rerun.sh`) exited 0 from a cold scratch:
  121/121 author checks zero-failure, three author §10 controls
  `status=control-detected`, verifier leg
  `status=refutation-witness-confirmed`, verifier `controls=3 detected=3`.
  (2) The Theorem-D witness was re-derived by my own independent
  arithmetic (not the harness): at N=175, C={5,7,10,11,14,20}, u=(9,16),
  Z={(7,7),(14,14)}, projZ={7,14}, kernel {a: 49a≡21a≡0} = 25·(Z/175),
  cardinality 7, nonfree; control input a=1 fails with residues [49,21].
  (3) Statement fidelity from frozen bytes: Theorem D carries no prime-N
  qualifier and §1's setting admits composite odd N (N=175 in-domain), so
  refuted-as-stated is the right verdict word; §1 carries the Lemma-A
  fiber warning loudly as the report asserts. (4) No circular leg:
  audit.py derives carries via the affine recurrence, disjoint from the
  author's closed-form; every leg has a named failing input, demonstrated
  fresh. (5) Author-engine claims verified: `main.py:356` skips nonprime
  N; `main.py:430` admits 80-digit Decimal (supports the (b)
  reproducibility finding). (6) (e) re-checked against the LIVE parent
  ledger (`git show main.collatz.g0:math/lemmas.md`): L2 proved, tier 2,
  kernel `Collatz.L2.claim`, zero `standing: stale` marks — agrees with
  the merge-base filing. Contract sweep: all 8 canonical modes + 8 named
  patterns verdicted, (c) three weakest steps re-derived, (d) exhibited,
  verdict words in full, lots 2–5 honest pending stubs. Cosmetic only:
  a few dropped LaTeX backslashes (`mathbb Z/175mathbb Z`) in
  report/RECORD prose — not claim-affecting.
- **Post-verdict label correction (memory only):** memory/state.md docket
  position updated from "lot 1 NOT STARTED / RECORD not yet created" to
  the filed state — a stale status label the evidence contradicted; no
  tracked corpus surface was touched.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash — the whole product lives under the node tree, which
  the token excludes by design; no corpus surface changed). Exact command
  run, with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## Fable 5 (claude-fable-5) — 2026-07-31T16:26 UTC — 108.2

- **Central product:** the lot-2 verdict filing — `report/report.md` Lot 2
  parts (a)–(e) + harness section + verdict **refutation-failed** for the
  relative_phase_wall page, whole; updated `RECORD.md`; the disjoint harness
  `harness/lot2_relative_phase_wall/` (audit.py, controls.sh, rerun.sh,
  requirements.lock); `extract.sh` extended for lot-2 inputs.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** every load-bearing surface reproduced fresh in `tmp/audit/`.
  (1) The stated rerun command
  (`PYTHON=python3 bash .../lot2_relative_phase_wall/rerun.sh`) exited 0
  from my own invocation: `author_checks=95 failures=0`,
  `author_controls=8 detected=8` (four primary rc=1: delta_sign,
  count_power, saturate_target, exemplar_count; four RESOLVE rc=1 per the
  transcript), verifier `checks=5 failures=0`, `controls=5 detected=5`,
  each control flipping EXACTLY its named leg (dual_generator_perturbed →
  dual-lattice leg; hitset_sign_reversed → hit-set leg;
  window_exponent_inflated → W6 leg; parseval_normalization_dropped →
  Theorem-6 leg; exemplar_wrong_factor → exemplar leg printing the claimed
  31,906 residues / 682 window hits), final `status=pass` with the pin
  echoed. Baseline exemplar leg printed the claimed 32,444 signed-state
  triples, 31,939 residues mod 44,835,377,399, zero in-window. (2) My own
  independent arithmetic (not the harness): 3^12>2^19, 5^16>2^37,
  35K−20A−3552 = 678740543480511498108, the W6 split
  (a1,k1) = (217279570569614645576, 137088145915599064170), 3^200<2^317 —
  all confirmed; the strengthened certificate Δ > 2^{A−74}+2^{A−100}
  cross-checked by a route disjoint from BOTH the page's atanh series and
  the verifier's log decomposition: Δ = 2^A/(T+1) with T+1 < t_0+2 =
  11235001691093021257303 < 1/ε ≈ 1.889×10^22 (t_0 the L370(3) certified
  corner floor). (3) The (c) re-derivations verified algebraically in my
  own derivation: dual equality (containment + covolume 1/Δ both sides;
  unit-pivot kernel basis with det = index = Δ), Theorem 6
  (Parseval NM; |f̂|² ≤ M|f̂| off zero ⇒ Σ ≥ N−M), and the epsilon chain
  (g > ε/(1−ε) ⇒ e^g > 1+g > 1/(1−ε) ⇒ 1−e^{−g} > ε ⇒ Δ > 2^A ε) — each
  step sound. (4) Statement fidelity from frozen bytes: the pinned page
  carries the strengthened certificate (lines 207, 291) and the minus-sign
  hit-set identity T = φ(P)−C_m (line 98) — the report's (d) analysis (the
  legacy W6f leg insufficient alone but not load-bearing) matches the
  pinned text. (5) (e) re-checked against the LIVE parent ledger
  (`git show main.collatz.g0:math/lemmas.md`): L2 proved, tier 2, kernel
  `Collatz.L2.claim`, zero `standing: stale` marks — agrees with the frozen
  filing. (6) Contract sweep: all 8 canonical modes + 8 named patterns
  verdicted item-by-item in (b) with n/a filed as verdicts, both
  neighbouring disciplines addressed, verdict word in full, no tier move
  asserted, lots 3–5 honest pending stubs, RECORD.md current.
  (7) Fence check: all writes under the node dir; the `extract.sh`
  addition of `conductor_discrepancy_orbit/evidence/orbit_probe` is a
  genuine lot-2 input (the frozen author engine `rerun_exemplar_75.py`
  references orbit_probe). Cosmetic only: the (c) epsilon-certificate
  paragraph (report lines ~567–572) uses bare parentheses where the
  surrounding text uses `\( \)` math delimiters — same non-claim-affecting
  class as lot 1's dropped backslashes.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash — the whole product lives under the node tree, which
  the token excludes by design; no corpus surface changed; same token as
  the lot-1 pass for the same reason). Exact command run, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
