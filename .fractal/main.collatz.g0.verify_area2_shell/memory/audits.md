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

## Iteration 31.2

- **Auditor model stamp:** Claude (Fable 5), `claude-fable-5` — attached AUDIT
  seat, auditing the detached EXECUTE seat's cold product.
- **Timestamp:** `date -u` printed `2026-07-30T04:26:35Z`.
- **Label:** 31.2.
- **Central product:** docket row 2 filed in `report/report.md` — the L576
  pre-adjudication verdict **refutation-failed** (repaired dossier survived;
  three non-load-bearing surface discrepancies disclosed) — plus the four-leg
  verifier harness `harness/L576/`.
- **Verdict: SURVIVED** — not refuted by this pass. Concrete grounds, each
  re-derived from artifacts and fresh re-runs in `tmp/audit/`, never from the
  record's self-assessment:
  1. **All eight harness commands re-run fresh** at the README's stated
     commands (system `python3`, repo root): the four ordinary legs printed
     `FAILURES=0`, `VERDICT=PASS`, exit 0 (finite census 40/264/3280/5512/
     186660/883120 configs at j=3..8 with hits 4/0/0/0/0/0 and zero
     letter-valid; margins; splice; tail; interlocks; W2S j=2..13); the four
     controls printed `VERDICT=FAIL`, exit 1 with failures 1/4/4/12. Every
     control corrupts mathematics (D_4 -> 1, 49 -> 40, 13.3 -> 133, W2S sign
     flip), never a string. No decorative leg: each has a nameable failing
     input (a letter-valid hit; a false margin; a broken Cond pattern; a
     false Wronskian identity).
  2. **Independent third-route census agrees exactly.** My own
     `tmp/audit/census_crosscheck.py` — all rotations enumerated outright,
     literal definitional rho in Z[1/2] via `Fraction`, no fixed-representative
     reduction, no O(1) update, no transport identity — printed
     `AUDIT_CENSUS_XCHECK=PASS`: j=3 gives 20 formal hits (uniformly 4 per
     rotation, 0 letter-valid; the four cut-0 words match the harness's
     printed hits, each containing a 0 letter), j=4 and j=5 give 0 hits over
     all rotations. This independently validates both the census and the
     rotation-transport reduction.
  3. **Load-bearing integer witnesses re-verified directly** (one-liner,
     exact ints/Fractions): K1 `40^15*2^4 < 49^15`; `40^1500*2^275 < 3^5211`;
     `3^1737 < 49^500`; `3^1237 < 16^500`; R `4^60*2^197 < 205^60`;
     interlocks `49^2 < 3^11`, `49^3 < 3^11`, `49^2*16 < 3^12`; tail certs
     `360^100 < 3^537`, `10590737^250 < 3^3681`. Margin order re-derived in
     log3: K1 (0.0165) < K3 (0.0503) < K2/H2a (0.0690) < K4 (0.1847) — K1
     uniquely binding, matching the docket brief and the report.
  4. **All three disclosed findings verified against frozen bytes** at the
     pin: `_proof.md` prints `76.79` where exact B2 = 5.37*(1+13.3) =
     76.791 (and the j=15 ceiling survives exactly: 3*(176.89*14.724 +
     76.791) + 12 = 25174869/3125 = 8055.95808 < 8057, re-derived);
     `uniform_check.py:210` docstring claims `49 >= 3^3.543`, false by
     `49^1000 < 3^3543`, while the executed predicate is exact-integer;
     the L618 third W2S carrier exists at the pin
     (`clause_iv_w2s_anchor_at_aj1`), and the proof's Lemma W2S header
     really does assert only "machine-verified ... by two independent
     implementations" — the report's it-does-not-refute-the-page reading is
     faithful.
  5. **Contract clause-by-clause:** header block extended with every L576
     surface read; independence section carries both iterations' four
     isolation facts, subscription forensics, inbox 0/0, sole sanctioned
     live read; (a) faithful to ledger row 431 (j>=4 formal, j=3
     letter-valid, consequence scope, magnitude-2 non-coverage); (b) 8
     canonical modes + 8 named patterns + 8 docket-specific surfaces, every
     one with a filed verdict; (c) three weakest steps re-derived; (d)
     attack exhibited with exact rerun commands; (e) re-run myself —
     `git show main.collatz.g0:math/lemmas.md`: L328 proved/tier 1, L372
     proved/tier 1, L576 open, zero `stale` matches. Verdict word spelled
     in full; no tier motion anywhere.
  6. **Fences held:** the L587 report section hashes identical between HEAD
     and worktree (`dacad797...`, equal to the EXECUTE record's stated
     value; my first mismatch was my own sed range including the changed
     terminator heading — resolved, not a finding); the L588 stub is
     byte-identical; only `report/report.md`, `harness/L576/`, and node
     records were touched; no author-code imports in any leg (stdlib only;
     the w2s leg reads pinned sources as data needles, never executes
     them); `tools ledger --check`, `tools reflint`, `git diff --check`
     all clean on re-run.
- **Notes for the next PLAN (no defect, informational):** row 3 (L588) is
  the remaining docket row; its brief's Theta* envelope and clause-(iv)
  ceiling arithmetic are certificate-style computations well suited to the
  same exact-integer harness discipline. The docket's "no third W2S
  implementation" premise being false at the pin is worth naming in the
  completion radio so the commissioner can correct the expectation at its
  source.
- **Audited-state fingerprint (recorded last, after all writes):**
  `fa448915d31e6cca2194b9e073c5fd84524c32d9`, produced by exactly the same
  command text as 31.1's entry above (tracked project diff plus untracked
  project files, memory wiki and node tree excluded). Recorded after the
  verdict entry and both corrections; no claim-bearing surface was written
  by this seat.

