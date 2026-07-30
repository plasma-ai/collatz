---
name: audits
desc: |
  The node's audit ledger: one entry per iteration from the attached
  AUDIT seat, each with model stamp, timestamp, iteration label, central
  product, verdict, and the audited-state fingerprint.
created: 2026-07-29T11:38:41Z
updated: 2026-07-29T11:38:41Z
---

# audits

## 7.1 — 2026-07-29T11:38:02Z — claude-fable-5 (attached AUDIT seat)

- **Central product**: the draft verification report
  `memory/report.md` (marked `DRAFT — not yet filed`) with Header,
  Independence, and the complete L195 section (a)–(e) carrying the
  provisional per-claim verdict `refuted-as-stated`; plus the runnable
  harness under `memory/harness/` (keeper `verify_l195.py`, README with
  extraction/venv/rerun instructions, frozen outputs for three author
  reruns, legs A–D, and the L200 singleton stretch probe).
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each from my
  own fresh artifacts under `tmp/audit/`:
  - Author L195 evidence re-run fresh from `tmp/pin_tree/` printed
    `ALL CHECKS PASS (12 checks)` with the 371/192 counts
    (`tmp/audit/author_L195_rerun.txt`).
  - Keeper harness re-run fresh (`--leg all`) printed all four legs green
    with named WOULD_FAIL_IF conditions and the refutation witness
    (`tmp/audit/keeper_l195_rerun.txt`).
  - The load-bearing witness re-derived from committed bytes myself:
    `git show <pin>:.../L195_instrument_crosscheck/evidence/main.py`
    shows `if rng.random() < 0.5: x0 += 1` inside the 400-attempt loop
    whose corpus count (371), reach (2^201/64), and MATCH-EXACT agreement
    are checker-asserted claim content — the float decides corpus
    membership, so the pinned statement clause "floats appear nowhere on
    a claim-bearing path" is falsified as stated. The same committed loop
    skips on `1 in orbit(x0, k)`, confirming Leg D's overbroad-rationale
    finding (13 of 29 skips end at 2 with all endpoint reads defined).
  - Report contract spot-check for the filed section: mandated skeleton
    headings exact; L195 (a)–(e) all present; all 16 checklist items
    carry per-item verdicts; ≤3 weakest steps re-derived; strongest
    attack exhibited (witness line + committed bytes), not asserted;
    (e) filed with the dual reading against the live-ledger read
    (L167 `proved`, tier 1); verdict word spelled in full.
  - Report-killer hunt: the claimed attack is exhibited (verified in
    committed bytes independently); no tautological leg found — Leg C
    fails loudly if the float signature vanishes (signature pinned to
    `[(258, "0.5")]`), Leg A carries the o+1 negative control.
  - Fences: `git status` shows writes only under the node seed; radio
    `sent` empty, subscription table empty, inbox 0 total; no merges;
    no pushes.
- **Notes for the next PLAN** (no repair owed — observations, not
  defects): (1) `NODE.md` carries the commissioner's uncommitted
  operator-repair edit (the Escalation term section) and
  `scripts/test.sh` now holds the node's gate battery — both node-seed
  surfaces, COMMIT's to carry. (2) The author reruns used `--quick`; the
  pinned evidence pages state quick = full and the printed battery
  counts confirm it — no gap, but the final report should name that
  equivalence when it cites the reruns. (3) The provisional
  `refuted-as-stated` rests on reading the corpus-selection path as
  claim-bearing; the report argues this explicitly and honestly records
  that the instrument's core agreement survived the disjoint leg — the
  commissioner grades the reading; iteration 2's filing should keep both
  statements adjacent, and could strengthen (d) by one sentence
  preempting the narrow reading ("the clause's own sentence scopes the
  whole evidence calculus, and the corpus identity is checker-asserted
  content"). (4) The L200 singleton probe is a preserved candidate only;
  its confrontation with L200's consequence sentences (the k0 > B strict
  inequality vs the k0 = B = 2t family, and what "L7-style family"
  requires beyond singleton scale-intersection) is iteration 2's
  mathematics.
