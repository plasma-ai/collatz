---
name: audits
desc: Audit ledger — one verdict entry per iteration on the central product
tags: []
sources: []
created: 2026-07-31T19:02:22Z
updated: 2026-07-31T19:02:22Z
---

# audits

***

## Entry

Model stamp: Claude Fable 5 (claude-fable-5), attached AUDIT seat.
Timestamp: Fri Jul 31 20:07:12 UTC 2026
Label: 120.1
Central product: `REPORT.md` L602CARD row (verdict refuted-as-stated on five
surfaces) + preserved harness `harness/L602CARD/` — the detached EXECUTE
seat's (codex gpt-5.6-sol) cold work.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts and fresh re-runs in `tmp/audit/`, printed output read:

- Contract check clause-by-clause: all mandated anchors present (`## Header`,
  `## Independence`, six `## L602CARD …` sections, `## Batch ordering`);
  (b) carries 16 item-by-item verdicts plus the two pointed-elsewhere
  disciplines; verdict word spelled in full; header block and independence
  section complete (four isolation facts as command output, arrivals none,
  subscription check, outbound UUIDs listed).
- Hypothesis-fidelity hunt (the report-killer): the pinned card states
  Lemma C UNFLOORED (`Q = σ*(s) n + τ*(s)`, card `_index.md:95-99`) with no
  `σ*>0` hypothesis, while L577(B) in the pinned ledger defines clearance
  WITH the outer `max(0,·)`. The counterexample schedule `d_i=i+1, g_i=2i+1`
  is a valid member of the card's class (K=1, nonnegative slopes, positive
  runs/gaps, A=1>0); pd-ness follows from strictly decreasing scores per
  L577's pd definition. Arithmetic re-derived by hand at AUDIT:
  R_i=(3i²+i)/2, B_i=−3i²+2i+3, Q_i=max(0,4−i), σ*(0)=−1. The attack is
  faithful to the card as stated.
- Fresh re-runs, exit codes captured directly (not through pipes):
  `disjoint_clearance_counterexample.py` → K1 and K2 both
  `REFUTATION_REPRODUCED=True`, exit 0; control `(1,0,1,1)` →
  `REFUTATION_REPRODUCED=False`, exit 1 (the leg's failing input is real).
  `raw_counterexample.py` → `COUNTEREXAMPLE_CONFIRMED`, exit 0, 9/9
  saturation mutation rejections (2^N−1/−3/−5, N=96,128); `--expect-card` →
  red exit 1. `scope_inventory.py` → exact inventories reproduce
  (162800 raw anchors vs 162393/83215/71648 A/B/C queries, 6 raw probes;
  K4 145600 raw vs 6240/3252/20), `EVERY_ANCHOR_SCOPE_MATCHES_LITERAL=False`;
  the literal "at every anchor of 407 schedules" sentences exist at card
  `_index.md:139,182` and `evidence/_index.md:5,32`.
  `mutation_gate_test.py` fresh in `tmp/audit/` →
  `MUTATION_AUDIT_EXPECTATIONS_MET=True`, `BANNED_MOVE_REPRODUCED=True`:
  five gated mutations RED; census decoration GREEN with
  `CENSUS=(3249,…) match_converge=False` + `CHECKS=all stated checks
  passed`; float-bracket decoration GREEN with `theta_1 in
  (-0.020439613,-0.020438995) printed -0.020440500000 contained=True`
  against the driver's own "all in exact integer / rational arithmetic"
  scope line (`resolve_reach_verify.py:10`; float+2e-6 at `:316`; census
  `n_div += cdiv` at `:391`, `match_converge` absent from `failures`;
  literal `or True` tautology at `:226`).
  `saturation_skeleton_probe.py` → GREEN, exit 0, 119/120/170 wrong-exponent
  controls rejected.
- (e) re-read at AUDIT: parent tip moved between EXECUTE's filing read
  (`846b9ea1…`) and now (`82160817…`), but the consumed rows' columns are
  unchanged — L577 proved|1; L601, L602, L603 proved|0; zero
  `standing: stale` occurrences. EXECUTE's dependency verdict (load-bearing
  L601 at tier 0 fails part (e)) matches the contract text; no dual reading
  required. Blind intact: only the named file was read via `git show`.
- Radio trail verified from `fractal radio sent` metadata: seven
  finding sends (6776BBD1, FFB8CEC6, 483E741A, EC37666F, A991C291,
  8C5F8E09, 8FFAB130) at priority 9 with per-surface subjects, plus the
  PREPARE seed-defect note 0BF3C041 — all outbound; inbox remains 0 total,
  subscriptions empty.
- RECORD.md stamped `120.1`, preflight accepted, closed with
  delivered-vs-open; remaining rows restated (L603CARD, FREEZONE,
  CARRYSTRIP, WELDLOT; spares after). A dead predecessor's same-stamp
  partial was archived under `tmp/execute/prev/`, nothing adopted —
  protocol-correct.

