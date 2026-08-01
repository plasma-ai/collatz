---
name: audits
desc: |
  The audit ledger: one entry per iteration AUDIT verdict on the
  iteration's central product, with corrections and the audited-state
  fingerprint.
tags: []
sources: []
created: 2026-08-01T03:00:24Z
updated: 2026-08-01T03:00:24Z
---

# audits

## 148.1

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T03:00:24Z
- **Label:** 148.1
- **Central product:** the lot (a) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — all six Lot 1
  sections filed, lot verdict `refuted-as-stated` with per-asserted-result
  verdict lines and the named sharp-vs-conservative source-scope ruling
  (conservative `139/140` selected; recomputation/restatement of L651's
  displayed constant ruled owed) — plus the preserved two-leg harness under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
  from artifacts or reproduced fresh in `tmp/audit/`, never from the record's
  self-assessment:
  - Contract check clause by clause: header block (vehicle/branch/pin/rooted
    paths) present; (a) restatement faithful to the frozen L651 `statement:`
    frontmatter and the lead's labelled instruments (spot-checked against
    `git show d89c1ec9:` bytes); (b) all 8 canonical modes + 8 named patterns
    + the 2 pointed-elsewhere disciplines each carry an explicit verdict;
    (c) three weakest steps re-derived; (d) strongest attack exhibited, not
    asserted; (e) dependency check against the live parent ledger; verdict
    words spelled in full, exactly one lot-level verdict for lot 1; lots 2–5
    present as PENDING skeleton; Independence and Harness index present.
  - Fresh re-runs (my own scratch, printed output judged):
    `harness/lot_a/independent_arithmetic.py` → all PASS lines, exit 0
    (q=139 first passing, q=138 fails; sharp enclosure
    [342461780.798, 342462713.248] < 343000000, which also brackets the
    author's closed-form 342462706.89 — two structurally disjoint routes
    agreeing; conservative q=140 recomputation admits the same 277/278
    majorant). `harness/lot_a/evidence_gate_attack.py` → PASS, exit 0:
    the PINNED `ledger_census.py` (fetched by `git show` inside the leg)
    exits 0 while printing `"all_probes_agree": false`.
  - The verdict's factual basis verified against frozen bytes: the lead page
    states the owed source check verbatim ("The custody-frozen source PDF is
    not on this worktree's reachable surface... the transfer needs a
    source-level re-read"; conservative `139/140` variant "immune"); L651
    `_proof.md` consumes the sharp census at step (2) and carries the
    source-scope disclosure as part of its own standing, mandating exactly
    the ruling the report files; the committed `ledger_census.log` itself
    contains `"all_probes_agree": false` at line 164; `reach_separation.py`
    line 49 loops `m in range(4, 22)` under a "converges" verdict;
    `ks_ledger_discharge.py` line 77 truncates moments at
    `range(29, 60_000)`.
  - Dependency tiers re-read live from
    `git show main.collatz.g2p:math/lemmas.md`: L10/L115/L325/L329 tier 1,
    L683 tier 2, no stale marks — matching the report's (e) section.
  - Report-killer hunt: the claimed attacks are exhibited (reproduced above);
    no decoration legs — the README names a real failing input per leg, the
    gate-attack leg goes red if the pinned driver were fail-loud, and the
    `278/279` sensitivity leg shows the enclosure check discriminates.
- **Notes (no correction executed):** the Independence section describes the
  empty inbox metadata listing as "[]" where the actual output was an empty
  CSV table — the substance (zero arrivals, zero UUIDs) is true and was
  re-confirmed at this seat. The Harness index's third entry
  (`tmp/execute/run_author_evidence.py`) sits under the git-ignored node
  `tmp/` and is therefore scratch-only by construction; both verdict-bearing
  independent legs are preserved under `harness/lot_a/`. The scratch
  `tmp/execute/RECORD.md` repeats the `all_deposit` overstatement corrected
  below (scratch, not a claim surface — left as is).

### Correction extension (label-level, this seat's pen)

- **Defect:** report.md's checklist item "Reproducibility notes are claims"
  stated the pinned `ledger_census.py` `all_deposit` flag is "initialized but
  never changed or reported". The pinned bytes contradict "never changed":
  line 73 initializes it and line 120 updates it (`all_deposit &=
  seed_ok["deposit"]`). What the evidence supports: the flag is updated but
  never printed, never folded into `all_probes_agree`, and never gates the
  exit code.
- **Correction:** the sentence in report.md is rewritten to state exactly
  that. The checklist item's verdict (violated) is unchanged — its primary
  witness (`all_probes_agree: false` printed with exit 0, red flag present
  in the committed log itself) is independently reproduced.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash: the claim-bearing corpus surface outside the node tree and memory is
  untouched, as a sealed verifier's must be; the report and harness live
  under the node tree, outside this hash, their post-audit integrity the
  commissioner's to grade).
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 148.2

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T03:32:29Z
- **Label:** 148.2
- **Central product:** the lot (b) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — all six Lot 2
  sections filed, lot verdict `refuted-as-stated` with per-asserted-result
  verdict lines over T0–T9, T8'(i)–(iv), the sign consequence, and all three
  evidence gates — plus the preserved structurally disjoint leg
  (`beta_one_counterexample.py` with its README) under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
  from artifacts or reproduced fresh, never from the record's self-assessment:
  - Contract check clause by clause: header intact; (a) restatement faithful
    to the frozen `statement:` frontmatter (read whole from
    `git show d89c1ec9:` bytes into `tmp/audit/`); (b) 8 canonical modes + 8
    named patterns + 2 neighbouring disciplines each carry an explicit
    verdict; (c) three weakest steps re-derived and verified against the
    frozen proof's own lines (the `benign` wave-off at proof line 42; T4's
    parity from "`B_j` is divisible by 3" at lines 85–88, false at
    `B = 3/2`); (d) strongest attack exhibited, not asserted; (e) evaluated
    against the live parent ledger per the canon's tier-≥1 rule; exactly one
    lot-2 verdict word, spelled in full; lots 3–5 remain PENDING skeleton.
  - Fresh re-runs (my own scratch, printed output judged): the normal leg
    printed `counterexample-confirmed` with the exact witness
    (`x=(1,1,1,1)`, `y=(4,5,13,17)`, `a=(1,1,1)`, `b=(1,2,1)`, event epoch 2,
    `m=-1/2`, `eta=5/8`, `zeta=7/9`, `eta_3=1/16`) and exited 0; the red
    tooth `--tamper-y2 11` printed the exact discrepancy (`y_2=13`) and
    exited 1.
  - The counterexample re-derived by hand at this seat, independently of both
    the author drivers and the verifier leg: h=1 is a legal odd unit head
    under the frozen conventions (steering `1<<1 = 2 mod 9`); the least-legal
    gaps, T2 (`2^3·(1/8) = 1`), T3 (`-5/8 < -1/2 <= 0`), `zeta_2 = 1/3+4/9 =
    7/9`, GT at the event row (`(5/4 - 2 + 15/16)/3 = 1/16`), deep/shallow
    margins (base `m=-1/2<=0` deep, companion `13-12=1` shallow, `sigma_2=-1`,
    `y_3=17` deep), and T8'(ii) healing (`3 < 3/2` false; row 3 matched) all
    check exactly.
  - Strawman hunt against the frozen bytes: the statement quantifies over
    "a legal odd head, a unit mod 3" with NO `beta` fence; T4 asserts "Every
    margin event satisfies `|eta_j| >= 1`" plus the proved positive-arm strict
    form; T8(a) says "both unconditionally"; T8'(iii) says `zeta_j < 2`
    "force[s] `|m_j| = 1`"; the SIGN CONSEQUENCE's hypotheses hold at the
    witness (`e_1=2, e_2=3`) while `eta_J > 1` fails. Every refuted clause is
    attacked at its actual pinned strength.
  - Harness quality: the leg derives the trace from the conventions (no
    hard-coded conclusions — every value is `require`d against the exact
    derivation), asserts the refutations (it goes red if T4 held), and
    re-verifies the same-row survivors (GT/ledger/drop-deep identity, T2, T3,
    T7, T8'(ii)), isolating the defect to the `beta=1` threshold/parity step.
    Structural disjointness holds: single closed-form boundary trace with
    `Fraction` cuts versus the authors' integer-margin forward sweeps from
    bit length 3.
  - Dependency check re-verified live at this seat: citation set in the
    frozen page/proof is exactly {L34, L247, L260, L261, L321, L328, L644,
    L646} (grep over the frozen bytes); live tiers L34=1, L247=0, L260=2,
    L261=2, L321=1, L328=1, L644=0, L646=0 — matching the report; canon
    clause (e) reads "a tier-0 load-bearing citation fails the claim's audit
    outright", so the L644(I) finding in T8'(iv) is per canon, and the L247
    terminology exemption is the canon's own carve-out.
  - Author-gate rerun artifacts verified: `tmp/execute/author_runs/` stdout
    files carry 5459/243, 391727, 535150, 963-mismatch counts; recorded
    return codes `main=0 event_law=0 mutation=1 event_pair=0`.
  - Memory pages (docket, state) checked against the diff: accurate, no
    overstatement; RECORD.md stamped 148.2.
- **Notes (no correction executed):** the Independence section again writes
  the empty metadata listings as "[]" where this seat's CLI listing prints an
  empty CSV table (EXECUTE's JSON-form reads plausibly printed `[]`); the
  substance — zero arrivals, zero UUIDs, empty subscription table — was
  re-confirmed at this seat. The Harness index's author-rerun entries live
  under git-ignored `tmp/` and are scratch by construction (as at 148.1);
  both verdict-bearing legs are preserved under `harness/`. The report
  self-flags the T9 "one epoch per mismatch row" phrasing as imprecise but
  unconsumed; concurred.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash again: the claim-bearing corpus surface outside the node tree and
  memory is untouched — the sealed verifier wrote only its own report,
  harness, memory, and plan, all under the node tree and excluded from
  this hash; their post-audit integrity is the commissioner's to grade).
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 148.3

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T04:05:15Z
- **Label:** 148.3
- **Central product:** the lot (c) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — all six Lot 3
  sections filed, lot verdict `refuted-as-stated` with per-lead verdicts
  (c1 `anchor_transport_inventory` refuted-as-stated; c2
  `pd_predecessor_closure` refuted-as-stated) and per-labelled-result lines —
  plus the two preserved structurally disjoint legs under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
  from artifacts or reproduced fresh in `tmp/audit/`, never from the record's
  self-assessment:
  - Contract check clause by clause: header block extended with both c1/c2
    page and evidence-tree paths; (a) restatements checked against the full
    pinned pages (read whole from `git show d89c1ec9:` bytes at this node's
    PLAN seat, decisive sentences re-confirmed byte-level at this seat:
    the iff-component sentence at frozen line 76, the Zone-I sentence at
    lines 175–176, the "Two corpus facts are consumed"/L241 (W2i) line at 63,
    the "every bounded return" clause at line 236); (b) 18 checklist items =
    8 canonical modes + 8 named patterns + 2 pointed-elsewhere disciplines,
    every one an explicit per-lead verdict, same format the 148.1/148.2
    filings used; (c) three weakest steps re-derived; (d) strongest attack
    exhibited, not asserted; (e) dependency check matches this seat's own
    live re-read; exactly one lot-3 verdict word, spelled in full; lots 4–5
    remain PENDING with no verdict word; Independence and Harness index
    updated for lot (c).
  - Fresh re-runs (my own scratch, printed output judged):
    `c1_independent.py` → GREEN exit 0, all six census rows
    `(10,4,2),(48,0,0),(68,0,0),(174,0,0),(287,0,0),(424,0,0)`, reach table
    `176/211/386/962/1582/1705`, zones `957/549`, witness bits
    `{261:21, 779:53, 973:22, 1690:29}` — every count matching the frozen
    page — and the `u=243` witness printed; `--tamper` → RED exit 1 naming
    the perturbed census row (genuine data-path discrimination).
    `c2_forward_definition.py --seed-max 5001 --orbit-cap 10000` → GREEN
    exit 0 over 94,971 states / 56,620 consecutive pd pairs, 27,617 Lemma-P
    equality rows, 7,808 C0 equation rows; `--tamper` → RED exit 1.
  - The strongest attack re-derived by hand at this seat, independently of
    both author code and the verifier leg: `u = 243 = 3^5` has source
    coordinate `(7,4,-4)` (rebuilds `5·7 − 13·4 + 4·65 = 243`), target
    coordinate `(5521,10,0)` (rebuilds `13·5521 − 7153·10 = 243`),
    `gcd(243,13) = gcd(243,7153) = 1`, source lift `|−4| ≤ B=4`, transferred
    bound `ceil(5·5/7153) = 1 ≥ 0`; every conductor `q` is coprime to 3
    (`|2^a − 3^k| ≢ 0 mod 3`), so any licensed representation of 243 forces
    `q=1, t=0, beta=5`, which `K=5` excludes at rung `(8,5)` and `K=12`
    admits at `(19,12)` — the iff's reverse direction fails as stated, with
    the ambient bijection intact. The Zone-I finding is the page's own
    arithmetic: reach `1705` of `1705` at `B = 2^128−1` covers Zone I
    (957 ⊂ 1705), contradicting the unqualified bolded sentence, and the
    page's own "the reach bound is vacuous at that rung" concedes the
    substance. The c2 quantifier finding checks: the fixed-`k` premise
    removes, per fixed pd-distance `J`, all but finitely many odd-carrying
    bounded returns — an eventual statement — while the frozen clause says
    "every bounded return", strictly stronger than what the proof yields.
  - Dependency check re-verified live at this seat:
    `git show main.collatz.g2p:math/lemmas.md` gives L29=1, L34=1, L241=0,
    L296=0, L393=0, L427=open, L527/L528=open, L568=0, L582=2, L592=0,
    L611=1 — identical to the report's (e) section; the c2 page's own
    "consumed" declaration of L241 (W2i) at live tier 0 makes the strict
    contract-(e) failure a correct filing, and the redundant-definition
    dual reading (W2i re-derives in one line by splitting the defining
    maximum at `k=0`, confirmed by the forward leg's per-step recurrence
    check) is filed beside it, never in place of it.
  - L611 bookkeeping verified against the live row: `A(n,r) =
    exp((6n)^{3n}(r+1))` at `n=2` is `exp(12^6(2|S|+1))` with rank `2|S|`;
    nondegeneracy for `2X − 3Y = 1` is automatic (both subsums nonzero).
    Lemma P's chain (`3d_{t'} ≥ 3(d_t−1) + 2(d_t−1) = 5d_t−5` hence
    `d_t ≤ d_{t'}+1`), Lemma C's odd-step clause (backward odd-free chain
    strictly decreases time, crosses any `T_0`, bounds infinitely many
    values against L29(i)), and Lemma H's two-threshold pinch
    (`2L ≥ 3d_{t'}` from the left endpoint pd, `2(L−1) < 3d_{t'}` from
    no intervening depth-0 pd time) each re-derived and found sound —
    consistent with their refutation-failed lines.
  - Report-killer hunt: both claimed attacks are exhibited and reproduce
    fresh; the c1 leg fails on any count mismatch (tamper proves the
    comparison path); the c2 leg's checks sit on genuine boundaries
    (27,617 P-equality rows, C0 rows at the S boundary), so a tightened
    constant fires — not decoration.
- **Notes (no correction executed):**
  - The c2 `--tamper` appends a synthetic failure rather than perturbing a
    checked quantity: it demonstrates the exit path, not the checks'
    sensitivity. The leg's discrimination rests on the boundary-contact
    counts above, which the run prints; the README's "failing input" line
    is literally true. A future leg should tamper a checked constant
    instead. Not consumed by the verdict.
  - The c1 fence verdict line ("refuted-as-stated insofar as it does not
    fence the rung-dependent license sets") stretches the verdict word onto
    an omission — the fence asserts nothing false; the defect it fails to
    fence is item 1's, already filed. Hedged in place ("insofar as", with
    the surviving disclaimers named), and the lot verdict rides on the
    item 1 and item 5 findings independently, so left as the EXECUTE
    seat's judgment call within the fences-are-adjudicated-surfaces canon.
  - The Independence section again writes empty metadata listings as "[]"
    where this seat's CLI prints an empty CSV table; substance (0 total,
    zero UUIDs, empty subscription table) re-confirmed at this seat.
  - Author-gate rerun artifacts under git-ignored `tmp/` are scratch by
    construction (as at 148.1/148.2); both verdict-bearing legs are
    preserved under `harness/lot_c/` and the harness index says the
    author reruns "are targets, not disjoint legs".

### Correction extension (label-level, this seat's pen)

- **Defect:** `memory/docket.md` and `memory/state.md` still carried the
  148.2 state ("Lots (c)–(e) remain unadjudicated"; "Next work is lot (c)")
  — tracked text contradicted by the lot (c) sections now filed in
  `report.md`. EXECUTE updated the report and harness but not the memory
  docket pages this iteration.
- **Correction:** both pages rewritten to what the evidence supports —
  lot (c) filed `refuted-as-stated` with its per-lead grounds and harness
  path recorded, lots (d)–(e) remaining, next work lot (d). No report or
  harness text needed correction; the verdict above is unchanged.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash again: the claim-bearing corpus surface outside the node tree and
  memory is untouched — the sealed verifier wrote only its own report,
  harness, memory, and plan, all under the node tree and excluded from
  this hash; their post-audit integrity is the commissioner's to grade).
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 148.4

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T04:40:33Z
- **Label:** 148.4
- **Central product:** the lot (d) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — all six Lot 4
  sections filed, lot verdict `refuted-as-stated` with seven
  per-asserted-result verdict lines (wrapper-path repair, narrow
  annotated-record conversion, commissioned-strength provenance
  resolution, rule-JSON replacement/match, supplied regeneration
  commands, keeper old-pin clean rerun, keeper current-repair role) —
  plus the preserved structurally disjoint current-pin leg under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
  from artifacts or reproduced fresh in `tmp/audit/`, never from the record's
  self-assessment:
  - Contract check clause by clause: header intact; (a) restatement checked
    against the frozen bytes at this seat — the route page's decisive
    sentences re-read whole from `git show d89c1ec9:` ("All three REPAIRED
    in place at this filing", the wrapper "runs whole: 2,360 rows",
    `source_sha256.txt` "converted to an annotated provenance record",
    citations "corrected to the committed compact family + regeneration
    commands", the keeper "re-runs clean from the filed location"); (b) 18
    checklist items = 8 canonical modes + 8 named patterns + 2 neighbouring
    disciplines, each an explicit verdict, same format as 148.1–148.3;
    (c) three weakest steps re-derived; (d) strongest attack exhibited, not
    asserted; (e) dependency check matches this seat's live re-read; exactly
    one lot-4 verdict word spelled in full; Lot 5 remains PENDING with no
    verdict word; Independence and Harness index updated for lot (d).
  - The three verdict-bearing falls each independently re-verified from
    frozen bytes at this seat: (1) `source_sha256.txt` records SHA-256
    `93448d7a…` against basename `rewriting-collatz.pdf` and itself states
    the digest "cannot be recomputed from frozen bytes here"; the PDF is
    absent at both plausible pin paths (`git show` exit 128 at repo root and
    beside the record) — no frozen bytes exist to hash, so the
    commissioned-strength "provenance resolves" fails. (2) Neither
    `ENCODING_LEMMA_AUDIT.md` nor the stage_b `_index.md` contains a single
    `python3` line or CLI flag; bare invocation of `literal_srs_smoke.py`
    and `compact_typed_srs_smoke.py` from the extracted frozen tree exits 2
    (argparse: required arguments missing), reproduced at this seat — the
    route's "regeneration commands" clause has only script names behind it.
    (3) The adopted keeper hard-codes
    `PIN = "a03277ade1b38b89edc7461f06bce916bc1067aa"` (frozen line 15) and
    its `hard_checks` exit list gates counts, hashes, once-only inclusion,
    static errors, nondeterminism, and the three mutation teeth —
    `reproducibility_findings` never enters it, so a regressed current
    repair cannot fail it.
  - Fresh re-runs (my own scratch, printed output judged):
    `harness/lot_d/repair_fidelity.py` → rc 0, GREEN, printing
    `provenance_resolves_from_frozen_bytes: false`,
    `keeper_checks_current_repair_pin: false`, keeper embedded pin
    `a03277…`, wrapper path resolves, all replacement citations/files
    resolve, compact 223 / counter 91 counts and hashes pass; `--tamper` →
    rc 1 printing `RED: compact rule 0 token tamper rejected by embedded
    SHA-256` (a checked quantity perturbed, per the 148.3 audit note's
    demand). Harness structure verified: stdlib-only imports, subprocess
    calls are `git show`/`git cat-file`/`git rev-parse` only (no author code
    executed), ten positive fidelity predicates gate GREEN, the two negative
    findings print as labeled FINDING/SCOPE data.
  - The favorable-to-author grants corroborated: the regenerated rule
    families match the committed files byte-for-byte (SHA-256
    `307ad213…` counter, `54515511…` compact, recomputed at this seat
    against `git show d89c1ec9:` streams); EXECUTE's author-run artifacts
    carry wrapper rc 0 and keeper rc 0 with the printed inventories the
    report quotes.
  - Dependency check re-verified live at this seat: the path-scoped scan of
    the extracted frozen subject tree yields exactly
    {L34, L260, L261, L528, L568}; live parent ledger rows read
    L34=1, L260=2, L261=2, L528=open, L568=0 — identical to the report's
    (e) section; none is a premise of path resolution, SHA-256 provenance,
    citation fidelity, or rerun behavior, so the target/terminology
    treatment of the open/tier-0 rows is per canon.
  - Report-killer hunt: every claimed attack is exhibited and reproduces
    fresh (PDF absence, bare rc 2, keeper pin/gate, harness legs); no leg
    passes regardless of the claim — the disjoint leg's ten-predicate gate
    plus tamper tooth give it real failing inputs, and the verdict's
    negative facts were re-verified directly from frozen bytes rather than
    trusted to any leg's exit code.
- **Notes (no correction executed):**
  - `memory/state.md`'s reworded standing rules ("every run", the
    generalized seed-integrity line) drop some exact command text the
    previous version carried; nothing stated is false and the isolation
    facts re-confirmed at this seat, but the next PREPARE should keep the
    order-of-acts rule's substance intact.
  - `tmp/execute/author_runs/*.rc` for the four generators record the
    bare-invocation failures (rc 2, the attack evidence); the passing
    reconstructed runs live in the `*_verdict_fresh.json` outputs. The
    report's Harness index disambiguates ("charitably reconstructed…
    the frozen prose does not itself supply these arguments"), so no
    reader-facing claim is wrong; noted against artifact-naming confusion.
  - The report's corroborating sentence that the PDF is also absent at the
    old scratch path in the separate main working tree was not reproduced
    at this seat (non-load-bearing; the pin-absence legs were).
  - The Independence section again writes empty metadata listings as `[]`
    where this seat's CLI prints an empty CSV table; substance (0 total,
    zero UUIDs, empty subscription table) re-confirmed at this seat.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash again: the claim-bearing corpus surface outside the node tree and
  memory is untouched — the sealed verifier wrote only its own report,
  harness, memory, and plan, all under the node tree and excluded from
  this hash; their post-audit integrity is the commissioner's to grade).
  Run at the AUDIT seat after all audit writes; the entry-append step
  omitted this block from the ledger text, repaired at COMMIT with the
  token re-run and matched before the commit (same command, same output).
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 148.5

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T05:31:12Z
- **Label:** 148.5
- **Central product:** the lot (e) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — the six Lot 5
  sections, lot verdict `refuted-as-stated` with 14 per-result verdict
  lines, the preserved disjoint harness under `harness/lot_e/`, and the
  completion radio (UUID `75B2802C`) plus the C4-counterexample addendum
  radio (UUID `61591BC7`).