- Fingerprint (after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  claim-bearing surface outside the node tree is untouched), produced by
  exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots`.

## 7.2 — 2026-07-29T11:59:59Z — claude-fable-5 (attached AUDIT seat)

- Model stamp: claude-fable-5 (Fable 5), attached AUDIT seat.
- Iteration label: `7.2`.
- Central product: none of record — a parked isolation-breach hold. PREPARE
  filed the moved-merge-base breach fail-loud (recorded baseline
  `5a653c701af5d55cf8c7e46b001febf8b2d43c72` vs current
  `9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`; cause: parent merged this
  node's own init commit; radioed `DC55338E`, priority 9, 0 replies at every
  check this iteration). The plan suspended all docket mathematics; EXECUTE
  delivered the honest-idle forensics only.
- Verdict: **NO-OP** — no mathematical claim of record to refute or bless;
  the iteration delivered the stop's forensics instead: the runnable keeper
  candidate `memory/harness/check_isolation.sh`, its frozen printout
  `memory/harness/output/check_isolation_7.2.txt`, the Independence-only
  hold record in `memory/report.md`, and clean memory-wiki gates.
- Audit evidence (all re-run fresh this seat, judged by printed output):
  (1) `sh -n` exit 0; a fresh run printed the four BLIND PASS lines,
  `BASE MOVED` with both cause probes (`9e55073` YES / `8cbc883` NO),
  the DC55338E adjudication line, and true exit 0 — matching the frozen
  printout byte-for-byte except that file's appended `EXIT_CODE: 0` capture
  line. (2) Sensitivity probe: with a transient untracked canary file
  outside the node tree the script printed `BLIND STATUS/NO-MERGE: FAIL`
  and exited 1 — the harness is falsifiable, not a rubber stamp; canary
  removed before fingerprinting. (3) Fence containment: the report diff is
  a single +22-line hunk inside `## Independence` (old `## L195` at 64 →
  new 86, exactly +22); the added text matches command output with no
  overstatement. (4) `isolation_base.md` diff has no deletion lines — the
  iteration-1 baseline line is intact, and the script's sed parse matches
  only that line. (5) `wiki lint --path memory` fresh: `No issues found.`
  (6) `git status --porcelain` shows node-tree paths only; the wiki-gate
  repair (settings.json exclude patterns + index descriptions) is
  documented in the execute record and touches no verdict text. Execute
  record stamp `7.2` verified; inbox metadata empty at this seat (no
  KILL/STOP).
- Note for the record: the script's status check excludes the node seed —
  weaker than PREPARE's whole-tree check by design, and documented in the
  harness README; PREPARE's own post-commit whole-tree check remains the
  binding blind guard.