## Iteration 31.3

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T05:13:28Z. **Label:** 31.3.
- **Central product:** the L588 row-3 section of `report/report.md` —
  pre-adjudication verdict **refuted-as-stated** on an exact `x = 1`
  witness against the canonical first-descent consequence sentence — plus
  the four-leg disjoint harness `harness/L588/`.
- **Verdict: SURVIVED** — not refuted by this pass. Concrete grounds, each
  re-derived from artifacts or my own fresh runs, never the record's
  self-assessment:
  1. **Witness re-verified from committed bytes and by hand.** From
     `git show <pin>:.../_index.md` (my own read): the "Consequently the
     first integer-descent index equals the first word-descent index
     whenever either is below J" sentence carries no floor, frame, or
     `x > 1` qualifier; the ledger row 438 at the pin carries it verbatim.
     Hand arithmetic: `x = 1` gives `a_1 = v_2(4) = 2`, `c_1 = 2`,
     `2^2 = 4 > 3`, so the first word-descent index is `1 < J`, while
     `x_j = 1` for every `j` — no strict integer-descent index exists.
  2. **The strongest counter-reading fails.** I attacked the refutation
     per the execute record's own pointer. (a) Scope defense: clause
     (ii)'s hypothesis is bound inside its own if-then sentence; the
     consequence sentence states its only condition as "whenever either
     is below J", which `x = 1` satisfies. (b) Presupposition defense
     (the equality claim fails to refer when no integer-descent index
     exists, hence vacuous): even granting it, the sentence's second
     conjunct — "the two predicates agree at every index through that
     first descent" — fails concretely at `j = 1` (word predicate true,
     integer predicate false), with "that first descent" referring to the
     existing first word-descent index. (c) The proof's own corollary
     derivation (`_proof.md` lines ~396–400, read from the pin) assumes
     `x > X_w` explicitly, confirming the statement dropped its intended
     hypothesis. The refuted-as-stated verdict is robust under every
     reading I could construct.
  3. **Load-bearing evidence re-run fresh.** `bash harness/L588/run_all.sh`
     from the repository root, transcript preserved at
     `tmp/audit/l588/run_all_audit.txt`: all four ordinary legs printed
     `FAILURES=0`, `VERDICT=PASS`; all four planted controls printed
     `VERDICT=FAIL` with failures 1/1/2/2 and expected exit 1;
     `SUITE=PASS`, exit 0. The witness line printed fresh:
     `X1_WITNESS=x=1 first_word=1 first_strict_integer=None
     fixed_orbit=True`. No decorative leg: each leg's named failing input
     is its demonstrated control; `frame_scope.py`'s witness check is
     structurally live (requires `first_word == 1` and no strict integer
     index; the `nonstrict-descent` control flips exactly it).
  4. **Report-killer hunt.** Attack claimed and exhibited: yes — exact
     witness, runnable command, fresh output. Leg passing regardless: no —
     controls flip every leg. Author-code independence: AST-level import
     scan shows stdlib only (`argparse`, `decimal`, `fractions`, `math`);
     zero author-path literals in any leg (my own grep).
  5. **Contract clause-by-clause.** (a) restated in the verifier's words
     with the five-clause skeleton and the scope fences; (b) all 8
     canonical modes + all 8 named patterns each with a filed verdict,
     plus 7 docket-specific surfaces (including the W2S third-carrier
     correction, kept as a reproducibility-surface note, not support);
     (c) three weakest steps re-derived; (d) strongest attack exhibited
     with exact rerun and control commands; (e) re-run myself:
     `git show main.collatz.g0:math/lemmas.md` gives L1/L2 at tier 2,
     L369/L370/L371 at tier 1; the frozen card carries `depends_on: []`
     (line 74); the ledger's only `stale` matches sit on L302/L303
     (map-convention rows, terminology-only here — the card restates the
     odd-Syracuse definition inline), so no (e) citation is stale or
     tier-0. Verdict words spelled in full; "moves no tier" stated; the
     pending stub is gone; exactly one of each L588 heading.
  6. **Fences held.** My own span hashes: the L587 section
     (`dacad797404a2b5b...`) and L576 section (`43b4bf4e3e501c29...`)
     byte-identical between worktree and HEAD; `harness/L587/` and
     `harness/L576/` untouched; the independence section's item 8 matches
     `memory/isolation.md` § 31.3 fact for fact.

- **Disclosed finding (non-load-bearing by the contract's own void
  test):** the report's header block was not extended with a "Frozen L588
  surfaces read" bullet or with `harness/L588` under "Verifier artifacts"
  (rows 1–2 practice extended the header per row). Every L588 byte read
  IS resolvable inside the report — the L588 verdict section lists all
  five frozen files by rooted path and names the verifier artifacts — so
  `wiki/nodes/verify.md`'s stated void criterion ("a report whose reader
  cannot resolve what was read, or who read it") is not met. This seat's
  pen is labels only, so the omission is disclosed, not repaired: COMMIT
  should name it in the completion radio so the commissioner can accept
  the placement or fix it at adoption. Also noted: EXECUTE's one-line
  lint touch to this ledger (a blank line) changed no content — checked,
  non-issue.
- **Audited-state fingerprint (recorded last, after all writes):**
  `10a0dc7cca5c81f15ad2d4b3572df593ebb38bdf`, produced by exactly the same
  command text as the entries above (tracked project diff plus untracked
  project files, memory wiki and node tree excluded; `NODE_DIR` confirmed
  as this node's `.fractal` directory at run time). Recorded after the
  verdict entry; no correction extension was needed (SURVIVED, labels
  accurate as filed) and no claim-bearing surface was written by this
  seat.
