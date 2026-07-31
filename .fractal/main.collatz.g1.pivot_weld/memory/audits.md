---
name: audits
desc: |
  The review-seat audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict, fingerprint addendum.
tags: []
sources: []
created: 2026-07-31T03:44:10Z
updated: 2026-07-31T03:44:10Z
---

# audits

## 72.1

Model stamp (this session's own identity): Claude Fable 5
(`claude-fable-5`), Claude Code, REVIEW seat.

- Timestamp: 2026-07-31T03:41:21Z (`date -u`)
- Iteration: 72.1
- Central claim: THEOREM FC (the word-level weld certificate: designed
  window + tail with the exact integer crossing makes the designed pd
  anchors unconditionally pd and compliant for every bounded-bitlength
  realization — the no-hijack event as a theorem of the word), with the
  demand laws (DL lower bound, DL-U universal) and the executed frontier
  (V ≤ 21 settled by verified witnesses; V = 22 boundary pinned by
  exhaustive envelope).
- Verdict: **SURVIVED** — not refuted by this pass. Fresh re-run of the
  staged `evidence/main.py` from its staged home, judged on printed
  output produced now: all PASS rows including the mutation controls
  (D−1 breaks compliance; tail-zero removal breaks crossing; corrupted
  residue digit breaks replay), exit 0. All three records carry 72.1
  with model stamps matching the deployed pins (CONVERGE opus-5,
  RESOLVE fable-5). CONVERGE held all five attack claims at stated
  rungs; RESOLVE spot-checked FC with independent code and re-verified
  the witnesses with a fresh implementation, then extended the frontier
  (new maxV = 21 seed 220314533009; V = 22 dry envelope extended).
  This seat's re-run + the two upstream fresh-context passes agree.
- Budget note (honest): this REVIEW ran against a nearly exhausted
  iteration cap (~$4 at step start). The filing landed claim-complete
  (lead page + evidence); the two promote addenda (CONVERGE's FPT
  sections, RESOLVE's frontier extension) are NOT yet folded — they
  defer with exact placement instructions to the next iteration's
  REVIEW pen (see the plan's post-mortem); the full gate suite (wiki update/lint, ledger, reflint, test.sh) is
  deferred to COMMIT's gate run — any failure there blocks the commit,
  not the record.

### Fingerprint addendum (72.1)

- Token: `117afcd5b01c76b2bf5135e3900064b5ee74c940`
- Command (run from worktree root, NODE_DIR=.fractal/main.collatz.g1.pivot_weld/x so ${NODE_DIR%/*} excludes the node tree):
  ```
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.pivot_weld/.fractal/main.collatz.g1.pivot_weld/memory" ":(exclude).fractal/main.collatz.g1.pivot_weld"; git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.pivot_weld/.fractal/main.collatz.g1.pivot_weld/memory" ":(exclude).fractal/main.collatz.g1.pivot_weld" | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 72.3

Model stamp (this session's own identity): Claude Fable 5
(`claude-fable-5`), Claude Code, REVIEW seat.

- Timestamp: 2026-07-31T07:52:59Z (`date -u`)
- Iteration: 72.3
- Central claim: the V ≤ 25 frontier — n25 = 1023186548584017913 (60
  bits) has ≥ 2 post-tape compliant pd anchors at every V ∈ 1..25
  (post-tape pair (60,10,28), (71,10,28)), with V = 26 first unresolved
  (n25's earlier pd anchor (33,25,26) terminates the compliant prefix
  at V = 26 before any post-tape anchor) — plus THEOREM K-path/K-count
  (candidate proofs) and CONVERGE's lead finding (width identity +
  freeze theorem: the guarded rooted reverse tree at the n25 root
  freezes from depth 68; K-count unsatisfiable at that root).
- Verdict: **SURVIVED** — not refuted by this pass. Fresh refutation
  attempt `tmp/review/rv_frontier.py`, my own fourth implementation
  from the definitions only (D3 by the DIRECT attained-max formula,
  never the shared backward recursion; own anchor/prefix logic),
  judged on printed output produced now: prefix at V = 25 is exactly
  [(33,25,26), (60,10,28), (71,10,28)] with the two post-tape anchors;
  prefix at V = 26 empty; monotonicity sweep over V ∈ 1..25 has empty
  failure list; n24 at V = 24 reproduces (56,9,25), (66,9,25).
  RV-FRONTIER: PASS, exit 0, 0.13 s. The freeze theorem's most
  load-bearing argued step (pd-ness of every new odd node in the frozen
  regime: D3(q) = max(3d(q), 3d(x)−2) = 3d(q) both parity cases, and
  clearance inherited 0) re-derived by hand — sound given hypotheses
  measured at m0 = 68. Stamps: all three records carry 72.3;
  CONVERGE stamp claude-opus-5 and RESOLVE stamp claude-fable-5 match
  the deployed step pins. ATTACK activity row: completed, exit 0,
  $18.08. Three prior independent reproductions (ATTACK, CONVERGE,
  RESOLVE) agree with mine.

### Fingerprint addendum (72.3)

- Token: `d3c664474b4abf14b012e391860dbc5c465bed00`
- Command (run from worktree root, NODE_DIR=.fractal/main.collatz.g1.pivot_weld/x so ${NODE_DIR%/*} excludes the node tree):
  ```
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.pivot_weld/.fractal/main.collatz.g1.pivot_weld/memory" ":(exclude).fractal/main.collatz.g1.pivot_weld"; git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.pivot_weld/.fractal/main.collatz.g1.pivot_weld/memory" ":(exclude).fractal/main.collatz.g1.pivot_weld" | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 72.4

Model stamp (this session's own identity): Claude Fable 5
(`claude-fable-5`), Claude Code, REVIEW seat.

- Timestamp: 2026-07-31T10:42:16Z (`date -u`)
- Iteration: 72.4
- Central claim: the V ≤ 26 frontier — n26 = 116243230214582271 (57
  bits) has ≥ 2 post-tape compliant pd anchors at V = 26 (post-tape
  pair (57,11,31), (69,11,31)); n26 ALONE settles every V ≤ 26 (k = 3
  for V ≤ 10, k = 2 for 11 ≤ V ≤ 26); V = 27/28 blocked on this seed
  by the clock-0 anchor of clearance exactly 27 (no refutation); first
  unsettled threshold V = 27 — with the iteration's substantive object
  beside it: B1 (guarded three-lift lower operator, undercount at
  candidate-proof rung, CONVERGE walked all nine steps and held it)
  and B2 (exact validation + certified rational CW enclosures: global
  ρ = [1,1], every pass-carrying SCC strictly subcritical, cap sweep
  rising 0.686→0.811 at R = 12..40).
- Verdict: **SURVIVED** — not refuted by this pass. Fresh refutation
  attempt `tmp/review/rv72_4_frontier.py`, my own fourth architecture
  from the tracked lead's Setting only (DIRECT attained-max D3, no
  backward recursion, no attack/converge/resolve code), judged on
  printed output produced now: n26 V=26 prefix exactly
  [(0,12,27),(33,23,31),(57,11,31),(69,11,31)] with post-tape pair
  (57,11,31),(69,11,31) and terminator (81,11,11); V=27/28 prefix
  empty with first noncompliant (0,12,27); k(V) sweep zero failures
  vs the claimed 3/2/0 pattern over V = 1..30; T^57 and the 36-letter
  designed word (1^11 0)^3 match; controls n25 (V=25 prefix + V=26
  blocker (33,25,26)) and n24 (post-tape pair (56,9,25),(66,9,25))
  reproduce the filed data. RV-FRONTIER-72.4: PASS, exit 0, 0.03 s.
  Stamps: all three records carry 72.4; CONVERGE claude-opus-5 and
  RESOLVE claude-fable-5 match the deployed pins; ATTACK activity row
  completed exit 0 (retry row, $15.20; no model column exists on the
  row — attribution unavailable, recorded by CONVERGE). Three prior
  independent implementations (attack staged checker, CONVERGE
  a1_independent, RESOLVE rs_verify streaming) agree with mine.

## 72.6

Model stamp (this session's own identity): Claude Fable 5
(`claude-fable-5`), Claude Code, REVIEW seat.

- Timestamp: 2026-07-31T14:59:44Z (`date -u`)
- Iteration: 72.6
- Central claim: the V ≤ 27 frontier — n27 = 14083839511624275732040723641
  (94 bits, convergence clock 742) has ≥ 2 post-tape compliant pd anchors
  at V = 27 (post-tape pair (94,10,28), (105,10,28); prefix
  [(54,39,28),(94,10,28),(105,10,28)]; terminator (116,10,4)); this seed
  ALONE settles every V ≤ 27 (k(V) = 4 for V ≤ 3, 2 for 4 ≤ V ≤ 27);
  V = 28 first unsettled, blocked on this seed by the strict-equality
  clearance Q = 28 at its first pd anchor (54,39,28) — no refutation.
  Beside it: the D4 repaired beam statistic + exact V=28 boundary (A2),
  the coded brick + shortest-return-to-h_d kill (A3), the mod-27
  transport lemma (A4), COMPOSE C1 (conditional, hypothesis unmet), and
  CONVERGE's new work (THEOREM A attenuation law, LEMMA B, PROP C,
  LEMMA S1 shielding + exact supply counts + the 2^(V+6) search price).
- Verdict: **SURVIVED** — not refuted by this pass. Fresh refutation
  attempt `tmp/review/rv72_6_frontier.py`, my own SIXTH implementation
  from the tracked lead's Setting only (direct windowed attained-max D3,
  no backward recursion, no code shared with attack/converge/resolve),
  judged on printed output produced now: V=27 prefix exactly
  [(54,39,28),(94,10,28),(105,10,28)] with post-tape pair and terminator
  (116,10,4); V=28 prefix empty with blocker (54,39,28); tape-95 mutation
  leaves k=1; sweep k ≥ 2 exactly for V ≤ 27 within 1..30; T^94(n) and
  the design word (1^10 0)^3 re-derived. RV-FRONTIER-72.6: PASS, exit 0,
  0.02 s. Stamps: all three records carry 72.6; CONVERGE claude-opus-5
  and RESOLVE claude-fable-5 match the deployed pins; ATTACK activity
  row completed exit 0 ($14.87, 2933 s; no model column exists on the
  row — attribution unestablished, recorded by CONVERGE). Five prior
  independent implementations (beam recheck, direct, streaming, CONVERGE
  fresh, RESOLVE fifth) agree with mine. THEOREM A's proof unrolled by
  RESOLVE and machine-checked (0 mismatches over 12 fresh instances);
  LEMMA S1's DP validated against 128 exact orbits 128/128. Two
  mandatory wording fixes (WORDING_FIXES items 1–2) applied at filing
  per the RESOLVE audit; both verified real against the counterexamples
  given in the staged texts.