- Fingerprint (after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  claim-bearing surface outside the node tree is untouched), produced by
  exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots`.

## 7.3 — 2026-07-29T12:23:13Z — claude-fable-5 (attached AUDIT seat)

- Model stamp: claude-fable-5 (Fable 5), attached AUDIT seat.
- Iteration label: `7.3`.
- Central product: none of record — the second parked isolation-breach hold.
  The breach filed at 7.2 (recorded base
  `5a653c701af5d55cf8c7e46b001febf8b2d43c72` vs current
  `9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`, cause outward: parent merged
  this node's own init commit) persists unadjudicated; PREPARE sent
  follow-up `5523CAD5` (prio 9, threaded on `DC55338E`). The plan
  (`plans/2026-07-29T12:07:45.629Z-7.3-breach_hold_7_3.md`) suspended all
  docket mathematics; EXECUTE delivered hold artifacts only.
- Verdict: **NO-OP** — no mathematical claim of record to refute or bless.
  The iteration delivered: the 7.3 Independence hold subsection in
  `memory/report.md` (persistence facts, both outbound UUIDs, the sealed
  arrival logged, exact hold economics); the sanctioned live-ledger
  readiness snapshot in `memory/notes_l196_l200.md`; PREPARE's 7.3
  observation in `memory/isolation_base.md` plus frozen keeper output;
  exact-economics and gate scripts under `tmp/execute/`.
- Audit evidence (all re-run fresh this seat under `tmp/audit/`, judged by
  printed output): (1) execute record first-line stamp `7.3` verified.
  (2) Diff containment: `git diff HEAD` shows exactly one hunk in
  `report.md` (inside `## Independence`, before `## L195`) and one in
  `notes_l196_l200.md` (before `## L196`), zero `^-` deletion lines in all
  three memory files — pure appends; iteration-1 baseline line intact; no
  verdict words, no (a)–(e) changes. (3) Keeper fresh run
  (`tmp/audit/keeper_rerun_7.3.txt`): exit 0, four BLIND PASS lines,
  BASE MOVED with unchanged hashes. (4) Live ledger read independently
  (`git show main.collatz:math/lemmas.md`, right-edge fields): L167
  proved/1, L199 proved/1, L195/L196/L200 proved/0, standing column empty
  on all five — matches the snapshot exactly. (5) Economics: hand-check
  102.626725 = 112.3970 − (13.8149505 − 4.0446755); 3 further holds →
  61.1818735 ≥ 60, 4th → 47.366923 < 60 (so (A)-proceed by 7.7 on the
  conservative model); fresh script rerun exit 0
  (`tmp/audit/econ_rerun_7.3.txt`); falsifiability probe with
  `--expect-high-holds 4` exits 1 — the gate can fail. (6) `wiki lint
  --path memory` fresh: `No issues found.` (7) Inbox metadata at this
  seat: one unread arrival `C74AF749` (prio 8, commissioning parent, reply
  on the DC55338E breach thread, arrived mid-EXECUTE); subject is not
  KILL/STOP, so the verify seal held — logged by UUID, unread, unactioned,
  consistent with the execute record.
- Audit-seat correction of its own slip: a mis-placed anchor heading was
  briefly inserted mid-file in this ledger while landing this entry and
  reverted in the next write; the 7.1/7.2 entries are byte-identical to
  their committed form (verified by `git diff HEAD -- memory/audits.md`
  showing only this appended entry).