- **Verdict: REFUTED** — the report's strongest attack does not survive this
  seat's re-derivation, and two of its filed grounds must be corrected.
  Grounds, each re-derived fresh in `tmp/audit/`, never from the record's
  self-assessment:
  - **The C4 one-bit-cylinder counterexample attacks a misreading.** The
    frozen C4 paragraph frames the driver's appended terminal depth-1 block
    explicitly as "(two further parity entries)" and prices it "exactly one
    more" bit than the law's single terminal parity entry — parity-prefix
    semantics, exactly the prefix-cylinder MASTER law of L647 (the page's
    sole L-id dependency, tier 1 live, whose row defines block words as
    "d_j >= 1 odd steps then g_j >= 1 even steps" with one class per prefix
    mod `2^{N_j}`). At this seat the Terras parity check over the shortcut
    map T verified: the 8-entry augmented word `ooeooeoe` for reset word
    `[0]` is followed by seed 123 (and by every member of 123 mod `2^8` up
    to `2^14`, zero violations) — one class mod `2^8`, sharp (splits into
    exactly {123, 379} at `2^9`); the law's 7-entry word is one class mod
    `2^7` ({123}) with exactly two lifts ({123, 251}) mod `2^8`. Every
    count in the frozen sentence "one class at `2^(3K+2R+4)`, exactly two
    at `2^(3K+2R+5)`" is TRUE as written. EXECUTE's object — terminal gap
    exactly one, a 9-entry condition — is a different, finer object the
    page never claims (its own exact enumeration {379 mod 2^9} is correct
    arithmetic about that other object; seed 123's exact third block (1,2)
    is consistent with FOLLOWING the prefix word (1,1)). The report's
    weakest step 3, strongest-attack lead, checklist items 11/13 clauses,
    C4 verdict-line primary ground, lot-verdict lead ground, memory docket
    text, harness README interpretation, and the priority-6 addendum radio
    `61591BC7` all carry this unsound attack.
  - **The R3 ground overstates "unproved" and owes a dual reading.** R3 is
    verified dangling (exactly one occurrence in the whole frozen route
    tree, no definition — a real citation defect at the pin). But the
    frozen page itself proves the eventually-constant-code kill on-page,
    at the fixed-point corollary block (frozen lines 494–499: letter-1
    fixed point 1, letter-2 fixed point −5 < 0, "the constant-pattern case
    of Theorem B in one line"), and B″'s exhibit recovers the −5 fixed
    point. Per the report's own lot (c) precedent (L241/W2i), the strict
    citation failure is filed WITH the redundant-on-page-content dual
    reading beside it, never as a bare "points to no defined result".
  - **What survives this audit pass, re-verified fresh:** the F1′ mod-27
    attack (exact transitions `(0,47)→(0,53)` with 53 ≡ 26 mod 27 and
    `(1,5)→(0,17)` with 17 mod 27, both ≡ 8 mod 9; forced-lift law
    {19, 1} mod 27 re-derived by hand; the report's scoping "as an
    unqualified 3-adic restriction claim" is honest labeling of an
    ambiguous frozen consequence sentence); the F4 out-of-domain-witness
    attack (L = 1 + 3^(r+2)u ≡ 1 mod 9 for r ≥ 0; 2^m ≡ 1 mod 9 iff 6|m,
    so consecutive powers of two cannot both inhabit the domain — the
    frozen one-line proof fails for the theorem's stated domain); the
    clause-blind evidence finding (frozen driver `main()` hard-codes
    `status: "PASS"` over C3/C1-C2/D/E/bounded-reset only — no F or G
    clause enters the result or the printed line); the stale committed
    JSON finding (six absolute `main.collatz.g2p.gap_a` worktree paths
    counted in the committed bytes); the R3-dangling fact itself; and the
    dependency check (sole L-id L647; pinned and live `math/lemmas.md`
    byte-identical SHA-256 `8cec4806…`; L647 proved tier 1). The harness
    re-ran fresh: normal leg GREEN rc 0 with the exact printed line,
    `--tamper-f2` RED rc 1 naming the checked cell. The LOT-level verdict
    word `refuted-as-stated` therefore stands on the F1′/F4/evidence
    grounds after correction; C4's per-result line stands only at the
    strict-citation reading with the dual filed.
  - Contract check otherwise clean: all six Lot 5 sections present, 18
    checklist items with explicit verdicts, three weakest steps, exactly
    one lot-5 verdict word spelled in full, 14 per-result lines,
    Independence and Harness index updated, no PENDING remnants; the
    completion radio `75B2802C` names lot (a) first with the conservative
    139/140 ruling and does NOT itself carry the unsound cylinder claim
    (only the addendum `61591BC7` does).

### Correction extension (label-level, this seat's pen)

- **Defect 1:** report.md's Lot 5 weakest step 3, strongest-attack lead,
  checklist item 11 clause, checklist item 13 final sentence, lot-verdict
  lead ground, and C4 per-result grounds all asserted the C4
  one-bit-cylinder counterexample (augmented `[0]` code needs `2^9`, not
  the filed `2^8`; seed 123 fails its appended `(1,1)` block).  The frozen
  page's own "(two further parity entries)" wording and L647's
  prefix-cylinder law contradict the reading: the 8-entry prefix word is
  one class mod `2^8`, seed 123 follows it, and both frozen sharpness
  counts verify.  **Correction:** all six report sites rewritten to what
  the evidence supports, each with an explicit `[Corrected at 148.5
  AUDIT: …]` bracket; the C4 per-result line now stands strictly on the
  unresolvable `R3` citation WITH the on-page-redundancy dual reading
  (frozen lines 494–499) filed beside it, per the lot (c) L241 precedent;
  the lot verdict paragraph re-leads with F1′/F4.  `harness/lot_e/README.md`
  gained a corrected-interpretation paragraph (the leg's assertion lines
  are true statements about the exact-gap object and remain unchanged);
  `memory/docket.md`'s lot (e) paragraph rewritten to match.
- **Defect 2:** the priority-6 addendum radio `61591BC7` carried the
  unsound counterexample to the commissioning parent.  **Correction:**
  correction radio `B7622D70` sent to the commissioning parent at
  priority 6, naming the withdrawn addendum, the verified frozen counts,
  and the unchanged lot verdict word with its surviving grounds.
- The lot-level verdict word (`refuted-as-stated`) and the other 13
  per-result lines are unchanged: F1′, F4, the evidence-gate findings,
  and the dependency check were re-verified fresh at this seat and
  survive; the 11 refutation-failed lines were not contradicted by any
  audit re-run.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash again: the claim-bearing corpus surface outside the node tree and
  memory is untouched — the sealed verifier wrote only its own report,
  harness, memory, and plan, all under the node tree and excluded from
  this hash; their post-audit integrity is the commissioner's to grade).
  Run after all audit writes, corrections included.
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
