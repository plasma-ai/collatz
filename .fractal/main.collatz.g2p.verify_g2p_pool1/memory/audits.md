---
name: audits
desc: |
  The node's audit ledger: one entry per iteration's AUDIT verdict on
  the central product, with the audited-state fingerprint tokens.
tags: []
sources: []
created: 2026-07-29T22:24:42Z
updated: 2026-07-29T23:05:30Z
---

# audits

## 20.1

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-29T22:24:08Z
- **Central product:** the Lot 1 (L581) verdict-bearing sections of
  `REPORT.md` on this node's seed, verdict `refuted-as-stated`, plus the
  preserved harness `harness/lot1_l581/` (four verifier legs + author
  reruns).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check (a)–(e) passes clause by clause: header block
  with vehicle/branch/pin/rooted paths; the mandated six lot-1 sections plus
  `## Independence` (four isolation results, empty-subscription check, empty
  inbox UUID log) and `## Harness index` with exact rerun commands; 16
  checklist items covering every canonical mode and named pattern with
  not-applicable filed as verdicts; three weakest steps re-derived; the
  strongest attack exhibited with counts; (e) evaluated at filing time
  against the parent branch's committed ledger bytes (L325, L326: proved,
  tier 1, no stale mark — re-confirmed live at audit time); exactly one
  verdict word, spelled in full. All four verdict-bearing findings
  reproduced in this audit from a FRESH `git archive` extraction of the pin
  into `tmp/audit/artifact/` and fresh reruns in `tmp/audit/`: (1) frozen
  evidence card line 38 says "15/15 checks" while `evidence/main.py` prints
  exactly 14 `[PASS]` rows (my rerun: 14, `OVERALL PASS`, exit 0); (2) B3's
  check string asserts "S grows unboundedly" from a finite N<=4096 horizon;
  (3) B3's pass decision uses `float(S)` threshold comparisons under the
  card's "int/Fraction arithmetic" promise (main.py lines ~264–277, read
  directly); (4) the proof cites "(evidence B1)" for Gamma -> infinity while
  Part B contains no Gamma computation (grep confirms Gamma appears only in
  A1's finite identity). Every claimed attack exhibits with exactly matching
  counts on rerun at the stated commands: walk_attack 16384 words / 49152
  crossing checks / 910781 strict-local checks / 10000x200 randoms
  (5,869,936 checks) with the factor-1.4 mutation control fired and the
  (100)^inf periodic falsifier (max nu=1, max S=1/2); mechanical_attack 18
  records, floor(S=Gamma)=3576 at last, ratio<9; citation_fit distinct odd
  prefixes 42/63/97/130, 332 exact L325(c) bridge checks, 328 exact
  ninth-power L326(iii) weakenings, both mutation controls fired;
  scope_audit reproduces all four findings from my fresh extraction. No
  report-killer found: no claimed-but-unexhibited attack; every leg names a
  failing input in `harness/lot1_l581/README.md` and the mutation controls
  actually fire. Verdict-word adjudication: `refuted-as-stated` is warranted
  — the pinned statement includes the mechanical-word corollary and the
  artifact marks the whole proved, while the corollary's two infinite
  assertions (record-high firing; Gamma -> infinity for a fixed realizer)
  are supported in the frozen artifact only by finite computation and a
  miscited leg — an unproved load-bearing step plus banned checklist moves
  (finite-verification overreach, false reproducibility notes); with only
  two verdict words available, refutation-failed would be false, and the
  report honestly scopes the surviving principal implication for the
  commissioner's grading. No out-of-fence writes: `git status` shows only
  this node's seed tree.
- **Label corrections:** none needed — no tracked text overstates; the
  report's own labels match its evidence.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin

## 20.2

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-29T23:04:10Z
- **Central product:** the Lot 2 (L571) verdict-bearing sections of
  `REPORT.md` on this node's seed, verdict `refuted-as-stated`, plus the
  preserved harness `harness/lot2_l571/` (three verifier legs + two frozen
  author baselines).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check (a)–(e) passes clause by clause: header block
  extended with the rooted L571 and L167 dependency-fit paths; the six
  mandated Lot 2 sections; a 16-item checklist covering all eight canonical
  modes and all eight named patterns with not-applicable filed as verdicts;
  three weakest steps re-derived; the strongest attack exhibited with counts;
  (e) evaluated at filing time against parent committed ledger bytes and
  re-confirmed at audit time (parent still `dc7eab8c`, L167 `proved`, tier 1,
  no stale mark — the exact hash and row the report quotes); exactly one
  Lot 2 verdict word, spelled in full (lot 1's single verdict word intact).
  All verdict-bearing findings reproduced in this audit from a FRESH
  `git archive` extraction of the pin into `tmp/audit/artifact/` (SHA-256
  prefixes match the execute record: `54c322fa`/`6e3d369f`/`c428510f`) and
  fresh reruns judged from printed output: author L571 `ALL CHECKS PASS
  (12 checks)` exit 0; author L167 `ALL CHECKS PASS (23 checks)` exit 0
  including `32/32 re-derived certificates` and its own printed line that
  scale-tuned `u = x + 2^K` reads t-deep at every JUMP_X1 start;
  `affine_attack.py` 3,072,000 identity/label checks, 122,880 reconstruction
  keys, 24,576 lifted words, negative starts and k=0 covered, both mutations
  detected; `ledger_attack.py` 48 layer / 72 grid / 25 CRT / 12 twin checks,
  censuses at (1,7),(2,8),(4,10), compound residue 170 mod 512, densities
  1/512 and 13/512, all three mutations detected; `citation_fit_attack.py`
  3,072 tuned windows across K=1..12 with exact recession pair (+1,-1) and
  all three mutation controls (synthetic survival discharge, U_PRIMARY
  restriction, +1 offset) detected. The verdict's textual basis verified
  against frozen bytes directly: L167 `_proof.md` scoping paragraph says
  window-length-tuned forms such as `u = c(x + 2^K)` defeat generic targets,
  the linear program loses C3, and the theorem survives only "via a per-form
  family augmentation"; L571 Theorem 12 witnesses off `E` only "every killer
  layer of Lemma 5" then asserts "Every inequality of L167's system
  (C1)–(C4) is therefore witnessed off E" — and grep confirms L571's proof
  contains no occurrence of augment/window/tuned/generic/observable and no
  U fencing on the card, so the window-tuned branch of the inherited
  arbitrary-finite-U quantifier is an unproved load-bearing step exactly as
  the report states. Attack arithmetic re-derived by hand at this seat:
  x_0 = 2^K y, y = 2^t(2w+1)-1 gives D_{x+1} = t, v_2(u_K(x_0)) = K+t,
  v_2(u_K(y)) = 0, hence D_{u_K} = -(K+t) and recession (+1,-1); the pure C3
  inference beta_{x+1} <= 0 rejects beta_{x+1} = beta_{u_K} = 1 while the
  actual slope inequality holds with equality. No report-killer found: no
  claimed-but-unexhibited attack; every leg names failing inputs in
  `harness/lot2_l571/README.md` (119 lines, disjointness + exact-arithmetic
  discipline stated, `runtime.txt` present) and no float/random/Decimal in
  any leg. Verdict-word adjudication: `refuted-as-stated` is warranted — the
  pinned clause (v) quantifies over L167's full MARF class (arbitrary finite
  U), and the report honestly scopes what survived (clauses (i)–(iv) and the
  standard/U_PRIMARY off-E extension) with the two repair paths named. No
  out-of-fence writes: `git status` shows only this node's seed tree.
- **Label corrections:** none needed — the report's labels match its
  evidence; independence section carries both iterations' isolation results
  and the empty inbox UUID log.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin

## 20.3

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-29T23:44:53Z
- **Central product:** the Lot 3 (L564) verdict-bearing sections of
  `REPORT.md` on this node's seed, verdict `refuted-as-stated`, plus the
  preserved harness `harness/lot3_l564/` (four verifier legs + frozen
  author baselines).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check (a)–(e) passes clause by clause: header block
  carries the frozen L564 paths; the six mandated Lot 3 sections; a 16-item
  checklist covering all eight canonical modes and all eight named patterns
  with not-applicable filed as verdicts (fails filed on items 11, 12, 13,
  16); three weakest steps re-derived; the strongest attack exhibited with
  counts; (e) evaluated at filing time against parent committed ledger
  bytes and re-verified at audit time (parent still `dc7eab8c`, L564 row
  proved, tier 0, `depends_on: []`; my own normalization script reproduced
  the report's statement SHA-256 `597038ba...` — ledger row and frozen card
  statements normalized-equal); exactly one Lot 3 verdict word, spelled in
  full (lots 1–2 still exactly one each; 3 verdict-word lines total in the
  report). All verdict-bearing findings reproduced in this audit from a
  FRESH `git archive` extraction of the pin into `tmp/audit/artifact/`
  (16 files; full-table SHA-256 `d1f45936...` matches the execute record)
  and fresh reruns judged from printed output: the central τ=1 finding
  verified directly from frozen bytes with no harness in between — clause
  (5) pins "with a word witness for every tau <= 53" while
  {1,2}^1 = {(1),(2)} = {2^0 1, 2^1} is exactly the two excluded stems, so
  the off-stem minimization domain at τ=1 is EMPTY; the frozen full table's
  τ=1 row prints `>5000000000` in all three off-stem columns with no
  witness; and the frozen summary line "least-positive-odd off-stem minima
  CERTIFIED (value <= Y) for tau in 1..53 with no gaps" is false as printed
  (census.py line 270 hard-codes "1.." while its own certified set starts
  at 2; quick mode analogously prints "1..29"). The 3^19 proof defect
  verified by exact arithmetic (3^19 = 1162261467 < 5*10^9; least
  sufficient power 3^21 = 10460353203) against `_proof.md` line 116's
  literal "3^19 = 1162261467 > Y" with Y fixed at 5*10^9. Fresh audit
  reruns of all four legs from my own extraction: duality_attack --depth 12
  → 797160 residue visits / 8190 words / 12282 lifts / 53255 assertions,
  both mutations detected; class_census (Y=5e9, depth 56, raw cross-check
  14) → 10222500 surviving lifts / 32766 raw-walk cross-checks / 5144861
  assertions, all 56 author rows matched, retained=2 at τ=55/56, τ=54
  off-stem 971546410, drift-change set exactly {39..43}, three mutations
  detected, the [FINDING] τ=1 line printed; closed_form_attack
  --max-depth 300 → 1812 assertions, stems/children closed forms to 300,
  witness rep 971546410, least cutoff d=21, both mutations detected;
  scope_attack → 14 assertions, NODE/card statement SHA `dc7dfa79...`
  match, empty depends_on, all four findings, both synthetic-repair
  mutation controls red. Author baseline: --quick 147467 and full 30726667
  assertions, both regenerated tables byte-identical to committed copies
  (cmp silent). Disjointness verified by code inspection, not README
  trust: class_census.py's primitive is class-side BFS lifting
  (candidate_rep = rep + k*3^depth; endpoint transport endpoint + k*2^A;
  one-death law asserted on every node BEFORE the threshold cut;
  monotonicity structural) versus the author's word-side DFS carry
  recursion — different enumeration direction, generation object, and
  update primitive; the incremental rule cross-validated against raw
  integer walks through depth 14. No report-killer found: no
  claimed-but-unexhibited attack (every count reproduced); no
  pass-regardless leg (each leg's failing inputs named in README and each
  mutation control observed firing in MY reruns; the scope leg's
  detectors compute the inventory emptiness and the arithmetic falsity,
  and go red under the synthetic repairs "2 <= tau <= 53" and 3^21).
  Verdict-word adjudication: `refuted-as-stated` is warranted — the
  pinned clause (5) quantifies through τ=1 without the inventory bound
  (named checklist mode: sequence quantifiers carry inventory bounds),
  the promised witness does not exist there, and the frozen evidence
  reproducibly prints a false certification range (named mode:
  reproducibility notes are claims); with only two verdict words,
  refutation-failed would be false, and the report honestly scopes the
  surviving fragments (clauses (1), (2), (3)'s displayed algebra, (4)
  census-confirmed with a repairable proof-constant defect, and (5) on
  the repaired range 2..53) for the commissioner's grading. No
  out-of-fence writes: `git status` shows only this node's seed tree.
- **Label corrections:** none needed — the report's labels match its
  evidence; `memory/state.md` records lot 3 filed / lot 4 next;
  independence section carries the Lot 3 continuation with the four
  isolation results and the empty inbox log (0 total, no UUIDs).
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin

## 20.4

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T00:38:16Z
- **Central product:** the Lot 4 (L563) verdict-bearing sections of
  `REPORT.md` on this node's seed, verdict `refuted-as-stated`, plus the
  preserved harness `harness/lot4_l563/` (five verifier legs + frozen
  author baseline rerun).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check (a)–(e) passes clause by clause: the six
  mandated Lot 4 sections; a 16-item checklist covering all canonical
  modes and named patterns with not-applicable filed as verdicts (fails
  filed on items 7, 10, 11, 12, 13, 16); three weakest steps re-derived;
  the strongest attack exhibited with counts; (e) evaluated at filing
  time against parent committed ledger bytes and re-verified at audit
  time (parent still `dc7eab8c`, L563 row proved, tier 0,
  `depends_on: []`, live row text matching the frozen card; the
  card/NODE normalized SHA-256 `9b8c8d4e...` reproduced by my fresh
  scope-leg rerun); exactly one Lot 4 verdict word, spelled in full
  (four verdict lines total in the report, one per lot). All
  verdict-bearing findings reproduced in this audit from a FRESH
  `git archive` extraction of the pin into `tmp/audit/artifact/` (all
  nine SHA-256 hashes identical to the execute record) with a FRESH
  audit venv (CPython 3.13.12): transfer_attack → 65,532 signed binary /
  671,844 signed wide / 512 large cases, 19,589,385 exact assertions,
  the c=-1, w=(1) counterexample printed (A=1, c_w=-1, r_w=x_end=1,
  Q_w=-2 against clause (b)'s `>= 0` telescope of value 0; clause (c)'s
  signless peel returns letter 2 where the word ends in 1), all four
  mutation controls fired; departure_attack → exact cylinder law k=1..7,
  mod-2^26 whole counts (16777216, 4194304, 4194304, 4194304) with the
  odd-part refinement (h mod 8 in {1,3}) halving every cell, 205 exact
  assertions, mutations fired; tail_attack → 2,097,150 binary + 335,922
  wide words, 1950+711 tail inequalities, 32,152,781 assertions;
  gibbs_attack → Z <= 95813618942951394824975/95814755007508361773056
  < 1 by four integer-power enclosures plus the sharpness witness
  H/A > 0.35919 at denominator 2^18, 33 assertions; scope_attack → 46
  assertions, all three textual findings printed; author evidence
  main.py → exit 0, 1,443,765 exact assertions, sign coverage confirmed
  as follower-only ("240 signed cases"; SI/EP plus-side), and the
  author output itself prints the overreach "the stratum cannot be
  refined even one bit further". Both verdict-bearing findings ALSO
  re-derived by hand at this seat, independent of any harness: (1) the
  telescope identity c_w + 2^A - 3^tau = sum_i 3^(tau-i)(2^(a_i)-2)
  2^(A_{i-1}) verified algebraically to hold exactly at c=+1 via
  3 c_w = 3^tau + S1 - 2^A and to fail at c=-1 on w=(1) (Q_w = -2,
  telescope 0); the frozen `_proof.md` asserts it "visibly >= 0" with
  no sign restriction one section after explicitly handling the mirror
  in (a), and the frozen card's own prose says "map: M_{3,c}, both
  signs" (desc), "No clause is sign-blind", and "Every clause of the
  statement carries a complete proof"; (2) for fixed k the valuation
  weights 4:2:1 over v = 3k-2, 3k-1, 3k split to the 4:1:1:1 class law
  by h mod 4, and retaining h mod 8 in {1,3} halves each of L/X/x/S
  cells while leaving k independent — a proper measure-1/2 2-adic
  refinement preserving the whole law, falsifying the statement's
  universal sentence "the law survives no refinement of the stratum",
  which the frozen card supports only by two mod-32 instances. The
  j-range defect confirmed from the card: `P(k >= j) = 4 * 2^(-3j)`
  carries no j inventory and is false at j = 0 (reads 4 where the left
  side is 1). No report-killer found: no claimed-but-unexhibited attack
  (every count reproduced); no pass-regardless leg (each leg names its
  failing inputs in `harness/lot4_l563/README.md` and its mutation
  controls fired in MY reruns; the two central findings hold by hand
  arithmetic with no harness in between). Verdict-word adjudication:
  `refuted-as-stated` is warranted — the pinned statement scopes (b)
  and (c) over the signed setting where both are false as printed, and
  independently of any sign-scope reading, clause (e)'s universal
  no-refinement consequence is a false claim surface inside the pinned
  statement (named checklist modes: finite verification beyond
  base-case coverage; infinite-family uniformity from finitely many
  instances) with the j-inventory unstated; the report honestly scopes
  the survivors (clause (a) both signs, (d), (f), the plus-side content
  of (b), (c), (g), and (e)'s corrected core at j >= 1) and names the
  short repairs for the commissioner's grading. No out-of-fence writes:
  `git status` shows only this node's seed tree.
- **Label corrections:** none needed — the report's labels match its
  evidence; `memory/state.md` records lot 4 filed / lot 5 next; the
  independence section carries the Lot 4 continuation with the four
  isolation results and the empty inbox log (0 total, no UUIDs).
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin

## 20.5

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T01:41:07Z
- **Central product:** the Lot 5 (windowed table) product sections of
  `REPORT.md` on this node's seed — the independently recomputed 18-row
  anchored windowed rung/sign minima table — plus the preserved harness
  `harness/lot5_windowed_table/` (two disjoint generators, convention
  ledger, two dual-reading tables, mutation controls, consistency riders).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check passes clause by clause: the six mandated
  Lot 5 sections (the sixth is `— product`, correctly carrying the
  commissioned table instead of a verdict word — the contract pins verdict
  words to lots 1–4 only, and the report has exactly four
  `refuted-as-stated` lines, zero in the Lot 5 range); the REPORT.md diff
  is 299 pure insertions, so lots 1–4 verdict-bearing bytes are untouched
  and only the shared `## Independence` (now carrying the fifth
  continuation's four isolation results and the still-empty inbox UUID
  log) and `## Harness index` (lot 5 bootstrap + exact aggregate rerun +
  rider commands) grew; the dependency section's live read verified at
  this seat (`git show main.collatz.g2p:math/lemmas.md`, parent still
  `dc7eab8c`, L568 `proved` tier 0 with card `depends_on: [L545]`, L545
  `proved` tier 0, no in-flight state requiring a dual reading). All
  verdict-bearing computation reproduced fresh at this seat: a FRESH
  `git archive` extraction of the pin (64 files) into `tmp/audit/` and a
  FRESH venv ran the exact README aggregate command and printed
  `LOT5_AGGREGATE PASS` with byte-identical leg tables at the report's
  stated SHA-256 (`0a54b76d...`), the b1 dual reading at `d382f390...`,
  the convention ledger at `e638448e...`, and all three mutation controls
  firing at the exact values the report quotes (deep anchor
  `a0+1` -> minimum/witness change + broken anchor congruence;
  `(27,17),-` five-to-four-offset boundary `33363@4` -> `319433@0`;
  `(19,12)` sign flip `1@370` -> `11@820`). INDEPENDENT recomputation at
  this seat, code written fresh at audit (not the harness's), reproduced
  ALL 16 nonempty rows exactly — minima, earliest witnesses, and chain
  counts — and verified every witness congruence
  `m == sign * D_prev^{-1} * 2^t (mod D)`; periods 4/12/1705 at the small
  rungs confirm the full-cycle truncation convention. Convention pins
  verified against frozen bytes directly: the step-error chain
  `+1,-1,-139,+13,-7153,-7153,-7153,420491770248316829` re-derived
  exactly (forcing the degenerate first rung `(3,2)`, correcting the
  PLAN's `(2,1)` guess — EXECUTE re-derived rather than trusted, as
  briefed); the frozen `descend_to_base_sampling` route's worked
  instances (`1@370` planted head at `(19,12)`; `33363@4` for the
  `(27,17)` minus five-offset window) match the product table and the
  boundary control verbatim; window length 2e5 and the
  doubling/halving orientation split are quoted from the frozen
  `window_zone_localization` lead; the chain-head rule (odd elements
  below D/2, one per maximal run) instantiates the statement's EXACTNESS
  clause; the five disclosed interpretation ambiguities are preserved
  machine-readably in `convention_ledger.json` with both dual-reading
  tables committed beside the primary. The two legs are structurally
  disjoint by code inspection at this seat: leg A walks forward by
  `x -> 2x mod D` from the offset-0 anchor with early period stop; leg B
  jumps to exponent 199999 by modular powering and walks the whole
  interval backward via the unique predecessor halving map — different
  direction, transition primitive, and stopping rule; both also differ
  from the retained author routes (bounded carry-quotient transport scan;
  planted-value census). The completion requirement's product shape is
  met: machine-readable CSV, one row per rung/sign with rung, sign,
  window offset, minimum, and per-prime witness exponents (`2^t 3^0`),
  the two degenerate `D=1` rows explicit and empty, and the report's
  inline table equal to the CSV (verified independently row by row at
  this seat; CSV SHA-256 re-hashed and matching). No report-killer found:
  no claimed-but-unexhibited attack (every count, hash, and control value
  reproduced); no pass-regardless leg (controls fire, failing inputs
  named in the README, and the audit's own independent implementation
  agrees on all 32 minima/witness cells). The consistency rider's scope
  finding (the full-period divisor sieve does not transplant to a fixed
  window: `39/3 = 13` lands at offset 202742, outside `[0,200000)`)
  reproduces from the preserved JSON and is honestly fenced in the
  report. No out-of-fence writes: `git status` shows only this node's
  seed tree; `math/`, `wiki/`, `helm/` untouched.
- **Label corrections:** none needed — the report's labels match its
  evidence; the product asserts no consumer-window constant, no
  index-family exhaustiveness, and no claim verdict, exactly as the
  frozen door and the commissioning mission scope it.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
