---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and
  the audited-state fingerprint appended after the wrap-up.
tags: []
sources: []
created: 2026-07-29T14:20:00Z
updated: 2026-07-29T14:20:00Z
---

# audits

## 3.1

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T14:21:38Z
- **Iteration:** 3.1
- **Record stamps:** all three records current (`3.1`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match the
  deployed step pins; ATTACK's served model verified by CONVERGE from the
  codex rollout (gpt-5.6-sol, matching its pin). No record failures.
- **Central claim audited:** R1, the bounded-recycling exclusion (proposed
  L579) — no divergent positive T-orbit has an infinite anchor tail with
  gaps ≤ G and mantissas ≤ M, for any G, M, fence-free; windowed form
  unconditional. Chosen because it is the iteration's lead finding and its
  least-passed claim: authored by RESOLVE itself, so unlike A2/N1 (two
  independent walks) it had zero non-author passes before this audit.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I re-derived the full assembly from the draft independently —
  the LTE sparsity lemma (v_3 of the differenced THEOREM U instances;
  ord(2 mod 3^k) = 2·3^{k−1}), the depth pinch and its strict-increase
  induction (d' > L3·d − G − log2 M > d above D_0; upper leg needs
  2^g ≤ 3^d, granted by d_N > G), the pigeonhole on |S|²·G hop types with
  correct window bookkeeping (P+1 hops, mantissas m_N..m_{N+P+1}), solution
  distinctness from strict depth increase (no value-distinctness needed —
  the windowed form is genuinely hypothesis-free), the v_3(μ) degenerate
  branch carried by the 3^{v_3(μ)+1} factor with 3^{v_3(μ)} ≤ M, and the
  exponential-vs-linear collision 2·3^{d_N−1} ≤ M·(L3^{P+1}(d_N +
  2·log2(M+1)) + G) — every step holds; the +G is slack. Fresh re-run of
  the evidence from a digest-verified copy (sha256 434b7b79…aa0d):
  printed `ALL RESOLVE CHECKS PASS`, exit 0, results JSON byte-identical
  to RESOLVE's stored run; printed stretch/threshold numbers match the
  record (P = 25/50/588, d* ≤ 17/28/261, longest stretches 3/3/9).
- **One defect found (wording, fixed at filing):** R1(v)'s prose gloss
  "the bank along a gap-bounded stretch through depth d must exceed
  const·√(d/G)" is derivable only under the reading "a stretch of length
  > ⌈B/2⌉²·G whose FIRST depth is d" (via d*(G,B) ≈ 0.42(B/2)²G); as
  glossed it could be misread as a reached-depth bound, which would be
  √(log d), not √d. The filed statement pins the first-depth reading.
- **Upstream chain state:** CONVERGE held all 15 attack claims (one split:
  LITERATURE transcription NOT VERIFIED, scout-routed) and added W1/W2/W3
  walls + N1/N2/N3; RESOLVE spot-checked CONVERGE (digest-verified re-run,
  byte-identical output), full-depth-verified the ground its finish stands
  on (18 checks incl. the root-charged 2^N−3/2^N−5 skeletons), and found
  no disagreement with any inherited verdict. RESOLUTION.md spot-checked
  by me per movement two: its §4 A2/N1 verdict re-confirmed by my fresh
  re-run above (same probe carries those checks; S7 legs green in the
  printed output).

### Fingerprint addendum (3.1)

- **Audited-state token:** `a34b6c593c3d2c1616d043c98153389190a51d84`
- **Command as run** (from the worktree root, `NODE_DIR` set to this node):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 3.2

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T17:19:36Z
- **Iteration:** 3.2
- **Record stamps:** all three records current (`3.2`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session). ATTACK's step row
  carries no model column (CONVERGE's finding); codex agent family
  confirmed via codex.err timestamps inside the ATTACK window — recorded
  step-row gap, not a record failure. No record failures.
- **Central claim audited:** R2, the bounded-bank consecutive-pd-pair
  exclusion with its H1 corollary
  `max(log2 m_n, log2 m_{n+1}) ≥ φ(Q_n) → ∞` (candidate proof,
  Conditional on the archimedean three-log import for `u ≠ 1`). Chosen
  because it is the iteration's lead finding, the object the front's next
  moves lean on (import-row mint, door narrative, crew re-aims), and the
  least-passed load-bearing claim: authored by RESOLVE itself — zero
  non-author passes before this audit.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I re-derived the full ten-step chain independently — R0's
  four-line witness argument (positional criterion both directions, the
  earliest-attainer contradiction, no anchor in `(r, e]`); the
  coefficient caps (my own arithmetic: `(5/3)(143.65δ + 90·log2 M + 170)
  = 239.42δ + 150·log2 M + 283.3 < 240δ + 150·log2 M + 284`); C1(i)'s
  identity from the pair ledger (`β − O^w·L3 = ε − ν`, `Λ = −ε·ln 2 ≠ 0`
  by `c' > 0` odd); the ε-bracket (`log2(1+y) ≤ y/ln 2`, `H ≤ E` from
  gap ≥ 1, `X > 2^{0.4t−1}` from tail-halving + L578(c),
  `1.4427·(3/5)·2 = 1.731 < 1.74`); the Matveev application's hypothesis
  discipline (`A_3 = max(ln max(a,b), 0.16)` majorizes both the height
  and `|ln α_3|`; `B = max(O^w, ν, 1)`; Λ ≠ 0 supplied by step 6); the
  `u = 1` slice on L328's measure with no import; the collision
  arithmetic (`0.4·(19/12) = 19/30`, certificate `2^19 < 3^12` checked:
  524288 < 531441); and the H1 corollary's TENDING consumption at
  L577(E) exactly, with the H2-overlap check (pairwise engine survives
  deleting H1 → shared-side credit; corollary degrades to
  infinitely-often at merely-unbounded Q). R1's numeric closure
  re-checked by hand: `2^39 = 549,755,813,888 > 41.2·9180² =
  3,472,022,880`, growth rates `2^{0.4} ≈ 1.31` vs `< 1.02` per unit t.
  Fresh re-run of the probe from a digest-verified copy (sha256
  893f175a…3a07): printed 12 PASS checks + 4 firing mutation controls,
  exit 0, work line matching the record (551,420 anchors, 76,196
  positive-clearance pd pairs, 29,662 R1-criterion windows at t ≥ 100,
  zero failures), JSON byte-identical to RESOLVE's stored run.
- **One defect found (precision, fixed at filing):** R2 step 10 defines
  `δ*(M)` as "the least δ ≥ 1 for which [the display]" and then infers
  impossibility "for δ_n ≥ δ*(M)" — the inference needs the display AT
  δ_n, which a least-crossing definition alone does not give. The repair
  is one remark: since `C_M > 10` always (Matveev's C is enormous), the
  RHS slope `≈ C_M/(δ·ln 2)` is already below the LHS slope `19/30` at
  the first crossing `δ* = Θ(C_M·ln C_M)` and decreasing, so the two
  sides cross once and the display holds for all `δ ≥ δ*`. The filed
  statement pins the definition as "the least δ beyond which the display
  holds for all larger δ" and carries the single-crossing remark.
- **Upstream chain state:** ATTACK's A1/A2/A3, B-b route-death, B-c/B-c2
  all HELD by two independent passes (CONVERGE V1–V9, RESOLVE W1–W2, zero
  disagreements); CONVERGE's own C1/C2/N1/N2 leg re-walked by RESOLVE at
  W2; A2b carries CONVERGE's added hypothesis (positive clearance at
  every intervening pd interval — 133,378 zero-clearance chains fail it,
  all 144,373 all-positive chains exact, reproduced by RESOLVE); A3-drop
  carries the significance downgrade (elementary Archimedean bound in
  ledger coordinates, never "a new mechanism"). Both must survive into
  the filings verbatim — checked below at the filing pass.

### Fingerprint addendum (3.2)

- **Audited-state token:** `1413b5cde273313d7bd49f310b8285555043a7b3`
- **Command as run** (from the worktree root, `NODE_DIR` set to this node):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 3.3

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T20:38:32Z
- **Iteration:** 3.3
- **Record stamps:** all three records current (`3.3`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session). ATTACK's activity row
  carries no served-model column (CONVERGE verified and radioed the
  instrumentation gap, BAAD2B63); codex layer corroborated by `.codex/`
  state mtimes inside the step window. No record failures.
- **Central claim audited:** R-1 + R-2, RESOLVE's own composition (the
  least-passed load-bearing object: zero non-author passes; the door
  repair and the next pose's re-aim lean on it): the cofactor law
  `gcd(m, m') | 2^g − 1` is vacuous at `g = 1` and both door-closure
  witness families sit entirely at `g = 1` (R-1); the refuting mechanism
  (gap-1, non-increasing bank) cannot persist as an infinite anchor tail
  on a divergent orbit — L579(iv) at `(G, M) = (1, m_N)` — so the door's
  remaining question is the EXIT price of the near-critical regime (R-2).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I walked both arguments independently — R-1 is two lines from
  THEOREM U (an odd common divisor of `m, m'` divides
  `m'·2^{d'+g} − 3^d·m = 2^g − 1`, which is 1 at `g = 1`), and R-2 is the
  exact instantiation of L579(iv), whose live ledger text I re-read this
  session and which states verbatim the needed exclusion (an infinite
  tail of gap-1 non-increasing-bank hops is an infinite anchor tail with
  `g_n ≤ 1`, `m_n ≤ m_N`); the steward's docket left (iv) standing by its
  own dual reading. Fresh re-run of `resolve_checks.py` from a
  digest-verified copy (sha256 32cf4152…a6af) in my own scratch
  (`tmp/review_3_3/`): printed RESULT GREEN with every count matching the
  record — 152,980 wild hops, cofactor identity 0 violations; 16,632
  gcd>1 hops all at `g ≥ 2`, zero at `g = 1`; mutation control fires
  16,632×; all five PROP-4 windows `g = 1`, coprime, bank bracket exact;
  the 8-window staircase banks strictly decreasing 366→355 bits; the
  seed-27 tie case (reset = carry = 1); the L579 asymptotic
  counterinventory (claimed `0.42·G` off by uniform ×3.97, `D_0`
  dominating).
- **One calibration bound (not a defect, carried into the filing):**
  L579(iv) yields exits infinitely often, never exit DENSITY —
  arbitrarily long finite near-critical stretches remain possible on
  divergent orbits (L579(v)'s `√(d/G)` first-depth reading prices them).
  The filed door text must keep the exit-price question at exactly that
  strength; checked at filing below.
- **Steward intake state (provisional, child-authored):** all five docket
  rows refuted-as-stated (sign-off 15D2565E; REPORT.md on its unmerged
  branch at 472e3dd; grading is MANAGE's). Not adopted on faith: the two
  decisive refutations were reproduced inside my own chain (seed-27 tie
  by three independent implementations; the L579 asymptotic by RESOLVE's
  own arithmetic), and PROP 4's `O = 0` windows independently corroborate
  the L578(d) finding. The plan's steward-completion fence FIRED:
  adoption verdict DEFERRED, row repairs file first — sequencing
  respected in this REVIEW's filing order.
- **Upstream chain state:** ATTACK's five legs all HELD by CONVERGE
  (4 candidate proof + 1 failed approach, byte-identical reproduction,
  independent re-derivation of the Leg-E kill); RESOLVE spot-checked
  CONVERGE (digest-verified re-run, log identical from line 2),
  full-depth verified (★)+PROP 1–6 (5 script re-runs byte-identical +
  6 proof walks, two hairline wording notes staged as fixes), re-graded
  every inherited leg against the steward's surviving fragments (no leg
  consumes a refuted clause), and authored R-1/R-2. Zero disagreements
  anywhere in the chain.

### Fingerprint addendum (3.3)

- **Audited-state token:** `97fad1338ead3282575294fd13d212fd8637f38e`
- **Command as run** (from the worktree root, `NODE_DIR` set to this node):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 3.4

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T23:15:05Z (`date -u`: Wed Jul 29 23:15:05 UTC 2026).
- **Iteration:** 3.4.
- **Record stamps:** all three records current (`3.4`); CONVERGENCE.md stamp
  claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match the deployed
  step pins (read from `steps/04-CONVERGE.md` / `05-RESOLVE.md` this session).
  ATTACK's serving model is NOT READABLE from the activity record in this
  build (CONVERGE's finding, confirmed as recorded); the artifact-window and
  cost evidence accept the summary as this run's product. No record failures.
- **Central claim audited:** NBT-Q, the deep-run length bound (RESOLVE's new
  work, `tmp/resolve/nbtq/NBTQ.md`) — in any non-increasing-bank anchor run
  with all depths >= 99, N <= (m_0−1)/2 + ((m_0+1)/2)·T with
  T = max{k : E^k(99) <= D_max}, physically (D_max < E^4(99) = 6,627,434,399)
  N <= 2·m_0 + 1 — plus its foundation NBT-F (frozen hops land
  logarithmically shallow: 2^{10d'} < 1080^10·d^133). Chosen because it is
  the iteration's least-passed load-bearing object: authored by RESOLVE
  itself, zero non-author passes before this audit (NBT proper already had
  RESOLVE's non-author walk of CONVERGE's proof).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived the full proof independently — NBT-F's chain
  (frozen THEOREM U hop ⇒ m·(2^A − 3^d) = 2^g − 1 ⇒ k = (2^g−1)/m ∈ [1, 2^g)
  ⇒ u = k/2^A < 2^{−d'} <= 1/2 ⇒ 0 < A − d·L3 = −log2(1−u) < 3·2^{−d'} via
  −ln(1−u) <= 2u on (0,1/2] and 2/ln2 < 3 ⇒ L328 at (p,q) = (A,d), all-p
  all-q hypothesis met ⇒ 2^{d'} < 1080·d^{13.3}, tenth-power exact form) and
  NBT-Q's four parts (strict hops <= (m_0−m_N)/2 by odd-drop-2; frozen hop ⇒
  d_n >= E(d_{n+1}) by minimality of E; backward induction along a maximal
  frozen block giving block start >= E^k(99), E nondecreasing, blocks <=
  strict+1; T <= 3 instantiation) — every step holds. (2) Fresh re-run of
  the control from a digest-verified copy (sha256 2cbb16b2de1a…bda93c260
  matches RESOLVE's record; copy at tmp/review/) printed `NBTQ CONTROL
  RESULT GREEN`, `failure_count: 0`; results JSON byte-identical to
  RESOLVE's stored run; E-iterates exact (103/127/444/6,627,434,399), Q3's
  three frozen solutions match S1 (third independent enumeration), Q4 zero
  NBT-F violations on 21,818 corpus frozen hops, M1 fires (330 non-frozen
  violators — the frozen hypothesis is essential), M2 fires. (3) The
  L580(a) subsumption correction verified against the live row text
  ("bounded-mantissa anchor tail — WITH NO GAP HYPOTHESIS", isolation
  consequence): RESOLVE's repositioning is right and CONVERGE's novelty
  note (which omitted L580) was wrong at the statement level — the 09_
  superseding draft is the correct filing, and 05_ must not file as drafted.
- **Fence ruling (N1/N2), made at this seat as the plan assigned — both
  prior seats conflicted:** N1 and N2 DO NOT BAR NBT/NBT-F/NBT-Q, and both
  fences stay in force as stated. Grounds: (a) both killing mechanisms
  require mantissa freedom — N1's height-nonuniformity killer constructs
  m' := round(m·3^d/2^h), N2's escape finances a deep landing through the
  mantissa/source channel of the per-hop identity — and the frozen
  constraint m' = m provably removes that freedom: NBT-F's linear form
  A − d·L3 contains no mantissa at all (m cancels into k). (b) Neither
  claim asserts what the fences forbid: NBT-F is a structural exclusion
  (no payment claimed — not a "bank price of a landing depth"), NBT-Q is a
  cross-hop run-length bound, and neither claims rate-law standing. (c) The
  M1 mutation empirically re-confirms N2's content off the frozen stratum:
  non-frozen hops violate the crash bound 330 times on the corpus — deep
  landings are financeable exactly where N2 says. Ruling recorded on the
  filed lead page.
- **Upstream chain state:** CONVERGE held all four attack claims (census
  triple-reproduced with three new controls; saturated flat family raised
  to proved statement after a line-by-line walk; CGN kill reproduced
  exactly from independent code; threshold composition held with the
  four-way rung split), discharged the verify-report fine-pass (R1 exact
  fix staged, R2 noted), and carved out the NOT VERIFIEDs (attack model
  attribution; the seed-908577341 "16 violations" sub-figure — must not
  travel; the unminted import row). RESOLVE spot-checked CONVERGE
  (byte-identical census control re-run), walked NBT non-author (correct),
  ran the leg-4 import-row seam pre-audit against the frozen sources (all
  three seams VERIFIED, no defect; two marginal annotations for the mint
  packet), and found the L580(a) subsumption. My movement-two spot-check of
  RESOLUTION.md: the frozen-source SHA256 integrity claim re-verified
  below at filing time (manifest match), and its Q3/S1 solution-list claim
  re-confirmed by my own fresh control run above. No disagreement with any
  inherited verdict.
- **Fingerprint addendum (computed after ALL 3.4 writes — filings, lint
  repairs, memory fold, post-mortem):** audited-state token
  `7cbc02e7a5bb83b94354ae25a7d4e548cf1556f1`. Exact command run (from
  the worktree root; COMMIT re-runs this byte-for-byte):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time: tools ledger + --check green; reflint green;
  wiki update/lint green on math (notes only) and memory; lint.sh exit
  0; display-gate red on exactly the 3 pre-existing other-estate
  offenders of record (routed to root at 3.3; zero offenders in this
  iteration's diff).

## 3.5

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T02:24:11Z (`date -u`).
- **Iteration:** 3.5.
- **Record stamps:** all three records current (`3.5`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's preflight names the
  prescribed Codex seat. No record failures.
- **Central claim audited:** NEW-4 + NEW-3 (CONVERGE's late composition,
  the iteration's relocated war statement): divergence is exactly
  positional — `x_N = P_N·(n + S_N)` exactly with `P_N, S_N` word
  functions, so `x_N → ∞ ⟺ DIV*(w) := P_N(1+S_N) → ∞` — and therefore
  **L527 ⟺ TIF\*** (every parity word with DIV\* ∧ H1 has non-terminating
  2-adic seed ν(w)), unconditionally, the naive `3^{O_N}/2^N → ∞` form
  NOT necessary. Chosen because it is the least-passed load-bearing
  object (CONVERGE-authored late in its pass; one non-author walk by
  RESOLVE) and the object the door re-aim, the tape_infinitude_form
  lead, and the next pose all lean on.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I re-derived the whole chain independently — the cylinder
  recursion `2x_{k+1} = 3^{ω_k}x_k + ω_k` unrolled to
  `C_N = Σ_{k<N} 3^{O_N−O_{k+1}}ω_k 2^k = 3^{O_N}S_N`; the two-sided
  sandwich `P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)` (n ≥ 1 fixed, S_N ≥ 0);
  depth positionality from `v₂(T(x)+1) = v₂(x+1) − 1` on odd x (run
  lengths are word data; D3/pd/clearance built from them); both
  equivalence directions including the `ν(w) = 0` corner (all-even word,
  `P_N(1+S_N) = 2^{−N} → 0` breaks DIV\*) and the pathological-word check
  the record does not spell out (a word with an infinite odd run can
  never have terminating ν: `ν(w) = n ≥ 1` forces `w = word(n)`, whose
  runs are finite — so TIF\*'s quantifier over all words is safe). Kernel
  reading confirmed against the live Lean sources:
  `Collatz.L529.DivergentOrbit = Tendsto atTop` (Statement.lean:22) and
  `L527.statement` consumes it at `1 ≤ n` (Statement.lean:190–191).
  Fresh re-run from a digest-verified copy (sha256 3a130676…398f, equal
  bytes converge/checks → my `tmp/review_3_5/audit_div_positional.py`):
  printed identity mismatches 0 on 9 seeds × 120 prefixes; DIV\* log₂
  magnitudes [51,110,234,487] / [285,622,1346,2829] on the two
  divergent-shaped templates; all four real orbits bounded with final
  values 0.196760/0.174693/0.128789/0.005823 — every number matching the
  record. Rung honesty confirmed: Equivalent formulation, tier 0,
  explicitly NOT a reduction — the staged lead text must keep that
  fence (checked at filing below).
- **Upstream chain state:** CONVERGE held CLAIM 1 (post-tape
  universality, candidate proof, breakthrough-flagged; machine content
  verified past the author's run), CLAIM 2 (task-4 lemma FALSE —
  disproof held; the plan's task-4 died honestly), CLAIM 3 (census held
  with two falsifications: the advertised v₃ law fails 13,488× with the
  exact ultrametric repair; the scout's pilot pair was misquoted),
  CLAIM 4 DOWNGRADED (identities Proved; the posed bar FAILED — its
  currencies are dead by CLAIM 1/2/3; RIL-INF downgraded to equivalent
  formulation), and carved three NOT-VERIFIEDs (ord-memory per-prime
  counts, the 184,470 zero-access count, the flat-family d ≤ 40 table —
  none load-bearing). RESOLVE spot-checked CONVERGE (byte-identical
  staircase re-run from digest-verified copy), verified NEW-1/NEW-4 +
  CLAIM 1 + the corrected dictionary at full depth (six digest-verified
  re-runs, zero failures), sharpened LEMMA A's hypothesis to
  `m ≥ 2^g − 1` with the rising direction unconditional, and closed
  CONVERGE §9 item 7 with its own dip analysis (the length-3 type-A dip
  is one funnel-popular block's biography — (d,m) = (1,61), x = 121 —
  not a structural law; three coset lemmas D1/D2/D3 + escalator law
  proved and enumeration-verified). No disagreement anywhere in the
  chain; RESOLVE's dip result carries zero non-author passes and is
  spot-checked at movement two below before its correction files.
- **Fingerprint addendum (computed after ALL 3.5 writes — the eight
  mints via delegated agents, both leads, the four door blocks +
  evidence, the L580 soften, both map reconciliations, source-page
  pointers, memory fold, post-mortem):** audited-state token
  `93bc0fd4cba55d9857f9bb1ecb7e44d306335578`. Exact command run (from
  the worktree root; COMMIT re-runs this byte-for-byte):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time: `tools ledger` + `--check` green (8 new rows
  L591–L598); `tools reflint` green; `wiki update`/`lint` green on math
  (notes only) and memory; `lint.sh` exit 0; `test.sh` exit 0 with the
  display gate red on exactly the 3 pre-existing other-estate offenders
  of record (routed to root at 3.3; my two new door displays are honest
  correct roundings, direction-labeled by the sweep, not offenders).

## 3.6

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T05:39:06Z (`date -u`).
- **Iteration:** 3.6.
- **Record stamps:** all three records current (`3.6`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (CONVERGE recorded the attribution gap as
  standing); clean exit, full duration. No record failures.
- **Central claim audited:** RESOLVE's own composition cluster — the
  **carry-chain repaired display**
  `Q_{r_0} + (5−3L)·ΔO + (8−3L)·Δeven ≤ 3·log2(x_{e(r_0)}+1)` with the
  repaired chain cap `M ≤ (3u_0 − Q_0)/(8−3L)` (which REPLACES
  CONVERGE's draft display on the filed page), and the **R-A
  pd-sparsity law** (on s+1 consecutive pd anchors with Q > V:
  `s·V < 5Σd − 3d_0 − 2d_s − 2Δρ ≤ 3Δρ + 3(d_s − d_0)` — H1 thins the
  pd-anchor stream linearly). Chosen because both are RESOLVE-authored
  with zero non-author passes and the iteration's filings lean on them
  (the carry-chain lead files with the repair; R-A enters the
  sustainability lead and prices the supply seam).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a
  tier. Reason: (1) I re-derived the carry-chain repair independently —
  odd step `u_{j+1} = u_j + (L−1)` exact from `T(x)+1 = (3/2)(x+1)`;
  even step falls by ≥ `2−L` ⟺ `x ≥ 1`; carry composition
  `Q_{r_M} = Q_{r_0} + 2ΔE` from L577(C)'s carry branch; CP2 at s = 1
  via `3L − 5 < 0` — my algebra reproduces both repaired coefficients
  (5−3L ≈ 0.245, 8−3L ≈ 3.245) and confirms RESOLVE's defect finding
  against CONVERGE's draft display exactly: draft − honest =
  1.51·ΔO − 1.245·Δeven > 0 iff ΔO/Δeven > 0.824 (the recorded ~0.82
  threshold) — the draft display is not derivable from the ceiling
  race and must not reach a tracked page. (2) I re-derived R-A whole:
  the positive-face first-attainer identity
  `Q_h = 2d_h + 3d_{h+1} − 2(ρ_{h+1} − ρ_h)` (consistent with
  L593/L599(b)), its telescope, the disjoint-block depth-supply cap
  `Σd ≤ Δρ + d_s`, and the assembly — no gap found; the identity's
  positive-face hypothesis is honored by `Q > V ≥ 1`. (3) Fresh re-run
  from a digest-verified copy (sha256 54e83638…c267, equal bytes
  resolve/checks → my `tmp/review_3_6/audit_pd_sparsity.py`): printed
  PASS, **byte-identical log** to RESOLVE's stored 20k run — 14,727
  exact ledger identities (0 fails), coefficient-(5→4) mutation control
  fires on all 14,727, depth-supply cap 0 fails, sparsity 0 fails at
  every V ∈ {1,2,4,8} (stretch counts 14,727/12,068/7,993/263, max
  stretch s = 8, min integer slack 7–8).
- **Upstream chain state:** CONVERGE held all 7 attack claims (census
  re-runs byte-identical bar wall-clock; independent implementations
  for the dictionary, SUST table, rails; the one disagreement = Claim
  2's citation, repair authored); RESOLVE spot-checked CONVERGE one
  word-length deeper (PASS), verified the pd-anchor recurrence + Claim
  2 + the strength sandwich at full depth (zero gaps), settled the L599
  content-identity question against the tracked entry-6 reservation,
  re-walked all six L599 derivations + both mint transcriptions, and
  authored the carry-chain repair + R-A audited above. Steward
  verdicts arriving mid-iteration (L592/L595 refuted-as-stated,
  L594/L596 refutation-failed, L591/L593/L598 findings) are
  child-authored provisional intake — grading is MANAGE's, per the
  plan's fence; nothing in this iteration's filings leans on L592 or
  L595.

### Fingerprint addendum (3.6 — computed at COMMIT; honesty note)

- **Operational record:** the REVIEW process died after this entry's
  verdict landed and before the wrap-up; the MANAGE process died
  mid-agent-resume. The iteration's filings completed across the
  MANAGE and COMMIT seats (resumed packet agents + this node's own
  map/display/gate/fold work), so this token was computed at COMMIT,
  after ALL writes to the claim-bearing surface, over the state the
  3.6 commit lands. The verdict above covers the audited cluster as
  filed (the carry-chain lead carries exactly the repaired display;
  R-A rides the sustainability lead); the FULL filed surface gets its
  fresh REVIEW at 3.7 per the stale-review rule — this iteration does
  not finish, so no finish gate reads this entry.
- **Audited-state token:** `cf41865890a0e1a6571ab636e48d2ad4e1cf5d76`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time: `tools ledger` + `--check` green (3 new rows
  L599–L601); `tools reflint` green; `wiki update`/`lint` green on
  math (0 issues, 81 notes) and memory; `lint.sh` exit 0; `test.sh`
  exit 0 (display gate: my 3 door offenders repaired; 1 remaining
  offender is L343's, g2 estate, flagged upstream).

## 3.7

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T08:40:38Z (`date -u`).
- **Iteration:** 3.7.
- **Record stamps:** all three records current (`3.7`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (CONVERGE §0 recorded the attribution gap
  honestly and asserted no model). No record failures.
- **Central claim audited:** the **menu-resolution law C2–C5 with
  RESOLVE's R1 correction, plus C6 (the polynomial-observable
  classification)** — the iteration's lead finding and the object the
  filed door obstruction block leans on: for a rational germ with
  centre `ξ = −a/(4b) ∈ Z₂` and resolution `ρ = v2(a − 4b) − 2`, the
  read at a depth-`d` anchor is `2 + v2(x − ξ)` with the exact
  trichotomy (`d` below, `ρ` above, `≥ ρ+1` at the knife edge
  `d = ρ`); hence under H1 every fixed germ reads the constant
  `v2(a − 4b)` eventually (C3), every finite menu reads its max
  constant (C4) — killing L331's realized-core menu inside the N ≤ 45
  fence wholesale — every fixed re-denomination is capped or trivial
  with the R1-qualified per-anchor bound (off the knife edge nothing
  beats `2 + d`; knife-edge germs CAN beat it — the unqualified
  "infinite menu" sentence is false and the CORRECTED draft is the one
  that files), and every fixed `f ∈ Z₂[x]` reads `μ·depth + O(1)` with
  `μ = ord_{x=−1} f` (C6). Chosen because it is the least-passed
  load-bearing cluster: CONVERGE-authored (R1 RESOLVE-authored), one
  non-author pass before this audit.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a
  tier. Reason: (1) I re-derived the chain independently — C2's
  identity needs `b` odd + `v2(a) ≥ 2` (stated in the write-up) and is
  two lines (`v2(4b) = 2`, `ξ + 1 = (4b−a)/(4b)`); the trichotomy is
  the ultrametric with the strict knife-edge floor from odd − odd =
  even (normalized units); C3/C4 are H1 instantiated at `V = ρ` (resp.
  `max ρ_j`), and the menu-finiteness step is supplied by the N ≤ 45
  realized-cell fence; R1's witness construction is exact by my own
  algebra (`a = 2^k·s − 4bx`, `s` odd, `k > d+2` gives `v2(a) = 2`,
  `v2(a − 4b) = 2 + d` hence `ρ = d`, read `= k > 2 + d`); C6 is the
  factor theorem over Z₂ (monic division), ≤ deg f roots in an
  integral domain, `v2` additivity, C2's second branch per non-(−1)
  root, and compactness for the bounded `u`-term; C7 (walked beside,
  since the filed L601 note leans on it) is H1's quantifier + the
  kernel-cited pd recurrence + `2^{V+1} | x+1 ∧ x ≥ 1 ⟹ x ≥ 2^{V+1}−1`
  + pigeonhole/determinism for liminf — every step holds. (2) Fresh
  re-run of RESOLVE's independent suite from a digest-verified copy
  (sha256 2256155d…62da, byte-identical to `tmp/resolve/checks/`) in my
  own scratch (`tmp/review_3_7/`): printed `VERDICT: PASS
  resolve_independent_verification`, failures 0, all 11 registered
  mutations fired (incl. `unqualified_c5_sentence = 4` — R1's
  witnesses — `knife_edge_capped_claim = 2280`, `c6_slope_mu_plus_1 =
  3072`, `min_rule_equality_branch = 25500`), counts matching the
  record exactly (93,600 trichotomy pairs, 36,528 qualified-bound
  pairs, TG arrays `[[61,31],[92,62,32],[121,91,61,31]]`, FS
  knife-edge pattern, phase-return 6/6).
- **Upstream chain state:** ATTACK delivered the pose's negative
  branch honestly (transfer laws at candidate proof; the FS-escape
  verdict NEGATIVE off-corridor with the exact breaking term
  `v2(a−4b) = 3`; CP2 repaired to `a ≥ 4b > 0` with two
  counterexamples — the plan's own unhypothesised display is FALSE
  and must not file as posed). CONVERGE held every attack claim (two
  scope downgrades: the affine-covariance leg narrowed to the
  conjugation/c-cancellation faces; the H2-overlap fixture downgraded
  to a bar check on synthetic sequences), found the lead C2–C6
  generalization, added C7/C8, and retracted two would-be filings by
  corpus grep (L334 DL-1/DL-2 had the ground first). RESOLVE verified
  the full chain at depth (zero disagreements), disproved the one
  overcompressed staged sentence (R1) and staged the corrected door
  draft, and adjudicated the c*-saturation leg as a reasoned
  completion decision. Both seats declined the breakthrough flag with
  reasons; I concur — C6/C8 are a sharper instance of the corpus's
  covariance-kill move, not a new kind of argument.

### Fingerprint addendum (3.7 — computed at COMMIT; honesty note)

- **Operational record:** the REVIEW process died after this entry's
  verdict landed and mid-way through its two delegated filing agents;
  both agents were resumed from transcripts at MANAGE and delivered
  whole; MANAGE also executed the queued door repairs, the flag
  adjudications (L328→L591 and L29→L592 depends_on; the L592 surrogate
  print label), and the mid-iteration freeze commit `3b0c8dd0`
  (authorized) that pinned the claim-bearing surface for the two
  steward spawns. So ALL claim-bearing writes this iteration are
  COMMITTED at the freeze, and the token below is git's empty-input
  hash — the certification that zero uncommitted or untracked
  claim-bearing bytes exist at COMMIT: the audited surface of record
  IS the freeze commit `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`.
  The verdict above covers the audited cluster as filed (the corrected
  door draft is the one on disk; grep confirms the false C5 sentence
  appears nowhere). Post-verdict MANAGE-seat edits (the door
  walls-narrowing, depends_on additions, label fixes) follow the
  3.6 precedent: this iteration does not finish, so no finish gate
  reads this entry, and the FULL filed surface gets its fresh REVIEW
  at 3.8 per the stale-review rule.
- **Audited-state token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash — committed-clean surface).
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time (run at MANAGE after the last claim-bearing
  write, before the freeze): `tools ledger` + `--check` green (L596 →
  proved|1; repaired descs regenerated); `tools reflint` clean;
  `wiki update`/`lint` green on math (advisory notes only) and memory;
  `test.sh` exit 0 (display gate: 4 recorded offenders, all
  direction-labeled honest roundings or other-estate rows of record).

## 3.8

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T12:43:20Z (`date -u`).
- **Iteration:** 3.8.
- **Record stamps:** all three records current (`3.8`); CONVERGENCE.md
  stamp Claude Opus 5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). No record failures.
- **Central claim audited:** R1 + R2, RESOLVE's own composition (the
  least-passed load-bearing object — RESOLVE-authored, zero non-author
  passes; RESOLUTION.md itself flags it for this audit; the door filing
  and the successor re-aim lean on it): the **pd-block chain dictionary**
  (on positive-demand terrain: pd times are exactly block prefixes;
  attainment `Q_r = 3D' − 2τ` at the very next pd anchor; the J-drop
  dictionary `S(r) − S(r') = 5J + s`; the exact bank identity
  `m'³·2^{5(D+τ)} = m³·3^{3(D+O)}·2^{5J+s}·f³`; the telescope
  `5ΣJ + Σs = c·Σ(D+O) + 5ΣE + 3(H_N − H_0) − 3Σκ` with `Σκ < ∞` on
  divergent orbits by L683) and the **auto-funding wall extension**
  (the J-account is the record-drop account ÷ 5, which the
  record_drop_is_free wall certifies the Archimedean cap supplies free —
  over-depth/pd-run-length/saturation-slack is a CLOSED cost column for
  break_ledger_rate).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived the full chain independently — (iii) in one
  line from (ii) (`S(r) − S(r') = 3D − 3D' + 2(D+τ) = 5D + 2τ − 3D'
  = 5D − Q = 5J + s`); (iv) from the exact step laws
  (`T(x)+1 = (3/2)(x+1)` odd; `(y/2)(1+1/y)` even), with the exponent
  bookkeeping closing exactly on (ii) (`5J + s − 5D − 5τ = −3D' − 3τ ⟺
  3D' = Q + 2τ`); the log form (`3H' = 3H − c(D+O) − 5E + 5J + s + 3κ`)
  and telescope algebra exact; the L683 leg sound (gap evens disjoint
  across pairs, `1/y < 1/x`, full-orbit reciprocal sum tier 1); (ii)'s
  first-attainer argument re-walked — `Q > 0` carries exactly where
  claimed (even points' rebased scores are negative there, so the
  closed max over all j equals the max over anchors; non-pd anchors are
  strictly dominated later, the attained max's first attainer is pd,
  and B_{r'} ≥ that attainer's B forces attainment at r'); (i)'s
  between-blocks step (`5D_blk ≥ 5a ≥ Q_blk`) and z-point arithmetic
  (`5(D−i) ≥ Q ⟺ i ≤ D − ⌈Q/5⌉`, integers) both check. R2's inference
  is sound and honestly scoped (the demand-rate positivity nuance —
  per-pair dips at small D — is correctly confined to H1-TENDING where
  `D_j → ∞`; the script itself prints the omitted-bank-term honesty
  note). (2) Fresh re-run from a digest-verified copy (sha256
  9be975c2…3824, byte-equal `resolve/checks` → my `tmp/review_3_8/`):
  printed `PD-BLOCK CHAIN CHECK PASS`, every count identical to
  RESOLUTION §8 — 1,526 orbits, 2,377 pairs (C2/C3/C4 all 2,377), 3,389
  C1 blocks, 694 C5 orbits, mutations 1,496/1,468/1,468/546, ΣJ = 3,276
  vs demand floor 2,260.4, staircase `J/d = 0.0500` at d = 20/40/80.
  (3) The terrain fence is machine-witnessed as necessary (seed 27,
  time 41 — RESOLVE's own first-run failure, recorded, the
  suspicious-instant-success rule discharged in §8) and Appendix B's
  fence-is-free argument under the TENDING horn checks (depth-0 pd
  excluded past V = 1; `Q → ∞` IS L577(E)'s restatement).
- **Upstream chain state:** ATTACK delivered the pose whole (dictionary
  + identities + FLOOR-refined wash + internal toll with exact zero
  branch + the zero-toll obstruction families; P3 honestly failed with
  the exact unsupported implication named); CONVERGE held V1–V8 and
  added N1/N4/N5 + staged D1–D3; RESOLVE spot-checked CONVERGE
  (byte-identical re-runs of three checks from digest-verified copies),
  full-depth verified the inheritance it composed on (N1 walked step by
  step; Lemma A/C/D re-proved at their cruxes), and authored R1/R2/R3
  audited above. No disagreement anywhere in the chain.
- **Verify-docket intake (child-authored, provisional — grading is
  MANAGE's; reports on unmerged steward branches, merge at 3.9
  PREPARE):** docket #3 (verify_tape_pair, DISCHARGED, node finished):
  L600 refuted-as-stated (THEOREM 2(3) clearance stability false —
  mathematical defect; T1/LEMMA A/zero-access survive), L601
  refuted-as-stated (batch edge to L600 + template-note overclaim; core
  ν/TIF* and H1⇒DIV* note survive), L599 refuted-as-stated (exact 3x−1
  twin counterexample 5→7→10→5 to "twin-symmetric throughout" +
  dependency-field failures; plus-lane (a)–(h) survive). Docket #4
  (verify_spine_pass): L577 PASSED (refutation-failed); L578
  refuted-as-stated (decorative `or True` harness leg eq21_pinch, raw
  predicate fails at seed 145, coded expression not the actual L578(c)
  inequality; mathematics (a)–(f) survived); L579 refuted-as-stated
  (decorative inverted N3 plus-carry mutation control, falsifier seed
  23 + false byte-match promise with prior-node path leakage in
  committed results.json; clauses (i)–(vi) survived); L580
  refuted-as-stated (two false card notes — stale arrives-next-merge +
  row-position; S-unit mathematics survived); L428 refuted-as-stated
  (batch dependency on refuted L579 + Next-note omits L580;
  mathematical spine incl. the repaired H1-iff-clearance equivalence
  survived). NO L577(C)/(D) tripwire fired (every steward stated this
  explicitly). This iteration's filings lean on NONE of the refuted
  rows (D4's dependency-honesty block; L577 survived; L578/L579 cited
  as confirmation only, re-derived where used).

### Fingerprint addendum (3.8 — computed at COMMIT; honesty note)

- **Operational record:** the REVIEW session ended with the gate
  battery running in background and this addendum unwritten; the
  MANAGE session then also ended mid-battery with the docket-#5
  steward staged-and-verified but unstarted. Per the 3.6/3.7
  precedent the token was computed at COMMIT, after ALL claim-bearing
  writes of the iteration (REVIEW's filings and label repairs; the
  battery's regenerated L611 results.json; the byproduct cleanup —
  post-verdict MANAGE-seat activity was memory/steering only and
  touched no tracked page). The battery closed green across two
  overlapping runs in the identical tree state: legs 1–46 in this
  iteration's recorded log, legs 47–48 (center_gate re-run + L683)
  fresh at COMMIT, plus ledger --check / reflint / display-gate
  ("Display extinction passed.") / wiki lint on all roots and memory,
  all clean at token time. This iteration does not finish, so no
  finish gate reads this entry; the full filed surface gets its fresh
  REVIEW at 3.9 per the stale-review rule.
- **Audited-state token:** `b9618d5c2461c7f6814e7287d98875634568ffca`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}"       | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
## 3.9

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T16:05:00Z (`date -u` at entry).
- **Iteration:** 3.9.
- **Record stamps:** all three records current (`3.9`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (standing schema gap); codex seat confirmed
  by CONVERGE via the codex.err timestamp inside the ATTACK window.
  No record failures.
- **Central claim audited:** the iteration's least-passed load-bearing
  cluster — **Finding W (the radical currency is rate-class slack;
  CONVERGE-authored, one non-author pass) + RESOLVE's own R1/R3 (the
  successor-pose calibration census and the exact reopening condition;
  zero non-author passes) + the composed door verdict they ground: the
  `J > 0` coset-cost injection site of `break_ledger_rate` is priced
  CLOSED** (the one C6-clean currency the forced stream admits —
  first-occurrence prime support — is priced by C1/C3 and simultaneously
  proved slack against its only available envelope; the positional
  re-read is codimension zero (C5); no `ΣJ` multiplication exists (C6);
  the tight face charges in bank currency, which is free (E1–E3)).
  The door filing, the map link-5 fold, and the 3.10 successor pose all
  lean on exactly this cluster.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived W whole by hand — W1's first-occurrence
  telescope (each fresh prime divides `rad(m·m')` of its charging hop;
  distinct primes at one hop sum `Σ log2 p ≤ log2 rad ≤ log2(m·m')`),
  W2's floor from L580(a) at `M = 1` (both-mantissas-1 hops finite;
  otherwise the odd product is `≥ 3`, so `Σ log2(m·m') ≥ (N−c_O)·log2 3`),
  W4's arithmetic (`(ln N/18^9 − 3)/2 < ln N/(2·18^9) < N` for every
  `N ≥ 1` since `ln N < N`; demand/envelope → 0; the printed exemplar
  re-computed: at `ln N = 10^13` demand ≈ 37.6 bits vs envelope
  `10^{4.34×10^{12}}` bits), and W5 with R3's sharpening (a
  contradiction needs a CAP `s_N ≤ c·ln N`, `c < 1/(2·18^9)` — the
  exact census crossing, direction opposite to C1's escape conclusion;
  R3 is right that `o(log N)` overstates the need). R2's one-line
  deduction and R4's affine-lift observation both walked — correct.
  (2) Fresh re-run of R1 from a digest-verified copy (sha256
  `29e55374…5a4b8`, cmp IDENTICAL, my own scratch `tmp/review_3_9/`):
  printed `RESULT GREEN` with EVERY figure matching the record —
  10,003 orbits, 173,151 hops, fresh rate 0.5610, positive-J substream
  99,384 hops at 0.5741 (recharge fraction 42,331/99,384 = 0.4259 —
  the "strict per-event primitive-divisor form is false in vivo" figure
  checks), max recharge run 13 (seed 10087), smooth chains 3/5/6/11/15
  at B = 3/7/13/31/127, min s/N 0.6000, longest stream 837799 (82
  hops, 91 primes, 62 fresh); results JSON **byte-identical** to
  RESOLVE's stored artifact. R1's convergent-orbits-only scope fence is
  loud in the script's own docstring and the record. (3) The closure
  verdict is NOT overdrawn: it needs no unconditional demand — W3's
  conditionality (L611) weakens nothing, since without the census
  demand the currency has no lower bound at all and still cannot bite;
  the two reopening conditions are stated exactly (R3's cap form; a
  positive-density per-event primitive-divisor law, calibrated by R1).
- **Upstream chain state:** ATTACK delivered branch (a) whole (the
  smooth-hop exclusion C1, conditional on the L580-quoted Evertse
  import; the ESS census C3 conditional on L611; the ψ_O law C4; the
  coset-boundary negative result C5; the ΣJ self-refutation C6; honest
  scope C7). CONVERGE held all seven on an independent fresh battery
  (disjoint seeds; three checks the attack never ran, incl. the
  pd(r+t) ⟺ t ≤ J equivalence), found F1–F4 evidence-surface defects
  (two tautological mutation counters, partial audit independence,
  12-sample coverage, O=3-only completion — repair at filing), and
  authored W/S/E. RESOLVE spot-checked CONVERGE (byte-identical
  re-runs), verified the full chain at depth, corrected CONVERGE's
  L580 "tier 1" mislabel (live row: tier 0, refuted-as-stated at
  docket #4, repairs riding this iteration's wave — my PLAN-time ledger
  read confirms), fixed the 44→41 PASS-line miscount, sharpened W5 to
  R3's constant-crossing form, and staged four drafts with docket-#5
  standings folded in. Zero unresolved disagreements in the chain.
- **Mid-iteration docket #5 intake (child-authored, provisional —
  grading is MANAGE's):** L610, L611, L612 refuted-as-stated (L610:
  live L591 dependency + false fixpoint note; L611: undisclosed r/n
  carrier typo, ESS Thm 1.1 import itself audited source-correct;
  L612: false density-modulus scale note + failed dependency edges to
  L580/L611). L613 still at sea. Nothing this iteration files leans on
  L610/L612; the C3/W3 legs cite L611 as CONDITIONAL with the docket
  standing carried on every staged draft (verified at filing below).
  Freeze discipline held: no L610–L613 statement edits.


### Fingerprint addendum (3.9 — computed at MANAGE; honesty note)

- **Operational record:** the REVIEW session ended with its three
  delegated filing agents mid-write; the verdict above and the four
  intake grades had landed before the death. Per the 3.6/3.7/3.8
  precedent, all three agents were resumed from transcripts at MANAGE
  and delivered whole (spine wave: five cards, quoted shapes, mutation
  audits; tape wave: three cards + five harnesses adopted under
  evidence/verify/; attack-product: the smooth_support_exclusion lead
  + two door obstruction records + F1–F4 repairs). The maps
  reconciliation, the L600-corollary consumer sweep (door + ladder
  lead), the L580 five-lead cross-reference, the memory fold, and the
  post-mortem then executed at the MANAGE seat, followed by the gate
  battery. This iteration does not finish, so no finish gate reads
  this entry; the full filed surface gets its fresh REVIEW at 3.10 per
  the stale-review rule. The token below was computed after ALL
  claim-bearing writes of the iteration.
- **Audited-state token:** `595a5bf53d246974544a61a52d97a9999aed696f`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time: `tools ledger` + `--check` green (regenerated
  after the wave; lemmas.md up to date); `tools reflint` clean;
  `wiki update`/`lint` green on math (advisory notes only, one
  pre-existing other-estate desc-length note) and memory (3 advisory
  desc notes); `lint.sh` exit 0; `test.sh` exit 0 — printed
  `gate battery: all green`.

## 3.10

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T18:42:20Z (`date -u`).
- **Iteration:** 3.10.
- **Record stamps:** all three records current (`3.10`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (standing schema gap); codex seat corroborated
  by CONVERGE via codex.err timestamps inside the ATTACK window. No
  record failures.
- **Central claim audited:** RESOLVE's finishing-leg cluster — the
  least-passed load-bearing object (RESOLVE-authored, zero non-author
  passes; the two staged packets and the next steer lean on it):
  **LEMMA S** (2-adic steering: v2(9^q + 7) = 3 + v2(q − u*) on the
  steered classes), **THEOREM W** (the post-tape entry theorem: for
  every V ≥ 1, on the zero-prelude Mersenne family n = 2^{2q} − 1 with
  q ≡ u* + 2^D (mod 2^{D+1}), D = ceil((V+7)/3): first pd anchor at
  clock 0 (W1), zero-anchor prelude (W2), exit-anchor depth exactly D
  (W3), first-link compliance Q ≥ 3D − 6 > V (W4), all later pd anchors
  post-tape (W5), second-pd depth ≥ D (W6)), **COROLLARY C**'s
  constructed k = 2 witness at V = 1 (n = 2^{2366} − 1), and
  **PROPOSITION Δ** (the exact deficit law P(Δ ≥ K) = 2^{−K} via L600's
  dictionary bijection).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived the full chain independently by hand — the
  uniform LTE identity v2(9^t − 1) = 3 + v2(t) for ALL t ≥ 1 (odd t: the
  t-term factor is odd; even t: LTE at p = 2 gives 3 + 1 + v2(t) − 1);
  ord(9 mod 2^m) = 2^{m−3} with ⟨9⟩ = {1 mod 8} by order count; j odd
  via 9^j mod 16 = 9 = −7 mod 16; the splitting 9^q + 7 =
  9^j(9^{q−j} − 1) + (9^j + 7) with the precision hypothesis
  v2(q − j) ≤ m − 4 exactly where the driver honors it; W1's ceiling
  from the exact odd-step law T(x)+1 = (3/2)(x+1) and the even-step
  bound (x+2)/2 ≤ (2/3)(x+1) at x ≥ 2, both step coefficients strictly
  negative (3L3 − 5 ≈ −0.245, 1 − 3L3 ≈ −3.755), so B_ρ < 6q = B_0 for
  every ρ ≥ 1; W2 from T^{2q}(2^{2q}−1) = 9^q − 1 and v2 = 3 at odd q;
  W3 = Lemma S shifted by 3; W4's arithmetic 3D − 6 ≥ V + 1 > V from
  D = ceil((V+7)/3); W6 from the next-pd identity 3δ_1 = Q_0 + 2τ_0
  with τ_0 ≥ 3; Proposition Δ's counting {Δ ≥ K} = {odd R < 2^{N−K}} of
  size exactly 2^{N−K−1} given the word↔odd-residue bijection (L600's
  dictionary, cited not re-proved). (2) Fresh re-run of the finishing
  driver from a digest-verified copy (sha256 9989666… matching
  RESOLUTION §8 AND the promote-tree copy byte-identical) in my own
  scratch (`tmp/review_3_10/`): printed `THEOREM W DRIVER PASS` with
  every figure matching the record — u* mod 2^16 = 599; nine family
  members V = 1..1000 (V=1000: 103-digit q, depth exactly 336 by
  modular arithmetic); full-orbit (W1)–(W6) at V = 1, 2, 5, 10, 20;
  link-2 watch exactly as fenced (complies at V = 1, 2; fails at
  V = 5, 10, 20 — both behaviors real); all three mutation controls
  fire (wrong class shifts depth; even q gives v2 = 6 ≠ 3; D − 1 never
  clears); the constructed witness q = 1183 with designed depths
  [3,3,3], pd status True/True/True at Q = 7, 7, 0, post-tape compliant
  k = 2 at V = 1. (3) The fences are honest: the driver's own link-2
  output shows the theorem does NOT control the second link — the open
  pivot is stated on the draft in exactly the strength the evidence
  supports.
- **Upstream chain state:** ATTACK delivered the pose whole at candidate
  proof (CG normal form; post-tape suffix transplantation — the
  load-bearing reusable instrument; Theorem 4.2, the B2 finite-weld
  wall). CONVERGE held all three from independent re-derivation at
  fresh parameters (d0=12, V=30, W=1000 — 25×/250× the attack's), found
  the two honest DOWNGRADES on the obstruction statement (one tail not
  two, by L601's own card note, re-derived; cofinality restricted to
  block-supported demands — 87/89 prelude anchors of the wall's own
  witness violate the threshold clause), executed the unexecuted
  Mersenne-embedding claim, named six evidence defects in the attack's
  drivers, honestly booked two re-derivations as prior art, and
  delivered the lead finding: the whole-history escape is REAL on
  integers (13-anchor witness at V=1 seed 1853211; k=2 at V=10 seed
  655961; the ≈1.5–1.6 bits/V cost law PREDICTED the V=12 witness at
  2^22.8 — found at seed 7429887). RESOLVE spot-checked CONVERGE
  (byte-identical attack rerun via the documented command), verified at
  full depth everything its leg stands on (four hand walks + a fourth
  implementation re-verifying every witness), reconciled CONVERGE's
  measured deficit deviations exactly (the w_{N−1} = 1 conditioning),
  and upgraded the deficit law to the exact Proposition Δ. Zero
  unresolved disagreements anywhere in the chain; both downgrades stand
  and are what the filings carry.

### Fingerprint addendum (3.10 — computed at REVIEW after ALL writes)

- **Operational record:** the full wrap-up executed at this seat in
  one pass — the three delegated filing agents all returned complete
  (attack-product wave: three new leads + door block + cross-notes +
  link rows; L594/L596 repairs per quoted shapes; adoption/grading
  wave: seven pages), the map reconciliation, port-coordinate block,
  docket #5 repair staging, L577 booking prerequisite, 3.9
  stale-review sample, memory fold, and post-mortem all landed before
  this token. No mid-filing death this iteration — first time since
  3.5. Gates at token time: `tools ledger` + `--check` green (L594 and
  L596 rows repaired → proved|0; regenerated), `tools reflint` clean,
  `wiki update`/`lint` green on math (advisory notes only; the one
  issue found — a hyphen dangle on the new lead — repaired in-pass),
  wiki and memory roots clean, `lint.sh` exit 0, `test.sh` exit 0
  (display sweep: exactly the 1 pre-existing other-estate offender of
  record, L563 `_proof.md:184`, g2p's repair in flight upstream).
  L610–L613 statements untouched (freeze discipline held; repairs
  STAGED at tmp/review_3_10/docket5_repair_staging.md for MANAGE).
- **Audited-state token:** `2cc0e718dda5d0b8fc15c60b84da84c716fdf295`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

### Second fingerprint addendum (3.10 — recomputed at COMMIT after the MANAGE-seat writes; honesty note)

- **Operational record:** the MANAGE session executed the docket-#5
  adjudication after REVIEW's token landed — per the plan's own design
  (REVIEW staged, MANAGE landed) and the 3.6–3.9 precedent: the 48.4
  merge (steward estate, token-excluded), the grading (4/4 ACCEPTED),
  the four L610–L613 statement repairs per the quoted shapes with
  keeper harnesses adopted under evidence/verify/ (the repair agent was
  stopped at session end mid-adaptation; the COMMIT seat completed the
  last step — argparse defaults set to the steward's recorded green
  reruns — and re-ran all four drivers + all four harnesses: every one
  exit 0), the L577 tier booking (proved|0 → proved|1 on the pooled
  pass, statement byte-stable vs pin 3b0c8dd0), and the
  clearance_rate_path reconciliation (the threshold-collapse closure).
  These moved the claim-bearing surface after the first token, so the
  REVIEW is STALE by the letter of the gate: this iteration does NOT
  finish, no finish gate reads this entry, and the full filed surface
  gets its fresh pass at 3.11 per the stale-review rule. Gates at this
  token: ledger + --check green (L577 proved|1; L594/L596 proved|0
  repaired; L610–L613 repaired statements), reflint clean, wiki
  update/lint green on math and memory, test.sh exit 0 (display sweep:
  the 1 pre-existing other-estate offender), lint.sh exit 0.
- **Audited-state token (recomputed):**
  `90d179405cbe775ada3afb6cca305ffe95401760`
- **Command as run:** identical to the first addendum's, byte for byte,
  from the worktree root.

## 3.11

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-30T22:21:06Z (`date -u`).
- **Iteration:** 3.11.
- **Record stamps:** all three records current (`3.11`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session). ATTACK's activity row
  carries no model column (standing schema gap); attribution recorded as
  "pinned codex/gpt-5.6-sol, unconfirmable from the step row" (CONVERGE
  §0's honest reading, adopted). No record failures.
- **Central claim audited:** RESOLVE's finishing cluster — the
  least-passed load-bearing object the staged lead and the door bar both
  lean on: **R1, the position bound** (for every (3.1)-admissible
  schedule and K ≥ 22: p_w(K) ≤ r_{i_K} + 2K + 3; deep-only factors
  ≤ 2K + 3; D_{i_K} ≤ max(D_0, ⌊3(K−1)/2⌋)), **THEOREM M⁺** (the
  whole-family kill: every admissible schedule's rigid greedy word has
  sup_K Θ_w(K) = ∞, hence — conditional on the filed exclusion law
  (`height_complexity_collision`, tier-0 candidate, root's deck) — no
  positive-integer realizer and TIF* at every height row θ ∈ (0,1],
  critical face included with NO constant gap), and **R3/LEMMAS T1–T2**
  (THEOREM N's tail closed: n*(K) ≤ F(K) < 2^{⌊(K−2)/3⌋} for K ≥ 65, so
  the entropy wall has no argued-not-tabulated remainder).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) the position bound's skeleton walked myself — blocks past
  i_K are nondecreasing in depth, so every window starting at position
  ≥ r_{i_K} lies wholly in depth-≥K blocks, and those windows take at
  most 2K + 3 shapes (the four local forms: 1^K, run-prefix+boundary,
  filler-phase, filler-suffix+run — none depends on the block index);
  the depth cap D_{i_K} ≤ (3/2)(K−1) is exactly the increment
  hypothesis at the first crossing; the closure constant
  (3/2)λ = 0.8774 < 1 reduces to 27 < 32; and the one-position
  spillover repair (RESOLVE's own §4 defect, (H) restated as the peak
  cap with the ≤ 3/2 factor) is the right shape — the old form was
  false at the K ≈ 22 boundary exactly as RESOLVE records. (2) Fresh
  re-run from digest-verified bytes in my own scratch
  (`tmp/review_3_11/`; sha256 a4f521f2…/36ec2627… both matching
  RESOLUTION §5): `m_plus_family_kill.py` printed CHECKS=118
  FAILURES=0 including the decisive rows — GEO (θ = 1, exponential
  height) covers p_w(200) = 892, FIRES at K = 200 for every seed
  M ≤ 2^90 by the all-blocks peak certificate, exact Θ_w(200) > 2^90
  (104-bit max fired seed); the θ = 2/3 member fires the same way —
  rows no prior harness had built, certifying the "every height row"
  extension beyond THEOREM M's θ < 1/2. `n_tail_lemma.py` re-run
  landed beside it (background task, log in tmp/review_3_11/). (3) The
  conditionality is honest everywhere it must be: every
  exclusion-shaped sentence in the staged drafts inherits the filed
  exclusion law's tier-0 candidate rung, and the two RESOLVE
  refutations of CONVERGE material (the Ω(K²)-sketch consequence
  "escapes above θ = 1/2" — killed by the executable SUPERLIN/GEO
  firings; the `firing_certificate` peak-loop shape skipping the block
  containing p) are both evidence-backed and correctly scoped (no HELD
  verdict overturned; margins dominate the ≤ ~4-bit slack).
- **Upstream chain state:** ATTACK delivered the pose whole (C1 exact
  threshold, C2 composite boundary, C3 the H1-side intermediate-row
  family — the package's real product, C4 saturation-word sharpening
  261 → 193, C5 bank-side completion, leg 4 positioning; three drivers,
  50742 + 13 + 101 checks). CONVERGE held all seven verdicts with two
  honest downgrades (C2/C4 already filed; C5's wall subsumed by this
  front's own `clearance_conditioned_wall` — with the SOURCE_PROVENANCE
  miss recorded), refuted two of its own first readings by harness
  (critical face fires; the K ≥ 13 constant), and added THEOREM
  M/THEOREM N. RESOLVE closed both named gaps (M⁺; the N tail),
  self-caught its own (H) defect, and staged one lead + one door block
  + manifest. Three mid-iteration P8/P7 radios consumed by the root;
  root's replies endorse the composition and route the C4 sharpening
  to my pen.
- **Audited-state fingerprint (the entry's one addendum):**
  `174a34c3447329ed11582c59ad15fbf8ae8336aa` — computed at the opening
  of MANAGE 3.11 over the surface exactly as REVIEW left it (verified:
  no tracked or untracked project-surface change between REVIEW's last
  write and this computation; REVIEW's session ended while its
  backgrounded `test.sh` gate was still running, so the token lands
  here — lint.sh, `tools ledger --check`, `tools reflint`, and the
  math/memory wiki lints all ran green inside REVIEW; `test.sh`
  re-runs at MANAGE with its verdict recorded in the MANAGE record).
  Command as run, from the worktree root, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 3.12

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-31T02:28:03Z (`date -u`).
- **Iteration:** 3.12.
- **Record stamps:** all three records current (`3.12`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session). No record failures.
- **Central claim audited:** the demand-law pair the new door bar and the
  descriptive-axis wall lead both stand on — **C5, the cylinder-supply
  law** (the coding inequality K(w↾N) ≤ log₂(R_N+1) + O(log N) through
  L260(T1)/L601's word↔residue bijection, so positive lower constructive
  dimension d forces R_N ≥ 2^{⌊cN⌋} eventually for every c < d, hence no
  nonnegative-integer realizer; measure/ML-random companion) together
  with **PROPOSITION W** (a computable, zero-lower-effective-dimension,
  positive-factor-entropy branch inside the exact free-filler target
  residual — so counting/dimension/measure instruments provably cannot
  close the cell).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) the decoder step re-derived myself from the stated rule
  (parity at step k < N depends only on x₀ mod 2^N — the cylinder
  ground; self-delimiting (N, R_N) cost; realizer M bounds R_N ≤ M so
  d = 0); (2) fresh re-run of the C5 core driver at this seat with my
  own output path: `entropy_supply_driver.py` printed
  `CHECKS=55 FAILURES=0` (log read, not exit code), including the two
  zero-carry mutations — the +1 sign-site is load-bearing exactly as the
  lens requires; (3) W's dimension-zero step (computable ⟹ K = O(log N))
  and entropy step (embedded de Bruijn choices) walked at this seat;
  W(2)/(W3) additionally hand-walked by RESOLVE against live L577/L614
  rows with one benign off-by-one recorded; (4) the failed first
  independent audit is preserved and tested an overstrong condition not
  asserted by the proof (CONVERGE §6.2 accounting checked); (5) RESOLVE's
  independent 143-check re-run from digest-proved copies, zero
  disagreements. Conditionality honest throughout: W's residual
  membership rides THEOREM N's choice-independent package (tier 0, own
  chain); C5 advances the positive-dimension fragment and provably NOT
  the whole cell (C6/W is the obstruction record, filed as such).
- **Audited-state fingerprint (computed after ALL 3.12 writes):**
  `1a0b67677d85e5a4f26c665bbf8723fceb6e8c4d`, via, from the worktree
  root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 3.13

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-31T06:21:38Z (`date -u`).
- **Iteration:** 3.13.
- **Record stamps:** all three records current (`3.13`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's SUMMARY.md headed
  "Partial result", stamped current. No record failures.
- **Central claim audited:** **R1 + R2, RESOLVE's own composition** (the
  least-passed load-bearing object: RESOLVE-authored, zero non-author
  passes; the breakthrough-flagged lead finding the DRAFT-2/DRAFT-4
  filings and the next steer lean on) — the growing-gap two-value theta
  kill: for `v = 1^{d₀}0^{g₀}1^{d₀+c}0^{g₀+h}⋯` (runs `+c`, gaps `+h`,
  `h ≥ 1`), (a) the exact identity
  `ν(v) = −1 − ρ[f_q(ρ) − 2^{−g₀}f_q(ρ/2^h)]` at `q = 3^c/2^{c+h}`,
  `ρ = 2^{d₀+g₀}/3^{d₀}`; (b) `h/c > θ* = ((√17−1)/4)log₂3 − 1` forces
  `ν(v) ∉ Q` (VW SATZ at `(ℓ,σ,p) = (2,0,2)`, exact integer
  certificates); (c) `h/c < log₂3 − 1` places the family in DIV*∧H1 —
  so the corridor is an infinite two-parameter seed-irrational
  residual-cell family; plus R2, regrouping invariance of γ (the escape
  strip `h/c ≤ θ*` is method-real at every subladder modulus).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived the chain independently — the block ratio
  `E_{j+1}/E_j = ρσ^j` with `σ = 1/q` and `E_j = ρ^j q^{−C(j,2)}` from
  the schedule arithmetic; the Mersenne weight split into two ladders at
  the SAME modulus (the move that needs the gap schedule arithmetic —
  legal exactly as claimed); the index shift to `ρf_q(ρ)` and
  `2^{−g₀}ρf_q(ρ/2^h)`; the γ computation both cases (`γ = 1 −
  (1+h/c)/log₂3` when `3^c > 2^{c+h}`, `γ = 0` beyond) and the corridor
  boundary algebra `γ < (5−√17)/4 ⟺ h/c > θ*` (θ* ≈ 0.2375013
  re-computed); the certificate directions (`2^65 > 3^41` checked by
  hand-expansion ≈3.689e19 > ≈3.648e19; the (2,1) flagship
  `γ̄ = 7/130`, `(622/130)² = 96721/4225 > 17`; the (5,1) escape
  `(5−4·23/95)² = 146689/9025 < 17`); the linear-form clearing
  (coefficients `(a+b)3^{d₀}, b·2^{d₀+g₀}, −b·2^{d₀}` — my algebra
  reproduces them; `h₁ ≠ 0` from `b ≠ 0`); the pairwise-ratio condition
  (`2^h = q^n` forces `n = 0` via `v₃`, then `1 ≠ 2^h`); the 2-adic
  convergence (`|q|₂ = 2^{c+h} > 1`); R1(c)'s pd-onset sufficiency
  (`2(d_j+g_j) ≥ 3c` term-by-term), the clearance lower bound
  `Q_{r_j} ≥ (3c−2h)j + const` and DIV*'s `(log₂3−1−h/c)(c/2)J²`
  leading term; and R2's `q' = q^{k²}` ladder with γ scale-invariance —
  every step holds. (2) The dossier's L577 (B)/(C)/(E) quotes verified
  against the LIVE card this session: the positional pd criterion, the
  clearance closed form read at `ρ = r_{j+1}` (gap bookkeeping
  `r_{j+1} − e(r_j) = g_j` exact), and the (E) iff — all faithful.
  (3) Fresh re-run of the R1 battery from a byte-hashed copy
  (sha256 ba1e7b18…8c72f, my own scratch `tmp/review_3_13/`, my own
  output path): printed `CHECKS=10 FAILURES=0` — 54 three-way identity
  cases (closed form ≡ direct L601 series ≡ canonical residue), all
  three mutation controls firing 6/6, ten VW corridor certificates
  true, four membership instances with the exact onset law (including
  the genuinely-not-pd anchor 0 at `(1,1,3,1)`), the escape-strip
  failure certificate printed as claimed. (4) Honesty surfaces carried:
  conditional on VW's unaudited proof (statement fidelity at page-image
  level at TWO seats — CONVERGE and RESOLVE; digest re-verified);
  H1-consumption grade H1-BLIND stated on the draft; "does not prove
  L527" explicit; the first-run failure record (two test-predicate
  bugs, no mathematical content) preserved.
- **Upstream chain state:** ATTACK delivered the pose's legs 1–2 whole
  and leg 3 in fragments+obstructions (SUMMARY honest "Partial
  result"); CONVERGE held 8/8 attack claims (C1–C8) with one self-audit
  downgrade recorded and added N1–N7 (incl. the LOCK-family
  cannot-fire-in-cell proof N7 and the ceil-3d/2 Mahler barrier flag
  N4); RESOLVE spot-checked CONVERGE (7 driver digests byte-matched,
  global battery re-run, all six JSONs data-equal), verified at full
  depth exactly what R1 stands on (block telescope three ways; VW page
  images independently; live L577/L601 rows), and authored R1/R2. No
  disagreement anywhere in the chain. Docket #8's verdicts (all 6 rows
  + 5 spares, C0CHAIN/PROPW/PSILOCK/THMQ/THMACD/S2–S5
  refuted-as-stated, FIDELITY + S1 refutation-failed) are
  child-authored provisional — grading is MANAGE's this iteration; NO
  filing below leans on the refuted-as-stated surfaces, and the five
  frozen homes stay untouched by this seat.

### Fingerprint addendum (3.13 — computed after ALL writes)

- **Audited-state token:** `3ebd542afbef171ed1d5085c411a2d52a85d97ef`
  — computed after the full filing wave (two new leads + evidence, the
  ramp-lead extension + comb scope note, L614/L600 cross-notes, the
  L591/L612/L613/L601/L428 repair wave, the three consumer fixes, six
  intake grade notes, the tape_path_map GAP t2 update, the label
  corrections at this seat), the memory fold, and the plan post-mortem.
  Gates at token time: `tools ledger` + `--check` green; `tools
  reflint` clean; `wiki update`/`lint` green on math (advisory notes
  only) and memory (issues 0); `lint.sh` exit 0; `test.sh` exit 0 with
  the display sweep reporting exactly the 2 known upstream inherited
  offenders (radioed to root, C26DC28F). Command as run (from the
  worktree root; COMMIT re-runs byte-for-byte):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 3.14

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat.
- **Timestamp:** 2026-07-31T08:57:01Z (`date -u`).
- **Iteration:** 3.14.
- **Record stamps:** all three records current (`3.14`); CONVERGENCE.md
  model stamp `claude-opus-5` matches the 04-CONVERGE.md pin;
  RESOLUTION.md model stamp `claude-fable-5` matches the 05-RESOLVE.md
  pin. No record failures.
- **Central claim:** the anchor free zone — `2^(d_r+O_r) <= 3^(O_r)(M+1)`
  at every odd time of every positive orbit (composition of L308(TL3)
  and L521's LOCK, both tier 1) — and its subsumption verdict: every
  14/41-strip anchor (`2^d <= 3^O`, `3^(41O) < 2^(55d)`) has
  `O_r < 55*log2(M+1)/(55 − 14*log2 3)`, so on the residual H1 class
  (O_r → ∞) strip anchors are confined to the opening window and the
  3.14 attack's headline strip theorem adds nothing there — the
  iteration's increment toward L527 is nil (CONVERGE's finding, adopted
  by RESOLVE, the steer's fulcrum).
- **Verdict: SURVIVED** — not refuted by this pass. (1) The free-zone
  derivation and the window constant re-derived by hand at this seat,
  independently of both records. (2) Fresh census, my own
  implementation from the displayed rules, on seeds 200,001–240,000
  (300 steps; a range no prior battery used): 1,668,342 free-zone
  checks, ZERO violations; 10,797 strip positions, window inequality
  `2^(55O) < 3^(14O)(M+1)^55` violated ZERO times. (3) Adversarial
  anchor-restricted hunt on the same range: 123 late strip anchors,
  ZERO seeds with two — claim 3 as stated survived the refutation
  attempt. (4) The positive-wrap transport coverage gap CONVERGE §11
  flagged is now closed freshly: 6,534 transport checks by direct
  T-iteration, 2,568 positive-q cases, drop-wrap mutation fired
  2,568/2,568.
- **Audit finding (precision, binds the filings):** the free zone's
  window bounds O_r, NEVER clock time — my fresh range has 123
  late-in-clock-time strip anchors and 12 seeds with two late strip
  POSITIONS (mid-run crossings, outside claim 3's anchor quantifier)
  on convergent orbits just past the bit boundary. Any filed text
  saying "no late strip anchors at all" without the O-window
  qualification overstates; the residual-class conclusion is unaffected
  (divergence forces O_r → ∞). The staged drafts' language is checked
  against this at filing.
- Audit artifacts: `tmp/review_3_14/audit_free_zone_and_wrap.py` +
  `audit_anchor_strip.py` (printed outputs read at this seat).

## 3.15

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-31T12:01:16Z (`date -u`).
- **Iteration:** 3.15.
- **Record stamps:** all three records current (`3.15`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (standing schema gap, recorded again by
  CONVERGE §0). No record failures.
- **Central claim audited:** the CONVERGE-authored reach-cell core the
  staged lead leans on — Lemmas A–C (score normal form; eventually-pd
  residues by lexicographic slope conditions; clearance in closed form
  `Q = σ*(s)n + τ*(s)` with `σ*` slope-only), THEOREM R (R.1: DIV\* ⟺
  `3^A > 2^{A+C}`; R.2: H1 ⟺ `σ*(s) > 0` at every eventually-pd
  residue, via L577(E) tier 1), the density corollary
  (`γ = rate/(1+rate)`; reach window `log_3 2 < ρ < 1/(λ(1−Γ_ℓ))`), and
  the NO-CANCELLATION THEOREM (`ℓ` = the naive orbit count,
  unconditionally). Chosen because it is the least-passed load-bearing
  cluster (one non-author pass — RESOLVE; machine evidence stopped at
  `K ≤ 3`) and the filing, the density-window headline, and the
  priority-8 breakthrough radio all lean on it.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a
  tier. Reason: (1) hand re-derivations at this seat — the density
  algebra whole (`γ = 1 − M/(λA) = 1 − 1/(λρ) = rate/(1+rate)`;
  `γ < Γ ⟺ rate < Γ/(1−Γ) ⟺ ρ < 1/(λ(1−Γ))`; width `(1/λ)Γ/(1−Γ) ≈
  1/(2λℓ)`; DIV\* left endpoint `ρ > 1/λ`), and no-cancellation Step 3's
  closing inequality (`max_H W − max_L W ≥ 1 − B > −B`). (2) The fresh
  refutation computation on ground NO prior battery covered — period
  K=4 (all sweeps stopped at K ≤ 3): my own independent implementation
  from the records' STATED formulas, complete brute force from raw
  cumulative sums with exact quadratic-envelope horizons
  (`tmp/review_3_15/audit_k4_reach.py`, sha256 `70b817db…`; output
  `audit_k4_reach_out.txt`, sha256 `c2543756…`, printed `K4 AUDIT
  RESULT: GREEN`): 260 schedules (6 structured + 254 seeded-random),
  145,600 anchors — Lemma A 0 mismatches; Lemma B pd-residue sets =
  brute force at every tested late period, condition (ii) BINDING on
  53 schedules; Lemma C clearance values exact, σ* increments exact;
  R.2 verdict = raw clearance trend on 260/260 (including genuine
  H1-failures); R.1 20/20 both regimes; NO-CANCELLATION: 0 vanishing
  orbits with the ℓ-histogram running to ℓ = 8 — beyond every prior
  sweep's range; mutation controls fired (κ-perturbation 260/260,
  σ*-bump 208/260, certificate flip). (3) VW usage: CONVERGE re-read
  the primary scan page-by-page and RESOLVE re-read it independently;
  I spot-checked their agreement on `Γ(l,σ)`'s formula and the
  `δ(2)=1` term against both records (consistent verbatim; the
  conditionality is carried in every staged sentence).
- **Upstream chain state:** ATTACK's five claims (C, V, F3, F4,
  computation) all HELD by CONVERGE with three framing repairs staged
  (ℓ-minimality caveat; denominator-dominant row EMPTY; effective
  mutation count 15 not 22) and one honest downgrade (Claim R's
  membership-currency sub-claim — discharged on the collapsed class by
  R.1/R.2); RESOLVE reproduced all 8 machine legs byte-identically
  from digest-verified copies, hand-walked the whole chain, re-read VW
  pages itself, found and RESOLVED the one disagreement (CONVERGE's
  census/window numbers had no producing artifact — RESOLVE's
  independent checker reproduces (3246, 219, 3027, 1464) exactly and
  is now the artifact of record), and closed the tie branch (380 tie
  schedules, 14,391 anchors, 0 mismatches). Breakthrough grading:
  BREAKTHROUGH CANDIDATE per the plan's pre-committed criterion,
  priority-8 radio 384963D7 fired at RESOLVE with honest rungs
  (candidate proof, tier 0, conditional on VW 1989; not a kill).
  No disagreement between any two seats survives unresolved.
- Audit artifacts: `tmp/review_3_15/audit_k4_reach.py` + output (read
  at this seat, printed lines quoted above).

### Fingerprint addendum (3.15 — computed at COMMIT; honesty note)

- **Operational record:** the REVIEW session ended after the filings,
  label corrections, memory fold, and post-mortem were all on disk but
  before the token was computed (its background gate battery died with
  the session; its log's final aggregate line read `ALL CHECKS PASSED
  (92 checks)`); the MANAGE seat then executed steering only (steward
  start + spawn, docket staging, radios, memory) — no tracked-page
  writes — and its battery re-run also died at the session boundary
  mid-leg. Per the 3.6–3.8 precedent the token below was computed at
  COMMIT, after ALL claim-bearing writes of the iteration and before
  the commit moves the surface. One tracked file in the surface is
  other-estate battery churn, not this iteration's authorship:
  `math/g2_divergence/z/L583_.../evidence/out/results.json` (g2
  evidence output regenerated by gate batteries; modified since before
  this iteration opened; committed outputs carry zero evidentiary
  weight). This iteration does not finish, so no finish gate reads
  this entry; the full filed surface gets its fresh REVIEW at 3.16 per
  the stale-review rule.
- **Audited-state token:** `714d046c40e4fcf71e60d70b93a7d16c41da032e`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time: `tools ledger --check` clean (only the L580 row
  regenerated, per the countersign repair); `tools reflint` clean
  (the duplicate-slug and dangling-link findings resolved by the
  rename + link-row fix); `wiki update`/`lint` green on math (advisory
  notes only) and memory; `lint.sh` exit 0; the REVIEW-session battery
  aggregate printed `ALL CHECKS PASSED (92 checks)` before the session
  boundary (the two later full re-runs died at session ends mid-run —
  operational, not a red leg; no leg printed a failure in any run).

## 3.16

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-31T14:59:14Z (`date -u`).
- **Iteration:** 3.16.
- **Record stamps:** all three records current (`3.16`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (standing schema gap; CONVERGE recorded the
  attribution honestly — codex seat per the pinned profile, cost/
  duration matching the codex row shape). No record failures.
- **Central claim audited:** RESOLVE's own W3.1 + W3.2 — the
  iteration's least-passed load-bearing cluster (RESOLVE-authored,
  zero non-author passes; the priority-8 radio, the staged P6/P7
  filing, and the family-closure headline all lean on it): **the H1
  boundary of the R1 family** — for every positive `(d0,g0,c,h)`,
  `WordH1(v) ⟺ 3c > 2h` against the kernel `WordH1` of
  `Collatz.L601` (unconditional, elementary) — and **the R1-family
  TIF*_min closure** — `WordH1(v) → ¬HasFiniteBinarySupport(ν(v))`,
  conditional on Rochev 2011 Thm 1.1 (UNVERIFIED-IMPORT, statement
  primary-verified at three seats) and R1(a) (frozen tier-0 carrier).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a
  tier. Reason: (1) I re-derived the boundary theorem's chain
  independently at this seat — Lemma 1's run-start domination
  (within-run positions lose 3 per step against the +2j budget; gap
  positions
  have depth 0), Lemma 2's finite decision window (my own difference
  computation `φ_k(m+1) − φ_k(m) = 3c − 2(D_m + G_m)`, strictly
  negative for `m ≥ m°`, so the brute-force range through block `M+1`
  plus the checked `φ_k(M+1) ≤ 3δ` dominates every later position),
  Proposition 3's run-position interval law by my own algebra
  (`s[i+1] − k = δ + G_i`, so `φ_k(i+1) ≤ 3δ ⟺ 5δ ≥ 3D_{i+1} − 2G_i
  = (3c−2h)i + (3d0+3c−2g0) = τ_i` — exact match) and the gap law
  `2ω ≥ 3D_{i+1}`, and Theorem 4's two directions (forward: pd depths
  `≥ ⌈τ_i/5⌉ → ∞` plus run-start non-vacuity from the m=1 condition
  `3c ≤ 2(d0+g0) + 2(c+h)i`; reverse: `τ_i` non-increasing at
  `3c ≤ 2h` gives bounded-depth pd witnesses in every late block).
  (2) Fresh re-run from a digest-verified copy (sha256 `77fd1770…`
  matching `tmp/resolve/SHA256SUMS`; my copy `tmp/review_3_16/`):
  printed `RESULT: PASS (20418 checks, 0 failures, mutations all
  fired)` — H1a 20,121 definitional-vs-closed positions, H1b 240
  interval laws, verdict ⟺ `3c > 2h` at 16/16 grid points spanning
  all three regimes, all four mutation controls fired — every number
  matching RESOLUTION.md verbatim. (3) W3.2's composition walked: the
  `3c ≤ 2h` half is vacuous by W3.1; the `3c > 2h` half consumes the
  whole-quadrant irrationality (claim 1 + N5a, both verified by two
  prior seats and their decisive rational chain re-done by hand here:
  `(7/8)/(29/54) = 189/116`, `945 > 928`, `3^5 < 256`), and
  `finiteBinarySupport_iff_exists_nat` puts finite support inside `Q`.
  Conditionalities carried verbatim in every staged sentence checked.
  Honesty note carried to the filing: W3.1's machine leg verifies the
  closed-form laws at finite blocks; the `∀`-quantifier rides the hand
  derivation — `Candidate proof` is the correct rung, not `Proved`.
- **Cross-seat disagreement adjudicated (the radio):** CONVERGE
  recorded that a p8 would misrepresent; RESOLVE fired p8 `911A9A01`
  per the plan's PRE-COMMITTED criterion with every deflation CONVERGE
  named carried in the body. Ruling: RESOLVE was right on process (the
  bar was pre-committed exactly so no later seat re-grades it) and
  CONVERGE right on substance (breakthrough-of-kind flag NONE stands in
  both records; the radio is the numeric criterion's signal, honestly
  deflated). Residue for the filings: the tape-form frame (N5) is the
  filing frame; no novelty language for the instrument (Rochev 2011 IS
  the print — the route's survey line falls); increments stated
  exactly (low sub-corridor + the off-corridor H1 band `log₂3 − 1 <
  h/c < 3/2`).
- **Upstream chain state:** ATTACK's six claims — 1, 3, 4, 5, 6 HELD
  by CONVERGE (1 and 6 at Candidate proof conditional on the Rochev
  import + frozen R1(a); 3/4/5 at Computational evidence with the
  KRVZ-endpoint plan-input correction CONFIRMED at 60 dps), claim 2
  DOWNGRADED to Partial result (structural: Rochev §4 Lemma 4.1 and
  Prop 6.1 are imports — exposition, not a second proof). CONVERGE's
  own N1–N5 (perimeter `s ≤ 2`/`m ≤ 2`; the period-`p` bridge `2p`
  points; the graded reach law; encoding robustness via Rochev Remark
  1.1; the DIV*-free reframing against L687 with the low band that
  fills the corridor as `p → ∞`) all at Candidate proof, with N5c
  posed open. RESOLVE spot-checked CONVERGE (7/7 digest-matched
  re-runs, 4/4 byte-identical JSONs), walked the Rochev specialization
  from the primary page images itself, answered N5c (W3.1/W3.2),
  re-checked R1(a) with a third independent implementation at fresh
  points mod 2^300, and made the owed VW 1989 primary retrieval (SATZ
  statement fidelity CONFIRMED; R1(b)'s recorded reading exact; the
  measure-strength regression now primary-verified on both sides). No
  disagreement between any two seats survives unresolved except the
  radio ruling above, settled here.
- **Intake noted (child-authored, provisional; grading is MANAGE's):**
  verify_unlock_wave's mid-flight verdicts now cover ALL FIVE docket-#9
  rows REFUTED-AS-STATED (L600UNLOCK, LIFTBIT, SURPLUS, THETA at
  root-trigger, BANDFLOOR; spare L610 also refuted at artifact level) —
  the freeze on the five row homes stands; NOTHING in this iteration's
  chain leans on any of them (the plan's fence held, verified by both
  detached seats' records). verify_ls2021_audit's verdict landed:
  GAP-AT-REAL-TO-2-ADIC-APERIODICITY — the embargo held; the root relay
  rides this REVIEW (owed by the 3.15 plan the iteration it lands).
- Audit artifacts: `tmp/review_3_16/r1_word_h1_boundary.py` (digest
  match printed above) + its printed PASS line, read at this seat.

## 3.17

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-31T18:33:40Z (`date -u`).
- **Iteration:** 3.17.
- **Record stamps:** all three records current (`3.17`); CONVERGENCE.md
  stamp Claude Opus 5 and RESOLUTION.md stamp Claude Fable 5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model column (standing schema gap, carried as unknown in
  both detached records). No record failures. (One operational note:
  the first CONVERGE session died on an agent error, exit 143; its
  partial was archived unadopted and the second session re-ran whole —
  consistent with the step canon.)
- **Central claim audited:** RESOLVE's own **pd decision horizon lemma
  + corollaries (a)–(d)** — the iteration's least-passed load-bearing
  object (RESOLVE-authored, zero non-author passes; three staged
  filings lean on it: the deficit_correlation_closure obligation
  discharge, the door-bar pre-kill amendment, and the repair of
  CONVERGE §17's open question): for integer `y ≥ 1`, `y+1 = 2^L·H`
  (`H` odd), a pd violation at offset `k ≥ 1` forces
  `2·32^k ≤ 27^k·H³`, hence `k < 12.2394·log₂H`; corollaries: H = 1
  sites pd unconditionally; the decision form at `K*(H)`; the
  word-window surrogate `W* ≈ L + 20·log₂H`; the Z₂-falsity fence.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a
  tier. Reason: (1) I re-derived the full proof independently at this
  seat — the violation as the integer inequality `3a ≥ 3L + 2k + 1`;
  the kernel clock `2^k(T^k(y)+1) ≤ 3^k(y+1)` (read against
  `two_pow_mul_iterate_add_one_le` in `Statement.lean` per RESOLVE's
  §3.1, whose reading I spot-checked); cubing and cancelling `2^{3L}`
  to `2^{5k+1} ≤ 27^k·H³ ⟺ 2·32^k ≤ 27^k·H³`; the H = 1 branch
  unsatisfiable for every `k ≥ 1`; the decision form from monotonicity
  of `(32/27)^k`; the window form's letter-budget argument (depth at
  offset k reads as the 1-run length, terminating within
  `k + a_max(k)` by the same clock); and the Z₂ fence (cylinder
  refinement by `1^M` breaks any finite-window certificate — the
  warrant is positivity + the Archimedean clock, not any cylinder
  identity). Every step holds; the constant is the kernel's own
  `3³ < 2⁵` localized, and `3/log₂(32/27) = 12.2394…` checks.
  (2) Fresh re-run from a digest-verified copy (sha256 `49191955…ceea`
  matching `tmp/resolve/SHA256SUMS`; my copy `tmp/review_3_17/`):
  printed `PASS`, exit 0, every count identical to RESOLUTION §4.3 —
  5,250,639 sites, 2,675,491 violations all satisfying the exact
  certificate, 4,771,448 fitted `K*`-windows with decision agreement at
  ALL (2,464,599 pd / 2,306,849 non-pd), 2,403,962 H = 1 sites all pd,
  max K* 265, slack ratios 0.102936/0.106557 at seed 2553. All three
  mutation controls fire in my scratch at their named laws (exit 1:
  `A/certificate` seed 1 t=1 k=1 H=3; `B/decision-agreement`;
  `a/H1-never-pd`). The `H²`-shrink non-firing mutation is honestly
  recorded as a slack measurement, not gating.
- **N1 hand-check (movement-two spot of RESOLUTION's §2 confirmation of
  CONVERGE):** `δ(0100)`: recursion gives −1, −3, −7, −15; closed form
  `K₀ = 2⁰·3¹ + 2²·3⁰ + 2³·3⁰ = 15` — matches `δ = −K₀` exactly, the
  attack's 6375 witness tuple `(h,b,K,δ) = (4,1,2,−15)` consistent.
- **Upstream chain state:** ATTACK delivered the pose honestly as
  Partial result — leg 4 resolved as the wall 4(c) with the recurrence
  exact (Claims 1–3), the no-go scoped (Claim 4), both plan sub-classes
  refuted by the inhabited L614 linear ray (Claim 5), and the
  partial-theta address as equivalent formulation (Claim 6). CONVERGE
  (second session) HELD all six at Candidate proof, reproduced the
  driver byte-identically from digest-verified bytes, ran the plan's §2
  kill tests (carry-collapse fires ON the object — leg 4(c) is the
  report of that firing; free-zone: integrality freezes the seed-class
  currency; 3.12 distinction held for the product, dissolves one step
  past it), and authored N1–N5 (zero-carry `δ = −K₀` with positive-term
  recurrence; totalisation over the full pd stream incl. 42,682 nested
  pairs; the valuation law `L' = v2(3^{L+b}H + K₀(v)) − h`; the
  UNVERIFIED-IMPORT vacuity pricing; coordinate exhaustion — one degree
  of freedom, with §17's bounded-look-ahead precision). RESOLVE
  spot-checked CONVERGE (byte-equal digests, re-runs matching all
  counts), walked N3 and N5 at full depth (no gaps; §17's subtlety
  confirmed load-bearing), and authored the horizon lemma audited
  above, repairing §17's "I do not know whether it exists" with a
  tracked, exact inhabitant. No disagreement between any two seats
  survives unresolved; both seats and this one concur: breakthrough
  flag NONE, no mint this iteration.

### Fingerprint addendum (3.17 — computed at COMMIT; honesty note)

- **Operational record:** the REVIEW session ended with the gate
  battery running in background and this addendum unwritten (the
  3.6–3.16 precedent); MANAGE executed steering only (child seeds,
  node memory, radios — no claim-bearing writes). The battery needed
  three overlapping runs in the identical tree state plus a
  remainder pass at COMMIT (each background run died with its parent
  session): run 3 closed the global gate phases green (ledger; wiki
  update+lint on math/wiki/helm; ledger --check; reflint; display
  extinction passed) and evidence legs 1–53; the COMMIT seat re-ran
  the cut leg (ess_sunit_window_kill, exit 0) and the eight
  never-started legs (moved_corner, parity_quota, L684–L689 tape
  shells — all exit 0): **all 62 touched evidence legs green.**
  Foreign-estate byproducts of the battery's leg runs were removed
  before this token (L393 wave_minima_probe_output run products +
  index churn reverted; L528 hecke probe_output churn reverted and
  escape_time main.out deleted — the illegal-output-home defect is
  flagged to the owner, radio 27EA224B). The token below covers the
  surface the 3.17 commit lands, including the battery-regenerated
  theta output JSONs (elapsed-seconds churn only, verified by diff at
  REVIEW). This iteration does not finish, so no finish gate reads
  this entry; the full filed surface gets its fresh REVIEW at 3.18
  per the stale-review rule.
- **Audited-state token:** `156af147ad298f757a7499c7f55407efb9515057`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 134.1

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-31T23:17:42Z (`date -u`).
- **Iteration:** 134.1 (pre-pause 3.18 ≡ 134.1; cadence mapping recorded
  in the 134.1 plan §0).
- **Record stamps:** all three records current (`134.1`); CONVERGENCE.md
  stamp Claude Opus 5 and RESOLUTION.md stamp Claude Fable 5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's activity row
  carries no model field (CONVERGE §header: attribution UNAVAILABLE from
  the sanctioned source — recorded as the standing schema gap, not
  asserted either way). No record failures.
- **Central claim audited:** RESOLVE's own **escape-(ii) pricing wall**
  (§5 of RESOLUTION.md; staged draft 07) — the iteration's least-passed
  load-bearing object (RESOLVE-authored, zero non-author passes; the
  door's routing correction, the successor-demand pricing, and the next
  pose all lean on it): at a block `(d,g,d')`, failure of `r ≥ 2^{g+j}`
  is exactly the integer event
  `m·2^{g+d'} − ρ·3^d = 2^g − 1` (odd `ρ < 2^{g+j}`, `m ≥ 1`), whose
  archimedean form `Λ = ln(m/ρ) + (g+d')ln2 − d·ln3` has smallness
  `Θ(d)` bits while every ρ-regime carries a non-{2,3} coefficient of
  height `Θ(d)`; hence every fixed-C Matveev-shape bound
  (`exp(−C·h·lnB)`) fails beyond an explicit crossover
  (budget/required → C(β+c)lnB/(α+c) → ∞), the two-log route is worse by
  a factor d, **L328/Rhin's integer-coefficient form never applies**,
  and a lnB-free Lang-quality bound WOULD exclude at every depth — the
  saturation demand is digit-level or Lang-quality input, never
  L328-shaped.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived the wall independently at this seat — the
  reduction (*) both directions (odd least residue + positivity gives
  `m ≥ 1`; conversely (*) pins `ρ = r`), the Λ-window
  `0 < Λ = ln(1 + (2^g−1)/(ρ3^d)) < 2^{−(αd−g+log2ρ)}`, the bulk
  height/budget asymptotics (my own arithmetic: required ≈ `(α+c)d·ln2`,
  budget ≈ `C(β+c)d·ln2·lnB`, ratio → ∞ by the lnB factor), the Rhin
  inapplicability (Λ's `ln(m/ρ)` term is not an integer coefficient on
  `(1, ln2, ln3)` and (*) cannot be rearranged to one — `m/ρ` has
  arbitrary prime factors at height Θ(d)), and the Lang counterpoint
  arithmetic re-checked on all three schedules (bulk: `2β+c < α` at
  (0.725, 0.5, 0.12) all < 1.585; ρ=1 corner: `α < 2R+β` holds for
  every R ≥ 9/8). Every step holds; the wall is a pricing statement
  about instrument SHAPES (it does not assert (*) occurs), and the
  draft states it exactly so. (2) Fresh re-run from a digest-verified
  copy (sha256 `2666f150…de19` = tmp/resolve/SHA256SUMS row; my copy
  `tmp/review_134_1/`): printed `ALL GATES PASSED`, exit 0, w_R/ATS/
  (3/2,1/20) in-range and witness rows all gated (w_R bulk d=42508:
  required 72690 < C=1 budget 198737; Lang C=2 budget 36134 < required);
  all three mutation controls fire exit-1 on live asserts
  (`drop_alpha_term`, `rhin_applies_c200` on the Lang gate at d=8;
  `integer_coefficient_height` on the bulk gate at d=533 — matching
  RESOLUTION §5's recorded crossover).
- **Movement-two spot of RESOLUTION.md (the provenance discharge):** its
  §4 verdict — w*/w_R reconstructions bit-identical to the corpus
  builders, bridge-page δ series reproduced — re-confirmed against the
  corpus directly: the bridge page line 239 carries verbatim
  `δ(t_i,L_i) = −17, 1, 57, 192, 491, 1125, 2435, 5105, 10505`, equal to
  provenance_check.json's `wstar_9anchor_deltas`, and
  `deltas_match_bridge_page: true` with `wR_attack_prefix_matches: true`
  read from the JSON this session. CONVERGE's §4.4 conditionality is
  genuinely discharged; the ceiling wall is about the corpus's w*.
- **Upstream chain state:** ATTACK delivered the pose's Land branch
  whole (the toll-transfer seed-lift law; the lift dichotomy; the
  adjacent-gap lemma with its general-U refutation disclosed; the
  ATS0/ATS2 family theorem reaching `β(N)→∞` at candidate rung; the
  parametric wedge; machine leg with 3 firing mutations). CONVERGE
  reproduced the leg byte-for-byte, wrote an independent harness (C1–C10;
  the load-bearing C9: 40,077 real orbit block-pairs, 28,267 toll-active
  floors, ZERO violations), HELD claims 1–4 at candidate rung,
  DOWNGRADED claim 5 to proof-sketch-with-named-gaps (effective `d_0`
  undischarged; early-block DIV* unhandled), verified the lens/fences
  (the pre-kill does not fire — the escape is the door's own licensed
  (i)), and authored the deficit criterion (§4.2), the w_R firing
  measurement (§4.3), the fixed-look-ahead ceiling wall on w* (§4.4,
  multi-block escape = re-buying the cylinder identity), the
  single-window size lemma (§8.1), the size-argument wall (§8.2 — the
  134.1 wedge is EXACTLY the j=0-pays region), and the priced demand
  ledger (§8.3 — w_R needs c=0.125 with ~10× observed slack). RESOLVE
  spot-checked CONVERGE (byte-equal digests, identical printed output),
  walked claims 1–4 and CONVERGE §4.2/§8.1/§8.2 independently at full
  depth, CLOSED both provenance gaps in the corpus's favor, found the
  criterion-probe verdict mislabel (not rung-moving; caveat rides the
  filing), settled the mint question (L604 as staged; L605 RESTRICTED —
  the packet's parametric text would enter above its verified rung),
  and authored the wall audited above. Process facts of record:
  ATTACK's p8 radio preceded its chain's verification (content
  correctly scope-hedged; CONVERGE corrected the `47D1323B`
  overstatement on the wire, `5C70EDB5`); the criterion-probe
  calibration under-reports on short builds. No disagreement between
  any two seats survives unresolved; breakthrough flag: CONVERGE's §5.1
  lead finding (first instrument beating the closed archimedean channel
  inside the sub-critical region) is confirmed and files loud at
  candidate rung — not a kill of L527, and never claimed as one.

### Fingerprint addendum (134.1 — computed at COMMIT; honesty note)

- **Operational record:** the REVIEW session ended with the gate
  battery running in background (the 3.6–3.17 precedent); MANAGE
  executed steering only (census, retirement, mint grants, radios,
  memory — no claim-bearing writes). The COMMIT seat closed the
  battery: battery2's global phases all green (math/wiki/helm lint,
  ledger --check, reflint, display extinction passed) + evidence legs
  1–26 green (including BOTH new mint legs L604/L605 with firing
  mutations); the COMMIT seat re-ran the remaining 53 legs green
  (chunks recorded in tmp/review_134_1/battery2_remainder.log).
  **One leg did not complete: ess_sunit_window_kill (L528, g2p
  estate, unchanged this iteration, green on the 3.17 battery of
  record)** — it exceeds the 10-minute seat limit under sibling-fleet
  CPU contention (two concurrent sibling batteries); booked as the
  battery debt the next iteration's battery covers, never left
  running past iteration end. So 79/80 touched legs green this
  iteration + all global gates green. Foreign-estate byproducts of
  the leg runs were removed before this token per the 3.17 precedent
  (tschakaloff output elapsed-seconds churn ×2 reverted; L528 hecke
  probe_report churn reverted — the illegal-output-home defect
  remains flagged to the owner; untracked L315 keyhole
  mutation_results.json deleted). The token below covers the surface
  the 134.1 commit lands. This iteration does not finish, so no
  finish gate reads this entry; the full filed surface gets its
  fresh REVIEW at 134.2 per the stale-review rule.
- **Audited-state token:** `736fa797b8cae73aa85db6dc9dc260fbcae444d9`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 134.2

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-08-01T02:31:30Z (`date -u`).
- **Iteration:** 134.2.
- **Record stamps:** all three records current (`134.2`); CONVERGENCE.md
  stamp Claude Opus 5 and RESOLUTION.md stamp Claude Fable 5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). ATTACK's summary carries the
  iteration stamp; its step pin is `codex / gpt-5.6-sol` (the summary
  itself bears no model field — the standing schema shape, recorded by
  both detached seats). No record failures.
- **Central claim audited:** the iteration's least-passed load-bearing
  object — **RESOLVE's settled L601 filing texts** (zero non-author
  passes on the settled deltas: the cross-note's seed-0 exclusion, the
  card's H1-alone Consequences display) **together with the kernel
  package they stand on** (ATTACK's family-(10) pins `wB_not_pd`/
  `wB_wordH1`/`wB_divStar`/`wB_injective`; CONVERGE's N1–N5 in
  `VacuityHarmless.lean`, headlined by
  `l527_iff_tifStarRecurrent` — the convention-inertness discharge the
  F12 directive's repair list gates on).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) I re-derived the seed-0 exclusion independently at this
  seat — `ν(w) = −Σ_{w_k=1} 2^k 3^{−O_{k+1}}` with every 3-power a
  2-adic unit, so a first one-letter at `k` gives that term valuation
  exactly `k` and every later term valuation `> k`; the ultrametric pins
  `v₂(ν(w)) = k < ∞`, the empty sum is the only zero (the all-even
  word), and the all-even word fails DIV* (`P_N = 2^{−N}`) and every
  corner hypothesis — the cross-note's nonnegative-vs-positive bridge is
  sound and the (★) wording matches L601's actual
  `¬ HasFiniteBinarySupport` conclusion. (2) The card's Consequences
  passage read in the settled bytes: the H1-alone form is introduced as
  an EQUIVALENCE ("TIF* is equivalent to the H1-alone form"),
  kernel-pinned to `l527_iff_tifStarMinimal`, with the false
  arbitrary-word implication explicitly fenced by the family-(11)
  witness and the natural-realizer spend named at the right step —
  never presented as a held theorem. (3) Fresh computation, my own
  hands: `ReviewCheck134_2.lean` (written fresh this seat, NOT
  CvVacuityCheck/RsCheck) in the settled-bytes clone
  `tmp/resolve/work/rs_lean` — five restatements elaborate (the
  L527 ⟺ recurrent-TIF* bridge with the hypothesis class fully
  unfolded; the definitional inertness iff; the Cantor certificate as
  one term; outright pd-freeness; N4's boundary rigidity), exit 0, and
  all 11 `#print axioms` rows print exactly
  `[propext, Classical.choice, Quot.sound]`. (4) Subject integrity: the
  clone's four Lean files byte-match the promote tree and FILING_MAP's
  recorded digests (4/4). (5) The vacuous-nontriviality trap checked:
  the iff's right side is equivalent to the OPEN `Collatz.L527.
  statement` (claim count 29 unchanged across every gate run), and the
  recurrent hypothesis class is inhabited (all-ones word: every
  position depth `⊤`, pd outright) — the equivalence is between two
  live statements.
- **Upstream chain state:** ATTACK delivered the pose whole (A1–A4
  candidate proofs + computational leg with firing mutation; B1 the
  two-shell grade at ADOPT-GATED with the stronger same-quantifier
  reading honestly FAILED); CONVERGE held every attack claim (A3
  reproduced byte-identically; the fidelity gate walked verbatim) and
  authored N1–N5 with its own adversarial self-check and the
  subsumption honesty note (enemy-class content strictly weaker than
  `tifStar_iff_canonical` — the value is fidelity pins, not reduction);
  RESOLVE verified everything its filing texts stand on at full depth
  (kernel restatements via RsCheck, line-by-line walks of both modules,
  gate re-runs with all mutations firing), executed both CONVERGE
  repair recommendations, ruled NO MINT with the consumption trigger
  recorded, and closed the seam pre-audit (manifest delta = exactly two
  module lines; audit PASS in clone). Zero unresolved disagreements
  between any two seats. Breakthrough flags: NONE at all three seats,
  concurred here — this is a gate repair (the fidelity2 defect's repair
  list answered clause by clause), not a mathematical advance on L527;
  filing it louder would be inflation.

### Fingerprint addendum (134.2 — computed at MANAGE; honesty note)

- **Operational record:** the REVIEW session ended with the gate battery
  running in background (the 3.6–134.1 precedent); the battery died at
  the seat teardown at 28/82 legs. MANAGE completed it in foreground
  chunks: **82/82 touched evidence legs green, zero failures**
  (REVIEW's log through leg 28 including both new legs; MANAGE's
  legs_manage.log for the remaining 54 — 134.1's ess_sunit battery debt
  cleared in course), global gates green at the battery head and re-run
  at REVIEW post-filing. Foreign-estate leg byproducts removed before
  this token per the 134.1 precedent (tschakaloff output churn ×2,
  L528 hecke probe_report churn reverted; untracked L315 keyhole
  mutation_results.json deleted). MANAGE's claim-bearing writes: NONE
  (steering, spawns, memory, radio only; the verify_reach_wave merge
  brought only its own node estate, outside this token's surface). The
  token covers the surface the 134.2 commit lands.
- **Audited-state token:** `27eaa19d991ce691d4c41dc76495f63a071b2ff1`
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 134.3

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-08-01T05:47:10Z (`date -u`).
- **Iteration:** 134.3 (the wind-down drain iteration — adjudication of
  the five mint_recycle refutation flags, docket #10/#11 repair staging,
  estate closeout).
- **Record stamps:** all three records current (`134.3`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session from
  `steps/04-CONVERGE.md` / `05-RESOLVE.md`). CONVERGE recorded a dead
  first attempt (exit 143) archived unadopted; the live record is the
  complete second run. No record failures.
- **Central claim audited:** RESOLVE's own §2.3 cluster — the
  least-passed load-bearing object (RESOLVE-authored, zero non-author
  passes;
  the door/route census repair text promote/06 leans on it directly):
  the RECOVERED binding semantics of the rank-1 door's score-telescope
  census (binding ⟺ `2h > 3(L'−1)`, the unique candidate reading
  reproducing the filed 39,299 on the filtered stream), the full-stream
  recount (72,630 boundary pairs; binding 57,506; equality cases 1,575),
  the telescope law verified at every gap anchor on BOTH streams
  (54,423/54,423 filtered and 72,630/72,630 full — the law extends to
  depth-zero-successor pairs, whose gaps host no anchors), the
  Z-identity `Z = v2(3^L·H − 1) = v2(y_{t+L})` at all 72,630 full-stream
  pairs, and the exact decomposition (shared 37,120 with 21,996 binding;
  35,510 depth-0-touching pairs all binding; 17,303 split-away filtered
  pairs all binding: 57,506 = 21,996 + 35,510, 39,299 = 21,996 + 17,303).
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: (1) fresh re-run from a digest-verified copy (sha256
  b5484559…71db4 matches RESOLUTION §2.3's recorded script digest) in my
  own scratch (`tmp/review_134_3/`): exit 0, output **byte-identical**
  to RESOLVE's stored `rs_score_telescope.out`, every count above read
  from MY printed output. (2) The script's gates verified red-capable by
  source read: hard assertions on both stream totals and on the
  Z-identity at every pair, exit 1 on miss; telescope counts honestly
  labeled measurements; the `is_pd` horizon bound's certificate
  arithmetic walked by me (`y+1 ≤ (3/2)^k(x+1)` gives term decay
  `3log₂3 − 5 < −0.244`, so `3000·bitlen − 244k` majorizes `1000·term`;
  decision final when it clears `1000·best`). (3) The decomposition
  arithmetic closes exactly (both partitions of both streams; the 1,575
  equality cases coincide on both streams, consistent with equality
  being impossible at a depth-0 successor where the RHS is −3). (4) The
  uniqueness of the recovered reading confirmed from the battery output:
  m1 = 3,189, m2 = 1,155, reading-B anchored = 54,423 — only m3 prints
  39,299. (5) The derivation notes walked independently: the Z-identity
  is definition-unwinding (`L` odd steps from an exact-depth-`L` anchor
  give `y_{t+L} = 3^L·H − 1`; `v2` of the first gap value counts its
  leading even steps), and the seed-7 nested counterexample re-done by
  hand (orbit 7,11,17,26: H = 2, H' = 3, filed RHS 6; identity (N)
  `2^{s+L'}H' = 3^s·2^L·H`: 24 = 24 ✓).
- **Upstream chain state:** ATTACK confirmed all five posed flags plus
  the late PDHORIZON decimal flag at pin `aca633b3` (HEAD byte-identical
  on all relevant files), derived the corrected nested identity with a
  1,461,498-pair sweep + firing omitted-factor control, proved the
  depth-zero scope EXTENDS rather than narrows (seed-3 points 8 and 4 pd
  at depth 0 by direct infinite-tail D3 computation), refuted the
  displayed constant `12.2394…` by exact integer-power certificates
  (`12.2392 < 3/log₂(32/27) < 12.2393`; the page's `< 12.24` survives),
  staged all seven tracked-target repairs as a clean patch with firing
  mutation controls, and reached A4 (the L603 2-adic replacement walked;
  adoption staged with fidelity locations). CONVERGE (second run; first
  died unadopted) HELD all seven claims at their stated rungs from its
  own copies and its own independent checker, CONFIRMED the two
  post-ATTACK THETA2 flags by fresh reproduction, found the door-census
  conflation (§10: 54,423 counts pd-anchor pairs, the pd-TIME stream is
  72,630 — a stale scope label that propagated past the staged patch)
  and verified the census predicate on both scopes, and upgraded the
  CARRYSTRIP bracket to true-and-tight (`2^79 < 3^50` true, `2^80 < 3^50`
  false). RESOLVE spot-checked CONVERGE (byte-identical baseline re-run
  from a digest-verified copy), walked claims 1/4/7 at full depth (the
  L603 replacement's boundary-coordinate derivation completed and
  re-derived step by step), settled the two owed door figures (the
  cluster audited above), settled all seven FINAL repair texts, and
  statically confirmed two of the five late THETA2 flags (one recorded
  unverified — another estate's run). Zero unresolved disagreements
  between any two seats; breakthrough flags NONE at all three seats,
  concurred here — the nearest new thing is the steward's 2-adic
  currency change on L603, a lemma rescue, not a door move.
- **Fence check:** no refuted clause consumed anywhere in the chain; no
  mint (L704–L713 untouched); no tracked write by any detached seat
  (`git status` at this seat's open: only the untracked 134.3 plan
  file); the steward's sealed fence held (no radio to it).

### Operational addendum (134.3 — REVIEW death + MANAGE completion; honesty note)

- **Operational record:** the REVIEW session ended after the verdict,
  the filings (docket #11 package, L603 card, door recount + committed
  harness, the four executor packages 6/6+6/6+7/7+A–D with
  demonstrated controls, both OPEN ITEMs, L602 debt, estate map,
  memory fold, post-mortem) and the ledger/reflint/wiki gates — but
  with its background battery run killed at teardown and the
  fingerprint unwritten (the 3.6/3.7/134.2 precedent). MANAGE
  completed the mechanics: swept the two L601 `main.out` battery
  byproducts (+ their auto-added link rows — the PREPARE-134.3
  repair repeated), re-ran the full battery to completion (exit 0,
  zero FAILs, log `tmp/review_134_3/battery_134_3_manage.log`), and
  re-ran wiki update/lint on math to clean (0 issues).
- **MANAGE-seat claim-bearing writes (recorded per the 3.7
  precedent; the full filed surface gets its fresh REVIEW next leg):**
  the docket-#11 grading's three OPEN ITEM filings — L604 card, L605
  card, lift_bit_law_of_record (each an evidence-regating debt with
  exact shape + price, per the ACCEPTED ×5 grading on
  verify_docket_11.md) — plus the memory-side grading record,
  state.md/frontier reconciliation, and this addendum. No other
  claim-bearing surface moved at MANAGE.
- **The audited-state token is computed at COMMIT** (after all
  writes), per the standing precedent; COMMIT re-runs the recorded
  command byte-for-byte and appends it here.

### Fingerprint addendum (134.3 — computed at COMMIT, after ALL writes)

- **Audited-state token:** `bc1f91ab32106471a602b06ecc305fc0285779c1`
  (covers the full 134.3 claim-bearing surface: the REVIEW filings,
  the four executor packages, the MANAGE-seat grading OPEN ITEMs on
  L604/L605/lift_bit, and the byproduct sweep — the state the 134.3
  commit lands).
- **Command as run** (from the worktree root, `NODE_DIR` set to this
  node):

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Gates at token time: the full battery re-run green at MANAGE (exit
  0, zero FAILs, `tmp/review_134_3/battery_134_3_manage.log`);
  `tools ledger` + `--check` green (regenerated after the card desc
  edits); `tools reflint` clean; `wiki update`/`lint` green on math
  (0 issues, advisory notes only) and memory (0 issues); `lint.sh`
  exit 0. This iteration does not finish (three children mid-drain;
  the wind-down's DRAINED protocol governs) — no finish gate reads
  this entry this iteration; the next leg's REVIEW covers any
  post-token settlement per the stale-review rule.
