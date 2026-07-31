---
name: audits
desc: |
  The audit ledger: one entry per iteration, appended by the attached
  AUDIT seat — model stamp, timestamp, iteration label, central product,
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP), reason, and the
  audited-state fingerprint.
tags: []
sources: []
created: 2026-07-30T16:11:53Z
updated: 2026-07-30T16:11:53Z
---

# audits

## 53.1

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T16:11:28Z
- **Iteration:** 53.1
- **Central product:** the verdict-bearing report at
  `.fractal/main.collatz.g2p.verify_g2p_pool4/REPORT.md` — scaffold (header
  block, Independence, Harness index, all 30 mandated lot headings, lots 2–5
  as 24 PENDING stubs) plus Lot 1 (L393(a)+(b) repaired) adjudicated with
  verdict `refutation-failed`, and the preserved disjoint harness at
  `.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/`.
- **Verdict:** SURVIVED
- **Reason:** not refuted by this pass. Contract check clause-by-clause:
  header block names vehicle/branch/pin and every rooted path read
  (including the disclosed extra frozen read of the pre-repair steward
  report for the adopted harness's command vector — committed bytes at the
  pin, lawful); Independence carries the four PREPARE isolation facts, the
  subscription check, and the empty inbox UUID log; Harness index gives
  exact rerun commands; lot 1 (a) restatement is faithful to the statement
  of record, (b) files all 17 checklist items plus the two
  pointed-elsewhere disciplines with none silent, (c) re-derives three
  weakest steps (partition exhaustiveness via liminf=∞ ⇔ lim=∞; the
  fake-cell contradiction from L325(a),(c) boundedness x_p ≤ x_0·P_∞·2^W;
  the dip-cost chain P_p ≥ 2^(d−W)/x_0 with log(1+t) ≤ t giving coefficient
  3) — each verified correct by this seat's own reading, including the
  singleton-fake-cell countermodel that proves the repaired attribution
  ("partition alone") sound, (d) exhibits a four-part attack rather than
  asserting it, (e) checks L325 against the live parent ledger (proved,
  tier 1, no stale mark; no L581 citation, so no dual reading owed);
  exactly one verdict token in the file, spelled in full, in lot 1's
  verdict section. Fresh re-runs by this seat under `tmp/audit/`: the
  independent harness normal pass reproduced the report's exact counts
  (72,958 word-first rows, 16 semantic subsets, singleton-A independence
  witness, 128 certified log checks, max 99/160 Mercator terms, exit 0);
  five teeth re-run fresh all failed nonzero at their named sites
  (overlap_cell 1, demand_fake_empty 1 at the singleton-A countermodel leg,
  corrupt_affine 1 at the named recurrence row, dip-constant 100 exit 1
  with a certified violation at word p=29/W=6/d=11, log-terms-cap 1 exit 2
  loudly on cap exhaustion); the frozen author evidence quick mode printed
  `ALL CHECKS PASS (12 checks)`, exit 0. No leg passes regardless of the
  claim; no claimed attack is unexhibited. RECORD.md carries the live 53.1
  stamp; no file outside the node tree changed; subscriptions empty and
  inbox 0/0 at this seat's own check. Note for COMMIT (not a defect of the
  report): `harness/l393/__pycache__/` is a build artifact worth excluding
  from the commit surface.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  corpus surface — this node's products live under its own tree, excluded
  by design), via, run from the repo toplevel with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 53.2

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T16:44:47Z
- **Iteration:** 53.2
- **Central product:** the Lot 2 (post_floor_residual) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool4/REPORT.md` — all six mandated
  lot-2 sections filed with the single lot-level verdict `refuted-as-stated`
  (per-result: PF-H2-minus equivalence, mantissa inequality (1), and the
  (PACKAGE) filing rule survive; the instrument-shape theorem, the exhaustive
  datum-collapse/survivor table, and the width-zero ghost last-element law
  fall) — plus the preserved disjoint harness at
  `.fractal/main.collatz.g2p.verify_g2p_pool4/harness/residual/`.
- **Verdict:** SURVIVED
- **Reason:** not refuted by this pass. Statement-of-record fidelity checked
  against the frozen card directly: the attacked sentences exist verbatim —
  the instrument paragraph's "needs c(cell) <= K/x_cell … so C = infinity is
  EQUIVALENT to … i.e. to the dyadic-occupancy lower bound" (card lines
  110–116), the "exactly three candidate data existed" / "sole survivor"
  table (144, 161–167), and the ghost "last tame time exactly
  floor(W/(log2(3)-1)) … at widths 0-8" (191–192, with the evidence card's
  own "widths 0-8" scope) — so the three falls attack what the page asserts,
  and the three survivals are proved in the report by re-derivation this
  seat checked line by line (the B⇒E Boolean reduction on L683 + L325(e);
  the m-ratio chain m_{k1}/m_{k0} = AP·((1+1/x_{k1})/(1+1/x_{k0}))·
  2^{d_{k0}-d_{k1}} with factors in [1/2,2] × [2^-V,2^V] and P ≥ 1; the
  PACKAGE conditional equivalence). The countermodels are exact and correct
  by this seat's own derivation: a_j=1/j vs c_j=1/j^2 (domination without
  equivalence), block-regrouping of 2^-j (equal mass, unbounded ratio — kills
  the "needs" quantifier), n_j=ceil(2^j/j) (divergent reciprocal mass with
  n_j/2^j → 0, within the odd-integer shell inventory for j ≥ 3), and
  T_0 = ∅ (3^N > 2^N for all N ≥ 1) against the displayed floor 0. Fresh
  re-runs by this seat under `tmp/audit/53_2/`: the independent harness
  normal pass reproduced every reported count exactly (card SHA e3034996…,
  10 Boolean models, 12,282 word-first segments and endpoint identities,
  4,094 same-clock distinct-absolute-value pairs, sparse density 1/64, ghost
  reverse boundaries 0..64 with W=0 → None, PACKAGE countermodel
  (True,True,False), exit 0); all six programmatic teeth plus the
  changed-frozen-byte tooth re-run fresh failed exit 1 each at exactly their
  named legs; the author ghost leg re-run fresh printed `{0: 0, …}` — the
  sentinel-as-member defect witnessed live, with the sentinel line confirmed
  at `q2_clock_ghost.py:131` (`last = tame[-1] if tame else 0`), and its
  regenerated JSON byte-identical to the committed artifact (SHA 79ba742a…),
  proving the finding is a statement defect, not a stale-output artifact;
  the author mantissa leg re-run fresh printed 0 bound violations and 72,419
  dropped-factor negative-control violations, exit 0. Contract check: header
  block discloses the lot-2 reads; Independence carries the four isolation
  results with the 53.2 re-checks folded per item and an empty UUID log;
  Harness index gives exact rerun commands for the author legs and the
  independent harness; all 17 checklist items (8 canonical modes + 9 named
  patterns, mapped one-to-one against `wiki/nodes/verify.md`) plus both
  pointed disciplines adjudicated, none silent; the (e) check per asserted
  result matches this seat's own live-ledger reads (L683/L325/L146/L147/L582
  proved tier 1, L260/L261 tier 2, L265 tier 0, L528 open; no L581 row
  citation in the five results, so no dual reading owed — the L581-ladder
  lead pointers in the "must do" inventory are tier-0 context, named as such
  in the report); exactly two verdict tokens in the file, both spelled in
  full (lots 1 and 2); lots 3–5 remain 18 PENDING stubs; lot 1 unchanged.
  No claimed attack is unexhibited; no independent leg passes regardless of
  its claim (every leg has a demonstrated failing input) — the one
  pass-regardless author leg (ghost at W=0) is itself filed as checklist
  finding 16. Fences held: changes confined to the node tree (REPORT.md,
  memory/isolation.md, harness/residual/, the 53.2 plan file); subscriptions
  empty and inbox 0/0 at this seat's own check. RECORD.md carries the live
  53.2 stamp. Note for COMMIT (not a defect): `harness/residual/` contains
  no `__pycache__`; the audit scratch lives under `tmp/` and is
  git-excluded.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  corpus surface — this node's products live under its own tree, excluded
  by design; identical to 53.1's token), via, run from the repo toplevel
  with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 53.3

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T17:22:56Z (`date -u`).
- **Iteration label:** 53.3.
- **Central product:** REPORT.md lot 3 (post_floor_counting_fence)
  adjudication — six contract sections filed, lot-level verdict
  `refuted-as-stated` with per-result disposition — plus the preserved
  disjoint harness `harness/fence/independent_fence.py` (+ README) and the
  author-leg re-runs recorded in Harness index entries 7–9.
- **Verdict:** SURVIVED — not refuted by this pass, never "verified".
- **Reason:** The verdict's three load-bearing catches were re-established
  from artifacts, not from the record. (1) Family-certificate counterexample:
  this seat recomputed V_3 for `P^5Q^3P^16` at N=600 FROM SCRATCH (own
  20-line integer script in `tmp/audit/`, bit-length bin convention read
  from frozen `word_fence.py` source) → V_3 = 48, the unique bin exceeding
  47 — independently confirming the harness's exhaustive-DP result
  (`cap=48,bin=3,code=PPPPPQQQPPPPPPPPPPPPPPPP`) against the frozen page's
  "V_j ≤ 47 uniform at N = 600" sentence (page line 221). (2) Internal
  contradiction: both sentences read verbatim on the frozen card — "kills
  every witness code with unbounded repetitions" (line 181) vs the
  law-affordable infinite survivor c bullet (line 200ff). (3)
  Pass-regardless author leg: read from frozen bytes — `word_fence.py:143`
  gates `good` on `max_visits_per_dyadic_block <= 4` while every committed
  JSON records m=3 maxima 74/75, so all four artifacts carry
  `countermodel_exists: false` and print `NO_COUNTERMODEL_IN_THIS_FAMILY`;
  `main.py` never reads that Boolean and prints
  `POST_FLOOR_COUNTING_FENCE_PASS` — checklist item 16 files this honestly
  as the aggregate leg's missing effective failing input. Fresh re-runs in
  `tmp/audit/`: the disjoint harness's exact normal command exited 0
  printing all three FINDING lines, `EXPECTED_FINDINGS=3`,
  survivors 1507/262144 at q=18, the p240 last-tame table, crossover pairs
  (64,4)/(256,12)/(1024,43)/(10^6,40585) matching the page's displayed
  indices, and saturation v2=976; two mutation teeth
  (`erase_cap48_code`, `ignore_author_self_negation`) fired nonzero at
  their named sites. Contract mechanics verified from disk: 30/30 mandated
  headings + Independence + Harness index; exactly three lot-level verdict
  tokens, all spelled in full; 12 PENDING stubs confined to lots 4–5; diff
  hunks confined to header/Independence/Harness-index/lot-3 block (lots 1–2
  bodies untouched); header discloses the lot-3 subject and context reads;
  RECORD.md stamped 53.3. Dependency check verified: parent tip
  `0745ba5658…` matches this seat's own `git rev-parse`; spot-checked rows
  L11/L35/L379 proved tier 1 and L265 tier 0 in the live parent ledger,
  matching the report's (e) filings; no lot-3 result cites the L581 row, so
  no dual reading is owed. Fences held: only REPORT.md and
  memory/isolation.md modified; new files confined to `harness/fence/` and
  the 53.3 plan; subscriptions `[]` and inbox 0/0 at this seat's own check.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  corpus surface — this node's products live under its own tree, excluded
  by design; identical to 53.1's and 53.2's token), via, run from the repo
  toplevel with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 53.4

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T18:12:49Z (`date -u`).
- **Iteration label:** 53.4.
- **Central product:** REPORT.md lot 4 (diagonal_exposure_wall +
  anchored_cost_sign_separation) adjudication — six contract sections
  filed, lot-level verdict `refuted-as-stated` with per-result
  disposition — plus the preserved disjoint harness
  `harness/l581_leads/independent_leads.py` (+ README) and the author-leg
  re-runs recorded in Harness index entries 10–12.
- **Verdict:** SURVIVED — not refuted by this pass, never "verified".
- **Reason:** The verdict's five load-bearing catches were re-established
  from artifacts, not from the record. (1) Every attacked sentence exists
  verbatim in frozen bytes at this seat's own grep: DEW's "Delta+ is the
  exposure coordinate of the retired position-aware" (card line 39) with
  the asserted "e_N = bit_N(n)" (line 46) and no `:=` definition anywhere
  on the card; ACSS's universal "For every n and every a >= bitlen(n), on
  each lane" (line 58) with zero occurrences of "finite depth"; the
  "| anchored | unbounded |" table row (line 84); "can never be a
  component of any KILL" (line 88); DEW's "bounded-multiplicity" BW-FRESH
  sentence (line 82); and the author census's fixed-point skip at frozen
  `twin_separation.py:56` (`if sign < 0 and n == 1:`). (2) This seat's own
  from-scratch forward-map script (`tmp/audit/53_4/own_witness_check.py`,
  neither the author's sweep loops nor the harness's closed-affine
  states) independently reconfirmed the load-bearing exact facts: the
  three pinch witnesses (1,2,d=1,Z=0), (25,6,d=2,Z=0), (27,18,d=4,Z=1)
  with zero window exposure; e_N == bit_N(n) at every tested cell; the
  mirror orbit of 1 constant over 64 steps (the v_2(0) pole); the plus
  orbit of 1 carrying no d>=3 anchor in 128 steps and hence zero deep-run
  budget (the "unbounded" countermodel); the n=1 exposure profile e_0=1,
  rest 0 (the BW-FRESH countermodel); a 1,715-deep-cell mirror sweep with
  all 669 zero-cost cells at residue +1 and the depth-3 evenness
  criterion exceptionless both directions; zero plus-lane deep zero-cost
  cells — `OWN_WITNESS_CHECK_PASS`, exit 0 (one logic bug in this seat's
  own first draft was found and fixed before use; the product was never
  implicated). Fresh re-runs in `tmp/audit/53_4/`: the disjoint harness's
  exact README command exited 0 printing the same censuses
  (38071,7717,0)/(33498,7008,2659), 32,764 cylinder identities, the
  disjoint-range census (32781,7095,2600) with full +1-residue coverage,
  all five FINDING lines, `EXPECTED_FINDINGS=5`, and
  `L581_LEADS_DISJOINT_AUDIT_PASS`; all NINE mutation teeth re-run fresh
  by this seat exited 1 at their named sites (finding-suppression teeth
  fail the expected-findings-set check — the findings are
  computation-backed in source, lines 285–410: the fixed-point gap
  computes the constant mirror orbit AND requires the card sentence
  verbatim; the BW-FRESH and budget gaps compute n=1's 64/64 positive
  prefixes and 0-deep-anchor inventory; the definition gap checks card
  text; the sentences are sanity-bound). Both frozen author legs re-run
  fresh by this seat exited 0 printing their verdict lines, and all three
  regenerated `out/*.json` artifacts byte-matched `git show` at the pin —
  no stale artifact, no printed-verdict/JSON contradiction (the lot-2/3
  pass-regardless pattern does not recur here); the author legs' missing
  gates (mirror pole, BW-FRESH multiplicity, infinite Z-inventory,
  categorical ruling) are filed honestly as checklist item 16. Contract
  mechanics verified from disk: 30/30 mandated headings + Independence +
  Harness index; exactly four lot-level verdict tokens, all spelled in
  full; 6 PENDING stubs confined to lot 5; diff hunks confined to
  header/Independence/Harness-index/lot-4 block (lots 1–3 bodies
  untouched per the hunk map); header discloses the lot-4 subject and
  context reads; RECORD.md stamped 53.4. Checklist maps one-to-one to
  `wiki/nodes/verify.md` (8 canonical modes = items 1–8, 8 named patterns
  = items 9–16, generalize-every-catch = item 17, both pointed
  disciplines adjudicated). Dependency check verified: parent tip
  `0745ba5658…` matches this seat's own `git rev-parse`; this seat's own
  ledger reads confirm L146 t1, L265 t0, L321 t1, L334 t1, L581 t0, all
  `proved`, matching the report's (e) filings; the L146 interpreted-c
  fence citation is supported by the row's own port-grading text
  (sign-blind class data `Blind_F` composed with the oriented diagram
  atom in `A_F + Blind_F + Port_{d*}`), checked in the raw row bytes; no
  core result cites the L581 row, so the dual reading is correctly
  conditional. Fences held: only REPORT.md and memory/isolation.md
  modified; new files confined to `harness/l581_leads/` and the 53.4
  plan; subscriptions header-only and inbox 0/0 at this seat's own final
  check; audit scratch under `tmp/` is git-excluded.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  corpus surface — this node's products live under its own tree, excluded
  by design; identical to 53.1–53.3's token), via, run from the repo
  toplevel with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 53.5

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T18:50:35Z (`date -u`).
- **Iteration label:** 53.5.
- **Central product:** REPORT.md lot 5 (L582 verification record)
  adjudication — six contract sections filed, lot-level verdict
  `refuted-as-stated` on three record-defect findings (the adoption, never
  the row's mathematics) — plus the preserved disjoint harness
  `harness/l582_record/audit_record.py` (+ README), the finalized
  Independence and Harness index sections completing the five-lot report,
  and the priority-6 parent verdict-summary radio (UUID `F8669DF9`).
- **Verdict:** SURVIVED — not refuted by this pass, never "verified".
- **Reason:** The verdict's three load-bearing findings were re-established
  by this seat from committed bytes, independently of the report's own
  runs: (1) `git ls-tree -r 97dee8c3` shows the complete frozen L582 tree
  is exactly four files with no `evidence/verify/` directory, so no
  adopted keeper leg, graded report, or commissioning record sits beside
  the claim; (2) the frozen card's sole second-grader attribution is "the
  commissioning node's review seat" (card line ~99) with no name and no
  quoted pass/void grading record, while `git log` on the card shows the
  same `main.collatz.g2p` identity minted the row (0e9e8b21) and asserted
  tier 1 (ebcb536d), so the countersign clause applies; (3) the pooled
  README's literal rerun command names
  `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python` and
  `--root .../tmp/frozen`, zero `tmp/` paths are committed in the pool2
  tree at the pin, and running the literal command from this seat's fresh
  archive printed `no such file or directory` before Python started. The
  contract text each finding leans on was verified in the frozen
  `wiki/nodes/verify.md` raw bytes: grading pass-or-void BEFORE any tier
  assertion with the grader "named alongside the verifier" (line ~209),
  the author-as-manager countersign with "the card names both graders"
  (lines ~55-61), the commissioning record + graded report landing "under
  the claim's `evidence/verify/` at adoption" (lines ~85-87, item 7
  ~131-138), and durable references with node names "never as the
  load-bearing citation" (lines ~233-241). The node's preserved harness
  re-ran fresh in this seat's own `tmp/audit/` scratch from a fresh
  `git archive` extraction: normal run printed 14/14 references, the three
  findings, the committed-table digest `aa36d1fd…`, 2036/2036 certificate
  replays, `EXPECTED_FINDINGS=3`, `L582_RECORD_AUDIT_PASS`, exit 0; all
  four mutation teeth exited 1, `corrupt_first_E` failing at exactly "row
  1: completion numerator is nonintegral" — so no leg passes regardless
  (a repaired record or corrupted table each has a demonstrated failing
  input). Contract mechanics verified from disk: zero PENDING tokens;
  30/30 mandated lot headings plus Independence and Harness index; exactly
  one verdict token in each of the five verdict sections, all spelled in
  full (lot 1 refutation-failed; lots 2-5 refuted-as-stated); lot 5's
  checklist carries all 17 items plus both pointed disciplines with the
  two hits (11, 13) matching the exhibited findings; the Independence
  section carries all five lots' four-check results, the
  subscription-empty checks, and the empty docket UUID log; the Harness
  index entry for `harness/l582_record/` names the exact rerun this seat
  reproduced. Dependency check verified against the live parent ledger at
  this seat's own read: parent tip `0745ba5658…` matches the report's;
  L260 proved tier 2 (the sole mathematical premise), L582 proved tier 1
  (the record subject, not a premise); no L581 citation in lot 5, so the
  dual reading is correctly inapplicable. The completion radio verified in
  the sent log: UUID `F8669DF9`, priority 6, recipient `main.collatz.g2p`,
  five lines in lot order with Lot 1 (`refutation-failed`) named first,
  sent 2026-07-30T18:42Z after the verdict text was filed — same
  iteration, no findings detail beyond the one-line-per-lot summary.
  Fences held: tracked diff touches only REPORT.md and
  memory/isolation.md; new files confined to `harness/l582_record/` and
  the 53.5 plan; no `math/`, `wiki/`, or `helm/` writes; subscriptions
  header-only and inbox 0/0 at this seat's own check; the verdict is
  framed record-only with the tier move left to the commissioner. RECORD.md
  stamped 53.5 with predecessor artifacts archived, not adopted.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  corpus surface — this node's products live under its own tree, excluded
  by design; identical to 53.1–53.4's token), via, run from the repo
  toplevel with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
