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

## Fable 5 (claude-fable-5) — 2026-07-31T18:09 UTC — 108.4

- **Central product:** the lot-4 verdict filing — `report/report.md` Lot 4
  parts (a)–(e) + harness section + verdict **refuted-as-stated** for the
  small_order_strata_sieve succinct identity + corner elimination (the
  pinned evidence tree presents `succinct_gcd_identity.py` as the checker
  for the corner all-trivial claim and twice directs "re-run the script to
  verify", while the script's success predicate gates only toy/grid
  failures and ignores `corner_nontrivial_G_d`; the mathematical core —
  arbitrary-divisor/prime-power identity, exact d<=20000 scan, all-prime
  joint-order scope, p=17218217 anchor — survived); updated `RECORD.md`;
  the disjoint harness `harness/lot4_small_order_strata_sieve/` (audit.py,
  controls.sh, rerun.sh, requirements.lock); `extract.sh` extended with the
  frozen route tree.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** every load-bearing surface reproduced fresh. (1) The stated
  rerun command
  (`PYTHON=python3 bash .../lot4_small_order_strata_sieve/rerun.sh`) exited
  0 from my own invocation: author clean scan exit 0 with range 1..20000,
  zero nontrivial G_d, 11,925 nontrivial H_d, max 328 bits, JSON equal to
  the committed provenance file; anchor p:17218217 g:12705234
  order:17218216; the A+1 demonstration printed `d:6 G_d:7`, exit 0,
  `flipped_exit=false`; six verifier legs `checks=6 failures=0` with the
  independent delta-first scan finding `left_candidate_count=0` (the
  stronger fact gcd(Delta,2^d-1)=1 throughout) and the SAME digest
  `00313813...`; `verifier_controls=6 detected=6`, each control flipping
  EXACTLY its named leg (radical_only → prime_power_identity, value 7 vs
  49; scan_wrong_exponent → scan_triviality with the planted {d:6,G_d:7};
  range_truncated → scan_range 19,999; order_single_base → order_scope
  claimed 40609; anchor_wrong_prime → anchor at 17218219 with residue
  3,698,858; gate_fixed → author_exit_gate, the refutation leg's own
  failing input). (2) The decisive witness verified MY OWN WAY, bypassing
  the harness: my own `git archive` extraction of the pin, my own one-line
  sed mutation (diff shows exactly the constant), my own run printed
  `corner_nontrivial_G_d=[{d:6,G_d:7,H_d:7}]` with empty toy/grid lists and
  **exit 0**; frozen line 142 read from my extraction is exactly
  `raise SystemExit(0 if not toy_failures and not grid_failures else 1)`
  and the corner accumulator (lines 84–112) never feeds it, while the
  gating toy/grid checks are corner-independent. (3) Statement fidelity
  from my own read of the pinned bytes: the evidence index says the script
  "proves and checks ... then scans the actual corner, finding G_d = 1 for
  all d <= 20000" and both the JSON blurb and the index tail say "re-run
  the script to verify" — the script is the page's stated verification
  mechanism, so exit-insensitivity to the corner result falsifies the
  presented contract (same defect class as lot 3's twin control;
  the commissioned brief explicitly poses the exit-gating question);
  the route page's own claims (identity, scan, all-prime joint-order
  consequence, anchor, unscanned gap honesty) match the report's (a)
  restatement. (4) My own independent arithmetic (not the harness):
  Kx−AM=1 at the report's Bézout pair; A odd, Delta odd, Delta≡2 mod 3;
  deterministic Miller–Rabin primality of 17218217; 2^A≡3^K mod p;
  g=12705234 with g^K=2, g^A=3 mod p; ord(2)=40609, ord(3)=ord(g)=p−1=
  2^3·53·40609 (both odd factors prime, product exact, cofactor
  certification, lcm law); control prime 17218219 residue 3,698,858;
  synthetic (2,13) d=42 gives G_42=49=7^2 (prime-power multiplicity
  retained, radical answer 7 refuted); A+1 corner G_6=7 and clean G_6=1 by
  modular arithmetic; my own delta-first sample d<=300 all-trivial;
  composition law at toy (41,65) all m,n<25; identity vs direct cleared
  form at the negative twin (7,11) d<=30. The identity's (c)1 derivation
  re-checked algebraically: g^K=2^{1+AM}3^{−KM}=2 via 2^A=3^K, g^A=3^{Kx−AM}=3,
  both directions of the divisor equivalence, no squarefreeness anywhere.
  (5) The anchor engine's own gate checked (the report is silent on it,
  warranted): asserts fire before the print — primality, factorization
  product, p|Delta, full order. (6) (e) re-checked against the LIVE parent
  ledger (`git show main.collatz.g0:math/lemmas.md`): L2 proved tier 2,
  L371/L372 proved tier 1 (both carrying 17218217 as corroboration, cited
  not consumed), L5/L118/L167 tier 1 fences, L526 open, L573/L618/L619
  tier 0, zero `standing: stale` marks anywhere in the live ledger — agrees
  with the filing. (7) Contract sweep against the frozen
  `wiki/nodes/verify.md` (my own extraction): (a)–(e) complete per claim,
  canonical modes + named patterns verdicted item-by-item, three weakest
  steps re-derived, strongest attack exhibited (and it succeeded — stated
  plainly), verdict word in full, no tier move, independence section
  extended with lot 4's four PREPARE checks as command output, RECORD.md
  moved lot 4 to Filed with lot 5 honest pending, pooled summary current.
  (8) Fence check: `git status --porcelain` shows only node-tree paths
  (report/, harness/, RECORD.md, memory/, plans/) — no corpus surface
  touched. Quality note, not a defect: the harness controls reuse the
  baseline's scan cache (constants asserted) rather than recomputing the
  197-second scan per control — the perturbations act on the checked
  quantities downstream of the cache, so no control is weakened.

- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash — the whole product lives under the node tree, which
  the token excludes by design; no corpus surface changed; same token as
  the lot-1/2/3 passes for the same reason). Exact command run, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## Fable 5 (claude-fable-5) — 2026-07-31T17:13 UTC — 108.3

- **Central product:** the lot-3 verdict filing — `report/report.md` Lot 3
  parts (a)–(e) + harness section + verdict **refuted-as-stated** for the
  certificate_admission_price lead (the page's evidence-contract sentence
  "four planted controls flip its verdicts" falls on the `--control twin`
  no-mutation witness; the mathematical core survived); updated `RECORD.md`;
  the disjoint harness `harness/lot3_certificate_admission_price/`
  (audit.py, controls.sh, rerun.sh, requirements.lock); `extract.sh`
  extended for lot-3 inputs.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** every load-bearing surface reproduced fresh. (1) The stated
  rerun command
  (`PYTHON=python3 bash .../lot3_certificate_admission_price/rerun.sh`)
  exited 0 from my own invocation: author clean `status=pass`, four author
  control modes `status=control-detected`,
  `author_twin_payload_equal_after_mode_fields_removed=true`, verifier
  baseline `checks=7 failures=0`, `verifier_controls=5 detected=5` with
  each control flipping EXACTLY its named leg (gap_off_by_one → identity
  leg; state_interval_include_r0 → state-law leg, actual 1 vs false 2;
  drop_75_support_endpoint → (7,5) leg; mutate_95_hit_count → (9,5) leg
  printing 330,804; wrong_d6_factor → (9,6) leg with factor_input
  657,030,219,469), final `status=pass` with the pin echoed. (2) The
  decisive refutation exhibit verified DOUBLY my own way, bypassing the
  harness: the frozen `main.py` twin branch read from pin bytes is
  literally `report["control_detected"] = report["twin_control"]
  ["all_inhabited"]` with the twin data computed identically in all modes
  (no input perturbed, no expected value changed — no counterfactual
  failure distinct from clean), and my own Python comparison of the
  rerun's `author-clean.json` vs `author-control-twin.json` after removing
  only control/control_detected/status gives dict equality and identical
  SHA-256. Statement fidelity: the pinned evidence `_index.md` asserts
  "four planted controls flip its verdicts" and the page says "Controls
  that must flip it" — the refutation targets real pinned sentences, and
  the commissioned audit brief explicitly poses the exit-gating question.
  (3) A finding my own comparison added: `wrong-criterion`'s payload is
  ALSO clean-equal — but its plant is genuine (the frozen source negates
  the criterion predicate in the check, `max(gaps) <= w`, with a real
  control-missed pathway; failures are cleared post-detection, so payload
  equality is expected). The report's wording ("mutates checked
  quantities") is accurate on exactly this distinction, and rerun.sh's
  `author_actual_mutations=3` receipt is backed by explicit asserts
  (altered-witness 15→14, same-prime 330,805→330,804, the negated
  predicate string in source). (4) My own independent arithmetic (not the
  harness): D5 = 19·29·17021·44,835,377,399 = 420,491,770,248,316,829;
  D6 = 11·467·11,979,433·657,030,219,467 = 40,432,553,845,953,101,497,907;
  all ten factors prime by deterministic Miller–Rabin; ord exactness
  G^order = 1 with all proper cofactor powers ≠ 1, order = 7³·953·68581 =
  22,417,688,699, index exactly 2; union bound 44,835,377,399 −
  31,939×203,490 = 38,336,110,289 and surplus 38,793,475,555 − bound =
  457,365,266; C(565,3) = 29,900,930 and C(156,3) = 620,620. (5)
  Statement fidelity of the state-interval restatement checked against
  the frozen route page (the r ≥ 1 law with the r = 0 kill, count 1 vs
  q_0+a_2 = 2); the verifier's adversarial family {1,2,5}^5 is genuinely
  distinct from the author's {1,2,3,4}^5. (6) (e) re-checked against the
  LIVE parent ledger (`git show main.collatz.g0:math/lemmas.md`): L372
  proved tier 1 (sole consumed premise), L5/L118/L167 tier 1 fences, L2
  tier 2, L526 open, zero `standing: stale` marks — agrees with the
  filing. (7) Contract sweep: (a)–(e) complete, canonical modes + named
  patterns verdicted item-by-item, verdict word in full, no tier move,
  independence section extended with lot-3's four PREPARE checks and the
  sealed-inbox read, RECORD.md moved lot 3 to Filed, pooled summary and
  debts honest, lots 4–5 pending stubs intact. (8) Fence check: all
  writes under the node tree (report/, harness/, RECORD.md, memory/,
  plans/) — no corpus surface touched. Quality note, not a defect: five
  of the seven verifier legs have demonstrated planted controls; the
  shared-data leg (whose exact quantities this audit re-verified
  independently) and the author-honesty leg (falsifiable by construction —
  it fails exactly when the twin payloads differ or the direct-assign
  branch is absent, i.e. in the world where the page's claim is true)
  have no planted control; the report claims only "five actual failing
  inputs, each isolated to one leg," which is accurate.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash — the whole product lives under the node tree, which
  the token excludes by design; no corpus surface changed; same token as
  the lot-1 and lot-2 passes for the same reason). Exact command run, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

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