No REFUTED-label correction needed: no tracked text overstates what the
artifacts support (the report's verdict is the steward's own filing, borne
out by its exhibits; no tier asserted anywhere). SURVIVED means "not refuted
by this pass", never "verified" — grading is the commissioning parent's.

Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
hash — the corpus surface outside the node tree carries no diff and no
untracked file, as required; the report/harness live under the node tree,
outside this hash by design). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(run with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave` exported)

***

## Entry

Model stamp: Claude Fable 5 (claude-fable-5), attached AUDIT seat.
Timestamp: Fri Jul 31 21:18:03 UTC 2026
Label: 124.1
Central product: `REPORT.md` L603CARD row (verdict refuted-as-stated on
three surfaces: false Step-2 valuation identity, Step-2 evidence blindness,
load-bearing L601 (e) failure) + preserved harness `harness/L603CARD/` —
the detached EXECUTE seat's cold work.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts and fresh re-runs in `tmp/audit/`, printed output read:

- Contract check clause-by-clause: all six `## L603CARD …` anchors present
  in order between the L602CARD block and `## Batch ordering`; (b) carries
  16 item-by-item verdicts plus the two pointed-elsewhere disciplines;
  verdict word spelled in full; `## Batch ordering` updated with the
  no-citation-cycle reconciliation (card declares no L602 edge; frontmatter
  `depends_on: [L601]` only).
- Hypothesis-fidelity hunt (the report-killer): the pinned card's Step 2
  states VERBATIM that the coincident pair combines to `X_s(1 − 2^{e_s})`,
  "nonzero because `e_s ≥ 1`", "so each level's partial sum is nonzero with
  `v_3 = −max_{level} W_s`" — no hedge — and Step 3 substitutes that
  identity to get `max_H W − max_L W = −B`. The counterexample
  `(a,b,c,e)=(1,1,0,2)` (`d_n=n+1`, `g_n=2`) is in-class (runs ≥ 1,
  gaps ≥ 1, `A=1>0`, period 1, empty prefix). Arithmetic re-derived by
  hand at AUDIT: `q=3/2`, `W=1`, `v_3(X)=−1`, combined
  `X(1−4)=−3X`, `v_3=0 ≠ −1`; the omitted term `v_3(1−2^e)=1` is nonzero
  for every even `e`. The attack is faithful to the card as stated and
  falsifies the filed proof identity (the bare aggregate `−2` stays
  nonzero — the report correctly limits the kill to the proof/evidence
  surfaces, not the bare conclusion).
- Fresh re-runs, exit codes captured directly:
  `step2_valuation_counterexample.py` → `REPRODUCED=True` exit 0; `--e 1`
  control → `False` exit 1 (actual = claimed = −1; real failing input).
  `author_step2_blindness.py` → frozen `analyse((1,),(1,),(0,),(2,))`
  returns `(True, True, 0)` while the identity is false, exit 0; `--e 1`
  → exit 1. Driver code read at AUDIT confirms the diagnosis: lines 61–72
  check raw `−W_s` distinctness only and never evaluate
  `v_3(X_s(1−2^{e_s}))`, while the printed line labels the flag "STEP 2
  violations" and the card's evidence sentence says "the two structural
  steps … swept exhaustively" — the content-scope finding is real.
  `scope_audit.py` → `PRINTED_STEP2_SCOPE_IS_FALSE=True`,
  `SCOPE_AUDIT_EXPECTATIONS_MET=True`; no float/`or True`/uncounted-gate
  site. `disjoint_orbit_oracle.py` → 46,104 schedules, 0/0/0 violations,
  3-adic witness `lhs=rhs=16`, zero-gap control caught (exit 1). Author
  `evidence/main.py` full sweep fresh from frozen bytes → exit 0, exactly
  2,958,876 schedules, three zero counts, green closing line. An
  INDEPENDENT spot mutation authored at AUDIT (vanish counter +1 in a
  scratch copy, small box) → `CHECKS=VIOLATIONS PRESENT`, exit 1 — the
  evidence gates on computed results.
- Mint fidelity of the defect: the source lead's `derivation.md:401-412`
  carries the same combine-sentence and `v_3 = -max_{level} W_s` identity
  — the card inherited the error faithfully; the report's
  fidelity-survives finding matches. Copied driver byte-identical
  (`cmp` exit 0; SHA-256 `f22aaa20…d338f` matches the report).
- (e) re-read at AUDIT: parent tip `c2693449…` (same as the report's
  final filing read); L601/L602/L603 all `proved|0`, zero
  `standing: stale`. The card's `depends_on: [L601]` and its statement's
  consumption of L601's seed series make L601 load-bearing; tier 0 fails
  part (e) under the contract text — same ruling as row 1, consistent.
- Radio trail verified from `fractal radio sent` metadata: 1CDCD68B (p10,
  Step-2 valuation), 39B6F321 (p10, evidence blindness), F7A37B6D (p9,
  L601 (e)), D829163B (p9, clause coverage), 4FB115E8 (p8, candidate
  2-adic repair, explicitly not curing the pinned row) — all outbound;
  inbox remains 0 total, subscriptions empty.
- RECORD.md stamped `124.1`, preflight accepted, closed with
  delivered-vs-open; remaining rows restated (FREEZONE, CARRYSTRIP,
  WELDLOT; spares after). The candidate 2-adic repair is fenced as
  bare-theorem-only in (c), (d), the verdict line, and the radio message
  — no overstatement found in tracked text.

No REFUTED-label correction needed: no tracked text overstates what the
artifacts support. SURVIVED means "not refuted by this pass", never
"verified" — grading is the commissioning parent's.

Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
hash — the corpus surface outside the node tree carries no diff and no
untracked file, as required; the report/harness live under the node tree,
outside this hash by design). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(run with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave` exported)
