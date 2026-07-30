---
name: audits
desc: The node's audit ledger — one verdict entry per iteration's AUDIT seat.
tags: []
sources: []
created: 2026-07-30T03:31:28Z
updated: 2026-07-30T03:31:28Z
---

# audits

## Iteration 31.1

- **Auditor model stamp:** Claude (Fable 5), `claude-fable-5` — attached AUDIT
  seat, auditing the detached EXECUTE seat's cold product.
- **Timestamp:** `date -u` printed `2026-07-30T03:31:28Z`.
- **Label:** 31.1.
- **Central product:** docket row 1 filed in `report/report.md` — the L587
  pre-adjudication verdict **refuted-as-stated** (three exact witnesses
  against the frozen card/proof; canonical exclusion conclusion itself not
  counterexampled) — plus the three-leg verifier harness `harness/L587/`.
- **Verdict: SURVIVED** — not refuted by this pass. Concrete grounds, each
  re-derived from artifacts and fresh re-runs in `tmp/audit/`, never from the
  record's self-assessment:
  1. **Frozen-byte attributions verified.** `git show <pin>` confirms:
     `_index.md:144` prints `V = E_s - mu[delta < 0]   (so V >= -1)`;
     `_proof.md:164-167` prints the T-normalization `nu = 0` with the
     wrap justified only by `c >= 0`; `_proof.md:175-176` prints
     `0.631 mu <= K + 0.631`; `_index.md:115-122` prints the `j = 22`
     overlap sentence and the exhaustive-runs ceilings 16/192/256. The
     frozen `evidence/cover/main.py` says "exact integer arithmetic
     throughout" while deriving CF/alpha/log3 from fixed-precision
     `Decimal` — (b)5 finding accurate.
  2. **All three refutation witnesses independently reconfirmed** by my own
     exact-integer script (`tmp/audit/witness_check.py`, printed
     `AUDIT_WITNESSES=ALL_CONFIRMED`): (i) j=5, s=1, delta=-4 gives
     E_1=2, V=-2 with membership 2^8·53^2 < 3^22; (ii) j=5, s=q_5, mu=1
     gives c=0, term-1 3-exponent -1 (and c=0 for EVERY odd mu, so the
     wrap nu=0 line fails on an infinite family); (iii) at (j,mu)=(9,10000),
     3^(631·9999) > (2^10000-1)^1000 refutes the decimal line inside the
     claimed range (membership 2^20000·31867^2 <= 3^14929 confirmed), while
     the exact replacement mu·log_3 2 <= K + log_3 2 holds.
  3. **Harness legs re-run fresh at the report's stated commands** (system
     `python3`, repo root): transport (7656/2148/2148/45852 cases, 0
     failures), mag2_direct (j=3: 1/10 + 4/40 letter-invalid hits, j=4 and
     j=6: 0 hits, counts equal to the author's committed census),
     uniform_and_surface (mu_max {5:11, 7:185, 8:265}; 902/113220/352450
     claimed configs, 0 hits, 0 unclosed certificates incl. all 922 wrap
     rows; advertised ceilings also 0 hits) — all `VERDICT=PASS`, exit 0.
  4. **All three planted controls flip**: each corrupts mathematics (wrap
     multiplier deleted; a conductor replaced by 1), never a hardcoded
     string; fresh runs printed `VERDICT=FAIL`, exit 1, with the failing
     check lines. No decorative leg.
  5. **The load-bearing "no hit" primitive cross-validated**: my own
     `tmp/audit/collapse_crosscheck.py` compared the harness's
     Wronskian-collapse residue against direct denominator-cleared rho
     divisibility at j=5 across all 902 claimed rows — 0 mismatches
     (`AUDIT_COLLAPSE_XCHECK=PASS`).
  6. **Contract check clause-by-clause**: header block, independence section
     (four isolation facts as command output, subscription forensics, inbox
     0/0, sole sanctioned live read), (a) faithful restatement, (b) all 8
     canonical modes + all 8 named patterns each with a filed verdict,
     (c) three weakest steps re-derived (spot-checked: rho(2,3,0,1,2) =
     637 = 49·13 and rho(3,0,1,2,2) = 481 = 37·13 both correct), (d)
     attack exhibited with disjointness named and rerun commands, (e)
     re-run myself — L328 and L372 `proved`, tier 1, no stale mark, in
     `git show main.collatz.g0:math/lemmas.md`. Verdict words spelled in
     full throughout; no tier motion; rows 2-3 honest pending stubs.
  7. **Fences held**: untracked project surface is exactly
     `harness/L587/{README.md,mag2_direct.py,transport.py,uniform_and_surface.py}`
     and `report/report.md`; no `math/`/`wiki/`/`helm/` writes;
     `harness/L587/__pycache__/` is git-ignored (`!!` in
     `git status --ignored`), so it cannot be committed and sits outside
     the fingerprint — checked, non-issue.
- **Notes for the next PLAN (no defect, informational):** the verdict
  wording — refuted-as-stated on the complete pinned artifact while the
  exclusion conclusion itself survived the counterexample search — is the
  honest reading of the canon's two verdict words given real errors in
  load-bearing proof lines; the report states the distinction explicitly.
  Row 2 (L576) shares the transport and size currency: the wrap nu
  accounting and decimal-rounding genre found here should be run as audit
  queries against L576's dossier per the generalize-every-catch rule.
- **Audited-state fingerprint (recorded last, after all writes):**
  `894187260ad2545832e93f5715bd70b36bbf5726`, produced by exactly:

  ```bash
  export NODE_DIR=".fractal/main.collatz.g0.verify_area2_shell" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_area2_shell/.fractal/main.collatz.g0.verify_area2_shell/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_area2_shell/.fractal/main.collatz.g0.verify_area2_shell/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
