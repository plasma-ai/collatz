---
name: audits
desc: The audit ledger — one verdict entry per iteration's central product.
tags: [audit]
sources: []
created: 2026-07-31T03:11:53Z
updated: 2026-07-31T03:52:25Z
---

# audits

***

## 80.1

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: `date -u` → 2026-07-31T03:11:53Z.
- Label: 80.1.
- Central product: none of record — the iteration ran the parked isolation
  breach hold per plan `2026-07-31T03:03:26.341Z-80.1-breach_hold_forensics.md`
  (uncommitted foreign residue in `scripts/test.sh`; breach radioed to the
  commissioning parent as `970D57C5`, priority 9). No lot was read, no harness
  authored, no verdict-bearing report exists yet; the report contract is not in
  scope this iteration.
- Verdict: NO-OP — a parked stop yields no claim of record to refute; the
  iteration instead delivered breach forensics and record hygiene, which this
  audit re-derived fresh from disk rather than from the record's
  self-assessment: (1) EXECUTE record stamp `80.1` confirmed fresh; (2) the
  forensic page's fenced diff is byte-identical to a fresh `git diff` (cmp
  clean); (3) both blob identities reproduce (`a74f91a3…` committed 245 B,
  `9faa1797…` working 912 B); (4) the page's RECHECK block, extracted from the
  committed page bytes and executed verbatim, printed `BREACH PRESENT`, and
  substituted-input runs exercised its other branches — committed bytes →
  `BREACH CLEARED`, other foreign bytes → `BREACH CHANGED` exit 3 — so the leg
  discriminates and cannot pass vacuously; (5) `wiki lint --path=<node>/memory`
  fresh run printed `No issues found.`, exit 0; (6) `git status --porcelain`
  shows only node-seed paths plus the untouched foreign `scripts/test.sh` edit
  — no `math/`, `wiki/`, `helm/` writes; (7) subscription table empty and inbox
  0 total, re-read this step. Plan fences held; done-conditions met on disk.
  The breach itself remains open by design, awaiting the commissioner.
- Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-input blob hash, read from the command's printed output), produced by
  the exact command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6`
  (the session export). The token hashes empty input: the corpus surface
  carries no tracked diff and no untracked files outside the excluded node
  tree — the foreign `scripts/test.sh` edit lives inside the node tree, under
  `${NODE_DIR%/*}`, hence outside this hash by construction.

## 80.2

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: `date -u` → 2026-07-31T03:52:25Z.
- Label: 80.2.
- Central product: the Lot 1 (`parity_transfer_law`) verdict-bearing report at
  `memory/report.md` (header block, Independence, Harness index, six mandated
  Lot 1 sections, verdict `refutation-failed`) with the independent harness at
  `harness/lot1_parity_transfer/`.
- Verdict: SURVIVED — not refuted by this pass. What this audit re-derived
  fresh from disk, never from the record's self-assessment: (1) EXECUTE record
  stamp `80.2` fresh; (2) contract completeness read clause-by-clause against
  `wiki/nodes/verify.md` — header block echoes the frozen-artifact block; all
  8 canonical modes and all 8 named patterns carry per-item verdicts with
  not-applicable filed as verdicts; the two pointed-elsewhere disciplines are
  filed where they bite (the own-clause discipline names a real author-gate
  coverage gap: no red-capable nonclosure witness at the pin — a finding the
  report carries honestly with the keeper-leg recommendation); three weakest
  steps re-derived; strongest attack exhibited with explicit state witnesses;
  (e) filed with the live command and log preserved; (3) verdict-word count:
  `refutation-failed` exactly once, `refuted-as-stated` zero; (4) fresh
  harness rerun in `tmp/audit/harness_rerun.log` via the exact README command
  (fresh venv) printed the exact claimed counts — 2,040 transitions, 2,040
  twins, 160 normalized + 256 fixed keys, 20,184 odd-representative attacks,
  160-row carrier at digest `b62e948f…e6989f`, 160+170 lift-uniqueness, both
  nonclosure witness pairs with next residues 10/14 and 5/13 mod 16, matching
  the report byte-for-value — and BOTH mutations exited 1 with the named
  failures (parity flip at word `(1,1,1)`; 159-row census), aggregate exit 0;
  (5) fresh author-gate rerun from a fresh `git archive` pin extraction in
  `tmp/audit/` printed exactly the four documented lines, exit 0; (6) the
  hand instance `(A,P',e)=(4,9,2)` re-derived analytically at this seat:
  `j=0` (9≡1 mod 4), `ĵ=4` (mod 8), `b=1`, `η=1` — agrees with the report;
  (7) the frozen page's L-mentions ({L146,L147,L260,L261,L34,L683,L528}) match
  the report's (e) enumeration exactly; live tiers re-read from
  `git show main.collatz.g2p:math/lemmas.md`: L34/1, L146/1, L147/1, L260/2,
  L261/2, L683/1, all proved, L528 open as the non-premise target — no
  load-bearing citation below tier 1; (8) report-killer hunt: the claimed
  attacks are exhibited (witness states re-computed by the harness from the
  words via the direct recurrence, `require`d against pinned exact values),
  and no leg passes vacuously (every leg names a red input; two exercised
  fresh); (9) `verify.py` static check: stdlib only, no floats, fixed seed on
  the command line; (10) `wiki lint --path memory` fresh: `No issues found.`;
  (11) fences: `git status --porcelain` shows only node-scope paths — no
  `math/`, `wiki/`, `helm/` writes; subscription table empty; inbox seal held
  — sole arrival UUID `143BA9B4` (parent, priority 7, subject
  `Re: breach resolved - proceeding`, not KILL/STOP) logged unopened in the
  report's Independence section. Plan fences held; done-conditions met on
  disk. SURVIVED means "not refuted by this pass", never "verified"; the
  tier action belongs to the commissioning chain.
- Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-input blob hash, read from the command's printed output), produced by
  the exact command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6`
  (the session export). The token hashes empty input: the corpus surface
  carries no tracked diff and no untracked files outside the excluded node
  tree — this iteration's products (`memory/report.md`,
  `harness/lot1_parity_transfer/`, the plan) all live under `${NODE_DIR%/*}`,
  hence outside this hash by construction; their post-audit integrity is the
  commissioner's to grade, per the step charter.

## 80.3

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: `date -u` → 2026-07-31T04:31:46Z.
- Label: 80.3.
- Central product: the Lot 2 (`all_odd_archimedean_budget` (M1)) and Lot 3
  (same page, (M2)) verdict-bearing report sections at `memory/report.md`
  (six mandated H2 sections each; lot 2 verdict `refuted-as-stated`, lot 3
  verdict `refutation-failed`) with the independent harnesses at
  `harness/lot2_m1_carrier_census/` and `harness/lot3_m2_margin_bound/`.
- Verdict: SURVIVED — not refuted by this pass. What this audit re-derived
  fresh from disk, never from the record's self-assessment: (1) EXECUTE
  record stamp `80.3` fresh; tracked state shows only node-scope paths —
  fences held, no `math/`/`wiki/`/`helm/` writes. (2) Contract completeness
  read clause-by-clause against `wiki/nodes/verify.md`: all six mandated H2
  sections exist per lot; all 8 canonical modes and all 8 named patterns
  carry per-item verdicts with not-applicable filed as verdicts; the two
  pointed-elsewhere disciplines filed where they bite (the own-clause
  discipline names the real M1 gap: no red-capable leg for the consequence
  sentences at the pin); header block extended with the budget-lead paths;
  Independence carries the iteration-3 isolation results and the sole inbox
  UUID `143BA9B4` (unopened); Harness index names both new paths with exact
  rerun commands. Verdict-token scan: exactly one full-word verdict per lot
  (lines 407/602/802), none abbreviated. (3) Fresh re-runs at this seat from
  the preserved harnesses via their stated commands, output judged live
  (`tmp/audit/80_3/lot2_rerun.log`, `tmp/audit/80_3/lot3_rerun.log`): lot 2
  exit 0 — 64 phase-resolved cells from true recurrence witnesses, 128 true
  transitions, all four `[2,2,2,2]` blocks verbatim against the frozen table,
  offspring `{0:8,1:16,2:8}` mean 1, admissions 16/16, and 2/2 seeded census
  mutations red with named failing inputs (`(1,0,1)` flip; phase-resolved
  `(1,2,1,d'=2)`); lot 3 exit 0 — certified rational brackets for `log2 3`
  and `p*`, 24 true all-odd H-bookkeeping checks, 65,532 words × anchor grid
  = 10,252,938 supercritical endpoint instances with no violation, and 2/2
  mutations red (`(m0+2)→(m0+1)` fails on the actual all-odd segment at
  `(D,H,C,d,b)=(14,22,4483901,2,4691627)`: `3^5 ≤ 2^8`; dropped endpoint
  shift fails the true H-ledger `24 ≠ 25`). (4) Hand-derivations at this
  seat: the M2 margin chain re-derived symbolically — both sources of the
  `+2` confirmed (`d_n−d_0 ≥ −1` endpoint drop; strict unit floor interval
  `x_0 < m_0+1`), and the integer equivalence `density bound ⇔
  3^S > 2^{S+n−m0−2}` verified algebraically, so the harness's no-float
  discipline is genuine (Decimal is render-only; all logical comparisons are
  Fraction/int — read in `verify.py`); mutation-witness arithmetic checked by
  hand (`3^5=243 > 2^7=128`; `243 < 2^8=256`). (5) Lot 2's decisive verdict
  audited at its hinge: the checklist's consequence-sentence rule exists
  verbatim in `wiki/nodes/verify.md` ("every 'hence X' / 'so no Y' … auditable
  and refutable on its own") and "probabilistic or averaging heuristics
  presented as proofs" is a canonical banned mode; the frozen (M1) clause's
  sentences ("This is why no bounded-horizon forcing lemma can exist and
  equally why survival is not sustainable"; "so it cannot supply the
  deep-letter bias") are consequence sentences inside a candidate-proof
  clause; the countermodel is executable code, not prose — the survival
  two-cycle `(2,0,9)↔(2,2,9)` was hand-checked at this seat against the
  frozen table ("both" cells, mod-4 phase updates `0+2≡2`, `2+2≡0`) and the
  extinction completion's per-edge dead-cell routing is `require`d in
  `verify.py` (dead cells exist for every required depth/parity — checked by
  hand against the table). The verdict paragraph honestly scopes the split:
  census, mean-one arithmetic, and 16/16 symmetry survived; the entailment
  sentences fell. (6) (e): the dependency log
  (`tmp/execute/dependency_check_lots2_3.log`) reads live via the sanctioned
  `git show main.collatz.g2p:math/lemmas.md`, every named row pin-equal with
  hashes; L34/L582/L683 independently re-read live at this seat (all
  proved/tier 1), L260/L261 tier 2, L325 tier 1, L545 tier 0 not consumed,
  L528 open target only; no stale rows, no load-bearing tier-0, no citation
  cycle (lot 1 verified before lots 2–3); no dual reading needed — the
  in-flight (H) correction is fenced context. (7) Report-killer hunt: every
  harness leg names a red input and 4/4 mutations were demonstrated red in
  THIS seat's reruns; the claimed lot-2 attack is exhibited executably, and
  the lot-3 adversarial search is red-capable (the mutated constant fails
  inside the same code path). (8) Independence/fences at this seat:
  subscription table empty; inbox still the single unopened UUID `143BA9B4`;
  memory lint `No issues found.`. SURVIVED means "not refuted by this pass",
  never "verified"; the tier action on lot 2's finding belongs to the
  commissioning chain.
- Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-input blob hash, read from the command's printed output), produced by
  the exact command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6`.
  The token hashes empty input: the corpus surface carries no tracked diff and
  no untracked files outside the excluded node tree — this iteration's
  products (report sections, both harnesses, the plan) all live under
  `${NODE_DIR%/*}`, hence outside this hash by construction; their post-audit
  integrity is the commissioner's to grade, per the step charter.

## 80.4

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: `date -u` → 2026-07-31T05:09:20Z.
- Label: 80.4.
- Central product: the Lot 4 (`shift_coordinate_constant2_kill` §§1–3, R3)
  verdict-bearing report sections at `memory/report.md` (six mandated H2
  sections; verdict `refuted-as-stated` on the frozen §3 twin-coordinate
  identity with the plus-lane core honestly scoped as survived) with the
  independent harness at `harness/lot4_r3_constant2_kill/` — completing the
  four-lot docket.
- Verdict: SURVIVED — not refuted by this pass. What this audit re-derived
  fresh from disk, never from the record's self-assessment: (1) EXECUTE
  record stamp `80.4` fresh; tracked state shows only node-scope paths —
  fences held, no `math/`/`wiki/`/`helm/` writes. (2) Frozen-text fidelity
  read at this seat from `git show 2d1cc5fb…:<page>`: §§1–3 read in full;
  the restatement is faithful (U0–U3, C1–C3, theorem steps (i)–(v), the
  machine-leg counts correctly attributed to detached "4.11 chain records"
  absent from the frozen tree); the §3 "Twin" bullet verbatim displays
  `A^- = 3^d b^- - 1 = 3^d(P_N - b_N) - 1` "giving `u^- ≡ -u - 2/P_{N+1}`"
  inside the lot's fenced sections — the report quotes it exactly.
  (3) The strongest attack re-derived analytically at this seat:
  `3^d b^- − 1 = 3^d P_N − (3^d b_N + 1) = P_{N+1} − A_N`, so
  `u^- = −A^-/P_{N+1} = −1 − u`; the displayed RHS differs by
  `(2−P_{N+1})/P_{N+1}`, an odd 2-adic unit, so the two sides differ
  already modulo 2 — no 2-power congruence reading saves the display; the
  witness `(P_N,b)=(3,1)` gives `u=−4/9`, `u^-=−5/9` vs page `2/9`,
  hand-checked. The disclaimer analysis is sound: the bullet's "no twin
  claim is made" disclaims a twin theorem, not the identity "stated
  precisely as" immediately before it; the consequence-sentence rule the
  verdict rides exists verbatim in `wiki/nodes/verify.md` (line 277), the
  same standard that felled lot 2 (audited SURVIVED at 80.3). (4) Fresh
  harness rerun at this seat via the exact README command
  (`tmp/audit/80_4/lot4_rerun.log`): aggregate exit 0 printing byte-matching
  counts — 8,188 true-prefix states, 16,376 exact Fraction hops, 4,062 odd
  sources, forced-depth-2 max run 12 with 0 cap-64 survivors; 18,432 reverse
  pairs, 2,696,328 even residues with 49,140 sustaining, 2,359,296 capital
  states, 9 traveling fixed points; 19,682 rational-tail states in 25
  cycles, 129 integer-tail witnesses; the twin mismatch reproduced on all
  8,188 states — and 3/3 mutations red with the named inputs
  (`renewal-plus` at word `(1,1)`, d'=1: −4/27 ≠ −2/27, hand-verified;
  `offset-m-plus-two` at `(M,s,u)=(0,2,8 mod 128)`;
  `group-exponent-minus-one` at v=2: 8^0=1≠−1). (5) The twin leg is
  three-way `require`-gated in `verify.py` (internal `−1−u` consistency,
  inequality with the page RHS, mod-2 disagreement) — red-capable in both
  directions, not a print-only leg; `verify.py` greps clean of floats and
  math imports. (6) Fresh author-gate rerun from a fresh `git archive`
  extraction (`tmp/audit/80_4/gate/`, 90s bound) exit 0 printing exactly
  the documented U/C1/C2/C3/T lines plus the F/G lines the report correctly
  fences to §§4–5; the committed gate contains zero twin legs (grep count
  0), confirming the own-clause coverage finding. (7) Hand-derivations of
  the weakest steps at this seat: the U1/U3 shift-renewal algebra
  (`(A+jP)/2^e = −Ps`, range bound `A < P`), the C1 geometric sum
  (ratio 8/9 → `8·3^{−M}`), the digit-automaton recurrence
  (`c' ↦ (c'+a·3^v)/8`, coset `c'⟨8⟩`), the lower-half bound
  (`D ≤ 3(8^p−1)/7 < (8^p−1)/2`), and the lifting-the-exponent cube
  induction for `8^{3^{v−2}} ≡ −1 (mod 3^v)` all re-derived and correct.
  (8) (e): the seven L-rows cited in frozen lines 1–236 enumerated
  independently by grep — exactly {L34, L146, L147, L260, L261, L528,
  L545}, matching the report; live tiers re-read at this seat from
  `git show main.collatz.g2p:math/lemmas.md` splitting columns from the
  right (L146/L147 statements contain literal pipes): L34/1, L146/1,
  L147/1 proved, L260/2, L261/2 proved, L528 open/no tier, L545 proved/0
  not consumed; pin-live byte equality spot-checked on 4 rows via
  hash-object — all equal; no dual reading needed. (9) Report mechanics:
  six mandated H2s present (lines 861–1146); verdict tokens exactly one
  per lot at lines 459/654/854/1139, spelled in full; header block carries
  the lot 4 frozen files; Independence carries all four PREPARE isolation
  results and the sole unopened inbox UUID `143BA9B4`; Harness index names
  the lot 4 path with the exact rerun command; no absolute paths;
  `wiki lint --path=memory` fresh: `No issues found.`; subscription table
  re-checked empty at this seat. (10) Report-killer hunt: the claimed
  attack is exhibited executably and hand-verified, every harness leg
  names a red input, and all four mutation/gate discriminations were
  demonstrated in THIS seat's fresh reruns — no leg passes vacuously.
  `state.md` honestly records the split result. SURVIVED means "not
  refuted by this pass", never "verified"; adoption and any tier action on
  the lot 4 finding belong to the commissioning chain.
- Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-input blob hash, read from the command's printed output), produced by
  the exact command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6`
  (exported in the audit shell). The token hashes empty input: the corpus
  surface carries no tracked diff and no untracked files outside the excluded
  node tree — this iteration's products (the lot 4 report sections, the
  harness, the plan) all live under `${NODE_DIR%/*}`, hence outside this hash
  by construction; their post-audit integrity is the commissioner's to grade,
  per the step charter.