## Fable 5 (claude-fable-5) — 2026-07-31T19:17 UTC — 108.5

- **Central product:** the lot-5 verdict filing — `report/report.md` Lot 5
  parts (a)–(e) + harness section + verdict **refuted-as-stated** for the
  m=3 corner pin (the checker's "m = 3" fixes exactly three positive
  shortcut-profile blocks, which is not L370's word-rung; the surviving
  fragments — the M=3 27-case corner infeasibility, the ordinary-Python
  exit gate, the 368/368 walk classification, the narrow m=92 fence — are
  preserved as survived); the whole-docket reconciliation (report header,
  pooled verdict table, batch-citation section, completion state), updated
  `RECORD.md` with lot 5 Filed and no Pending, terminal `memory/state.md`,
  the disjoint harness `harness/lot5_m3_corner_pin/`, and `extract.sh`
  extended with the frozen route tree and corrected-fence/profile inputs.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** every load-bearing surface reproduced fresh. (1) The stated
  rerun command (`PYTHON=python3 bash
  .../harness/lot5_m3_corner_pin/rerun.sh`) exited 0 from my own
  invocation: pin echoed, `status=archive-extracted` before any code ran,
  author checker `RESULT PASS` with censuses 0/6, 117/126, 1386/1386,
  197340/197340, gate control exit 1, cold walk exit 1, relocation
  diagnostic 368/368, verifier `checks=6 failures=0` with
  `word_rung_scope_refuted=true`, `walk_cold_rerun_refuted=true`,
  `m92_certificate_preserved=false`, `page_verdict=refuted-as-stated`;
  `verifier_controls=6 detected=6`, each control failing EXACTLY its named
  leg (fidelity_wrong_witness → word_rung_fidelity with genuinely
  undershooting perturbed sigmas 275401 < Δ; corner_analogue →
  three_profile_corner; checker_gate_suppressed → author_exit_gate with
  effective exit 0; walk_path_rebased → walk_reproducibility;
  profile_total_shift → walk_classification; scope_broadened →
  falsification_scope). (2) The decisive fidelity witness verified MY OWN
  WAY, bypassing the harness: my own parity-word construction, my own
  cyclic odd-gap letter conversion, my own rung count applied to L370's raw
  definition (not the k_i>1 formula) gave word `2221131121113`, rung 3,
  M=6 at (13,21); my own raw rotated carry sums, shifted by the page's own
  Σ convention read from frozen checker bytes (`Sigma = (S_rot+Δ) >>
  k_pivot`, lines 220–224), equal the report's six figures exactly
  (5314413, 4111517, 3209345, 633179, 581385, 506257), all > Δ = 502829 —
  no rotation undershoots, so the M-vs-rung inventory change is material,
  not terminological; the corner 4-block witness's cell sums (Σk = K exact,
  Σe = A−K exact) and rung 3 confirmed by my own arithmetic. (3) My own
  derivation confirms the conversion lemma m_L370 = #{i: k_i > 1} (block
  (k_i,e_i) → letters [1]^{k_i−1}, e_i+1; the ≥2 letter starts a maximal
  cyclic block iff preceded by a 1 iff k_i > 1), with the no-ones
  degenerate case honestly handled. (4) Statement fidelity from my own
  frozen extraction: the route page's "m = 3 corner rung" section trades in
  L119/L370 rung currency ("L119 carries m <= 91 there"); the checker fixes
  M=3 (six variables k1..e3, compositions into exactly 3 parts); the
  evidence index literally says "Run both with python3 from this directory"
  while frozen `walk_record_witness_test.py:27-28` hard-codes
  `/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.scout2` with no
  fallback; the script's "Exact arithmetic" docstring sits over
  `math.log2(float)` W-bands at lines ~71–78; the m=92 fence sentence with
  "92 rational deficit certificates checked by two independent exact
  verifiers" is on the route page and mirrored in `routes/_index.md`, and
  my own pin-wide `git grep` + `tar -t` listings confirm no 92-certificate
  artifact exists in the route's evidence tree (exactly 4 files) or the
  carry_collapse door tree (index, main.py, two 184-block profiles,
  resolution_addendum.py); the only other textual hits are scout2's node
  memory and unrelated pages. (5) The checker's exit gate read from frozen
  bytes: `assert n_feas == 0` at line 424 reached from leg D,
  `sys.exit(main())`; the report's python -O caveat is honest, and the
  harness demonstrates the gate flips (planted all-feasible → exit 1).
  (6) (e) re-checked against the LIVE parent ledger
  (`git show main.collatz.g0:math/lemmas.md`): L1 proved tier 2, L2 tier 2,
  L119 tier 1, L370 tier 1 (the controlling word-rung definition, quoted
  faithfully in (a)), L371 tier 1, L5/L118/L167 tier 1 fences, L526 open,
  L573/L618/L619 tier 0 uncited as support, zero `standing: stale` marks —
  agrees with the filing. (7) Contract sweep against the frozen
  `wiki/nodes/verify.md` (my own extraction): (a)–(e) complete, the (b)
  table's 16 rows map one-to-one onto the 8 canonical modes + 8 named
  patterns, three weakest steps re-derived (the conversion lemma, the
  disjoint vertex-enumeration corner proof, the walk/fence scope), the
  strongest attack exhibited with exact witnesses (and it succeeded —
  stated plainly), verdict word in full, no tier move, batch-internal
  citation ordering filed, independence section extended with lot 5's four
  PREPARE checks and the post-filing recheck (merge-base
  `1e851280c914a128a068a7a82fccfd129f5d9e4b` invariant — matches my own
  PREPARE read this iteration), RECORD.md lot 5 Filed with the pooled
  five-lot filing paragraph, report header and completion state reconciled
  to whole-docket DELIVERED content, `memory/state.md` terminal with no
  forward-looking lines. (8) Fence check: `git status --porcelain` shows
  only node-tree paths (report/, harness/, RECORD.md, memory/, plans/) —
  no corpus surface touched. Quality notes, not defects: the report's
  "grouped sums" figures are in the page's Σ = (S_rot+Δ)>>k_p convention
  (my raw-ρ recomputation initially differed until I read the convention
  from the frozen checker — the report's figures are exact in the page's
  own currency); the walk-record legs share the `atanh_brackets` primitive
  between the two author scripts, which the report itself discloses in its
  (b) independence row.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash — the whole product lives under the node tree, which
  the token excludes by design; no corpus surface changed; same token as
  the lot-1/2/3/4 passes for the same reason). Exact command run, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool9/.fractal/main.collatz.g0.verify_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
