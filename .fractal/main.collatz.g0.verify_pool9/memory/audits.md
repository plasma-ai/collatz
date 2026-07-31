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