- Flag for the next PREPARE (the loop's first order of business, not this
  seat's to act on): `C74AF749` is the commissioning parent's reply on this
  node's own breach-adjudication thread — the very directive the hold waits
  on. The verify seal names KILL/STOP as its sole exception and this
  subject is not that; PREPARE's radio-first rule and the profile's
  breach-adjudication paragraph ("reset versus replacement is the
  commissioner's call") are where its handling is decided. The next PLAN
  should resolve that tension explicitly rather than let the hold and the
  waiting directive deadlock the docket against the budget line (7.7).
- Fingerprint (after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  claim-bearing surface outside the node tree is untouched), produced by
  exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots`.

## 7.4 — 2026-07-29T13:54:08Z — claude-fable-5 (attached AUDIT seat)

- Model stamp: claude-fable-5 (Fable 5), attached AUDIT seat.
- Iteration label: `7.4`.
- Central product: the FILED whole-batch verification report
  `memory/report.md` (no DRAFT marker) — Header, Independence, complete
  (a)–(e) sections for L195/L196/L200, and the Verdicts section (L195
  `refuted-as-stated`; L196 `refutation-failed` on content with the (e)
  batch-internal L195 leg failed; L200 `refuted-as-stated`), plus the
  keeper harness (`verify_l195.py`, `verify_l196.py`, `verify_l200.py`,
  README, frozen outputs) and the same-iteration verdict radio `B8C870D2`
  (prio 7, to `main.collatz`, visible in `fractal radio sent`).
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each from my
  own fresh artifacts under `tmp/audit/`:
  - Execute record first-line stamp `7.4` verified; no backstop-failure
    label on the last commit; `git status` shows node-seed paths only.
  - Contract clause-by-clause against `wiki/nodes/verify.md` read fresh:
    exactly the six mandated second-level headings (grep line numbers 10,
    47, 82, 222, 375, 557); `DRAFT` count 0; (a)–(e) present per claim;
    16 checklist verdicts per claim with not-applicable filed as verdicts;
    ≤3 weakest steps re-derived per claim; strongest attacks exhibited;
    verdict words spelled in full; batch ordering stated (L195 first, no
    cycles); harness path, rerun commands, disjointness sentences, and
    keeper adoption flags all named; Independence carries the four
    isolation facts (base movement recorded WITH adjudication directive
    C74AF749 — the honest state), the subscription check, and the three
    UUIDs (DC55338E, 5523CAD5, C74AF749).
  - L195 load-bearing witness re-derived from committed bytes myself:
    `git show <pin>:.../L195.../evidence/main.py` lines 255–262 show
    `if rng.random() < 0.5: x0 += 1` inside the 400-attempt corpus loop.
    Fresh keeper leg C rerun printed `LEG C: REFUTATION CONFIRMED`,
    the witness line, WOULD_FAIL_IF, exit 0
    (`tmp/audit/l195_legc_rerun_7.4.txt`).
  - L196 keeper rerun fresh at the README command printed
    `L196 BACKWARD-RECONSTRUCTION LEG PASS`, 96 exact rows at rates
    {1/1000, 1/3, 1/2, 5/7, 2/3, 999/1000} with period blocks to t=9000,
    the executed ANCHOR-letter negative control, disjointness
    (inverse-branch reconstruction, no forward T), exit 0
    (`tmp/audit/l196_rerun_7.4.txt`). The report's arbitrary-p/q
    floor-period realization derivation spot-checked by hand: fixed
    residue class of t mod lcm(2,q) gives an eventually stable floor
    phase (one-sided in the integral phase, e.g. ANCHOR's negative
    correction), k eventually affine with increment p·lcm(2,q)/q, k and
    t−k both divergent for 0<c<1 — sound.
  - L200 keeper rerun fresh at the README command printed the exhibit
    reproduction by affine composition (divergence exactly 31), the
    197-case piecewise family, the 3168-case nondegenerate (t,w) family,
    the corrupted-position-30 negative control, exit 0
    (`tmp/audit/l200_rerun_7.4.txt`). The family re-derived by hand at
    this seat independently: odd t (k=2t, o=(t+1)/2, D_x=1−t), even t
    (k=2t+1 from 8<3^2<16, o=t/2+1, D_x=2−t), (t,w) scale s=t+2w−2 and
    k=2s, endpoint-lift law 3^o·ℓ·2^4 — all agree. L199's pinned card
    itself says "at most ONE (sporadic, not class-forced) member per
    scale" and "the law kills CLASS-guaranteed realization only" — the
    report's confrontation quotes the pin faithfully, and the exhibited
    C_t is constructive (built around its known member x_t), so the
    counterexample to consequence sentences (i)/(ii) as pinned is real;
    the canon's own named pattern ("consequence sentences are claim
    surfaces") licenses exactly this attack. The report honestly records
    the k0>B budget law as untouched and names the narrower-reading
    defense in (d).
  - Dependency (e) checked against my own fresh sanctioned read
    (`git show main.collatz:math/lemmas.md`): L167 proved/1, L199
    proved/1, L195/L196/L200 proved/0, standing fields empty — matches
    the report; pinned cards' `depends_on` verified at the pin (L196:
    `[L195]`; L200: `[L199, L195]`) — the report's dual filings match.
  - Report-killer hunt: no claimed-but-unexhibited attack (all three
    decisive witnesses re-verified above); no tautological leg — every
    keeper prints executed negative controls and named WOULD_FAIL_IF
    inputs (L195: float signature vanishing; L196: mutated ANCHOR letter;
    L200: corrupted position-30 letter, second member in a scale block).
  - Fences: radio sent B8C870D2 matches the filed verdicts; subscriptions
    `[]`; inbox 0 unread at this seat; no merges (`git log --merges
    main.collatz..HEAD` empty at PREPARE); no writes outside the node
    seed.
- Note for the record (not a defect): the Independence section records the
  merge-base as moved-with-adjudicated-cause rather than "unmoved" — the
  honest command output under directive C74AF749; the commissioner grades
  that reading at grade time, as the contract intends.
- Fingerprint (after all writes): token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
  claim-bearing surface outside the node tree is untouched), produced by
  exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_wall_roots/.fractal/main.collatz.verify_wall_roots`.
