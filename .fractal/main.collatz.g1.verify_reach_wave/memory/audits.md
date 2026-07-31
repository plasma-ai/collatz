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
