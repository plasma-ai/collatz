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

***

## Entry

Model stamp: Claude Fable 5 (claude-fable-5), attached AUDIT seat.
Timestamp: Fri Jul 31 22:13:43 UTC 2026
Label: 124.2
Central product: `REPORT.md` FREEZONE row (verdict refuted-as-stated on the
capped window procedure, ungated result families, missing census coverage,
odd-point/anchor inventory, usage path, and the zero odd-clock consequence
boundary) + preserved harness `harness/FREEZONE/` — the detached EXECUTE
seat's cold work.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts and fresh re-runs in `tmp/audit/freezone_124_2/`, printed
output read:

- Contract check clause-by-clause: all six `## FREEZONE …` anchors present
  exactly once, in order, between the L603CARD block and `## Batch
  ordering`; (b) carries the 16 canonical/named items with labels matching
  `wiki/nodes/verify.md` verbatim plus both pointed-elsewhere disciplines
  and the generalize-the-catch paragraph; verdict word spelled in full;
  Header/Independence updated with the third subject, third harness, the
  fresh path-scoped archive fact, and all six FREEZONE UUIDs.
- Source-level confirmation of every code fact the verdict rides, read at
  AUDIT from a fresh `git archive` of the pin (main.py SHA-256
  `968cc128…2559f`): `o_cap: int = 3000` default with no infinity result
  and no cap-exhaustion raise (`free_zone_window`, lines 91–107); hardcoded
  `"status": "PASS"` (line 228) and unconditional `return 0` (line 236);
  `lock_checks` incremented at every odd point (lines 73–76) while both
  pinned pages label the count "anchors"; `main()` calls only
  `verify_rows(1500,200)`, `ladder_table`, `closed_form_checks()`,
  `attainability(4000,200)` — neither filed census range exists in the
  checker; docstring `Usage: python3 free_zone_test.py` names a file absent
  from the three-file archive.
- Independent AUDIT-authored derivations (not the harness's code): exact
  integer boundary check `2^7636 <= 3^4818` TRUE and `2^7638 <= 3^4819`
  FALSE, fixing the true window at 4818 for `P: d>=O`, `M=2^2000-1`; an
  independent parity-transition recount of the 1500-by-200 box giving
  149,941 odd points and 134,021 anchors. Both agree with the report.
- Fresh re-runs, exit codes captured directly (an earlier piped attempt
  swallowed exit codes and was discarded and re-run unpiped):
  author `main.py` fresh from frozen bytes → exit 0, 10s, printed 600,000 /
  149,941 / all twenty window integers / brackets `275000/164057`,
  `2750000/1640521` / equality at `(1,0,0,1)` / zero late conductor hits /
  `PASS`. `window_cap_counterexample.py` → author answer 3000, true window
  4818, `REFUTED=True` exit 0; `--bits 1000` control → 2409 both routes,
  exit 1. Mutation battery fresh → five advertised-result mutants all
  EXIT=0 (four print PASS; `closing_status_fail` prints FAIL and still
  exits 0), planted-assertion control EXIT=1. `anchor_count_scope.py` →
  exit 0; all-odd control exit 1. `zero_odd_clock_boundary.py` → exit 0;
  `--odd-count 1` control exit 1. `usage_path_audit.py` → exit 0;
  `--filename main.py` control exit 1. `scope_audit.py` → exit 0 with all
  expectations true; `--require-advertised-gate` control exit 1.
  `disjoint_reproduction.py` → all twenty table integers match, brackets
  exact, 6,144 saturation checks + 667 anchor checks (N=96,128 skeletons),
  exit 0; `--rhs-minus-one-control` exit 1. `independent_census.py` → 73
  small-range hits (max O=8, max time 14), 123 large-range hits on 123
  seeds (max O=10, max one per seed), zero conductor hits, exit 0; all-odd
  control exit 1. No leg is decoration; every failing input named and
  exercised.
- (e) re-read at AUDIT: parent tip `c2693449…` (same as the report's filing
  read); L308/L328/L521/L577/L578 `proved|1`, L600 `proved|0`, standing
  columns empty. The load-bearing/scope-only split is sound: the theorem
  consumes the in-page ceiling lemma, the LOCK (definitional plus L521 as
  cited at L578(a)), and L308(TL3)(a); L600/lift-bit/surplus-demand are
  taxonomy. All six statement pages byte-identical pin-vs-live.
- Radio trail verified from `fractal radio sent` metadata: 4EDD0B84 (p10,
  capped window), 727936C6 (p10, ungated results), 62607109 (p10,
  anchor-count scope), 86B52039 (p9, census coverage), 5E3DFFFA (p9, zero
  odd-clock boundary), 16736927 (p9, usage path) — all outbound; inbox
  remains 0 total, subscriptions empty.
- RECORD.md stamped `124.2`, preflight accepted, closed with
  delivered-vs-open; remaining rows restated (CARRYSTRIP, WELDLOT; spares
  after). Aborted zsh wrappers (`status`, `path` variables) were discarded
  and re-run — protocol-correct, booked in the record.

**Label correction (defect + correction, this seat's pen):** the report's
(e) sentence and the record's dependency paragraph claimed "the pinned and
live bytes of all six named citation cards are identical." AUDIT's
`git diff` of the pin against the parent tip over the six card DIRECTORIES
shows one delta: `L600_post_tape_universality/evidence/extended_post_tape2.py`
gains 6 lines of assert-hardening at the live tip. What EXECUTE actually
compared (its `tmp/execute/deps/*.pin.md`/`*.live.md` captures) are the six
STATEMENT PAGES, which are byte-identical. The sentence overstated the
compared surface; corrected in `REPORT.md` and `RECORD.md` to name the
statement-page identity and the L600 evidence-script delta explicitly. The
delta touches no cited text and no tier column; the (e) adjudication and
the row verdict are unaffected.

SURVIVED means "not refuted by this pass", never "verified" — grading is
the commissioning parent's.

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
Timestamp: Fri Jul 31 23:10:34 UTC 2026
Label: 124.3
Central product: `REPORT.md` CARRYSTRIP row (verdict refuted-as-stated on
seven surfaces: ungated computed results, nested-PASS aggregator bypass,
absent named proof artifact, undefined scalar in the universal closing,
survivor-sentence face direction, unchecked L328 lower bracket, (e) failure
on the batch FREEZONE edge and whole-page L600) + preserved harness
`harness/CARRYSTRIP/` — the detached EXECUTE seat's cold work.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts and fresh re-runs in `tmp/audit/carrystrip_124_3/`, printed
output read:

- Contract check clause-by-clause: all six `## CARRYSTRIP …` anchors present
  exactly once, in order, between the FREEZONE block and `## Batch ordering`;
  (b) carries the 16 canonical/named items with labels matching
  `wiki/nodes/verify.md` (HEAD bytes) one-for-one plus both pointed-elsewhere
  disciplines; verdict word spelled in full; Header/Independence updated with
  the fourth subject, fourth harness, the fresh path-scoped archive fact, and
  all eight CARRYSTRIP UUIDs; `## Batch ordering` records the failed FREEZONE
  edge and the no-cycle reading.
- Source-level confirmation of every code fact the verdict rides, read at
  AUDIT from a fresh `git archive` of the pin (primary SHA-256
  `8400561f…bd370`): `main.py:54` gates on the substring
  `'"status": "PASS"' not in proc.stdout` while its docstring promises a
  top-level status; primary checker line 401 hardcodes `"status": "PASS"`,
  line 404 names `COMPATIBILITY_TRANSPORT.md` (absent from the five-file
  frozen row — extraction listing read), lines 362–366 assert only
  `3^41<2^65`, `1680<1681`, `553/1375>1/360` with the logarithmic L328
  comparison returned as a string (line 375); independent checker line 200
  substitutes `Fraction(79,50)` with no `2^79<3^50` decision, line 230
  hardcodes PASS.
- Independent AUDIT-authored derivations (my own pen, not the harness's
  code): the seed-49 trajectory recomputed from the shortcut map — at t=6,
  x=7, O=2, v2(x+1)=3, and `3^82 < 2^165` (exceptional face), so the
  survivor display's equivalent `3^{41O} ≥ 2^{55d}` is FALSE there; the
  equivalence (log2 3 − d/O ≥ (14/55)log2 3 ⟺ 3^{41O} ≥ 2^{55d}) re-derived
  algebraically; exact certificates `2^79<3^50`, `3^41<2^65`,
  `41/14−120/41=1/574`, `553/1375>1/360` verified by integer/Fraction
  arithmetic; and the report's (c) strip repair re-derived by hand
  (K_i>1 + strip-at-i ⟹ m_i<2^{14d_i/41}; d_j<120S/41 via log2 3<65/41 and
  d_i≤S=O_j−O_i; S≤h−p; 1680<1681 closes) — sound, and correctly framed as
  repairing the theorem, not the pinned proof text.
- Fresh re-runs, exit codes captured directly: author `evidence/main.py`
  fresh from frozen bytes → exit 0, `RESULT PASS`, and every count in both
  JSONs matches the report exactly (283200/70441/135/561988/555988/4279904/
  73/9018 primary; 266240/1325462/1315462/113 independent).
  `mutation_gate_test.py` → exit 0, `BANNED_MOVE_REPRODUCED=true`: four
  false computed outputs GREEN (transport count, prefix count, certificate
  value, control result), nested-PASS decoy GREEN; plain top-level FAIL,
  nonzero-with-PASS, broken transport, silenced omit-q control all RED;
  `--require-advertised-gating` exit 1. `proof_surface_audit.py` → exit 0
  (`S_definitions: 0`, absent artifact true, seed-49 exceptional true);
  `--require-complete-proof-surface` exit 1. `scope_audit.py` → exit 0 (no
  float sites; hardcoded PASS ×4; substring gate); `--require-json-status-gate`
  and `--require-l328-lower-bracket` both exit 1. `disjoint_block_oracle.py`
  → exit 0 with 561988/73/555988/4279904 reproduced and `2^79<3^50` true;
  `--accept-dropped-term` exit 1 rejecting on 555,988 hops. No leg is
  decoration; every failing input named and exercised.
- (e) re-read at AUDIT: parent tip `c2693449…` (same as the report's filing
  read); L308/L328/L379/L521/L577/L578 `proved|1`, L600/L601 `proved|0`; all
  EIGHT statement pages verified byte-identical pin-vs-live by blob hash
  (including `L379_break_rewrite_dissolved` after resolving its slug). The
  batch-FREEZONE-edge and whole-page-L600 adjudications match the contract
  text and the rows-1-2 precedent; the fragment-survival note is correctly
  fenced as not repairing the edge.
- Radio trail verified from `fractal radio sent` metadata: 145CE2D9,
  720CA380, 500F259A (p10 per RECORD), F2DF44CD, 71E65A37, 2F875496,
  344B7AFE, 45D217EC — each present exactly once, all outbound; inbox
  remains 0 total, subscriptions empty.
- RECORD.md stamped `124.3`, preflight accepted, closed with
  delivered-vs-open; remaining rows restated (WELDLOT; spares after, named
  in order).
- Nit observed, no correction required (not a label): the CARRYSTRIP
  README hardcodes `PY=$NODE_DIR/tmp/venv/bin/python` without FREEZONE's
  self-healing `python3 -m venv` fallback line; all harness scripts are
  stdlib-only and every leg re-ran green under plain `python3` at AUDIT, so
  the harness is runnable as preserved. Parity with the sibling README is
  the steward's call, not this seat's pen.

No REFUTED-label correction needed: no tracked text overstates what the
artifacts support (the byte-identity sentence is correctly limited to
statement pages this row — the 124.2 lesson holds). SURVIVED means "not
refuted by this pass", never "verified" — grading is the commissioning
parent's.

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
Timestamp: Sat Aug  1 01:10:16 UTC 2026
Label: 147.1
Central product: `REPORT.md` WELDLOT row (verdict refuted-as-stated on the
record-post-tape dichotomy counterexamples, census misconstruction,
tautological FPT prefix checker, inventory mismatches, false exactness
scope, 232-billion coverage gap, probabilistic route walls, and (e)
failures on L600 + two uncarded leads) + preserved harness
`harness/WELDLOT/` — the prior pass's detached EXECUTE cold work, audit
deferred to this closeout by budget — PLUS this closeout iteration's
EXECUTE edits (Independence addendum, spares hand-up `60E7F063`,
RECORD restamp, terminal-bound `state.md`).

**Verdict: SURVIVED** — not refuted by this pass — **with two label
corrections applied by this seat (below)**. Grounds, each re-derived from
artifacts and fresh re-runs in `tmp/audit/weldlot_147_1/`, printed output
read, exit codes captured directly (never through pipes):

- Contract check clause-by-clause: all six `## WELDLOT …` anchors present
  exactly once, in order, between the CARRYSTRIP block and
  `## Batch ordering`; (b) carries the 16 canonical/named items with labels
  matching `wiki/nodes/verify.md` (HEAD bytes, lines 255–309) one-for-one
  plus both pointed-elsewhere disciplines and the generalize-the-catch
  paragraph; verdict word spelled in full; Header carries the fifth frozen
  subject (both pages whole) and fifth harness; Independence carries the
  WELDLOT archive fact and all ten row UUIDs; `## Batch ordering` records
  the no-edge adjudication. The 124.4 plan's done-conditions (1)–(7) all
  verify from disk.
- Source-level confirmation of every text/code fact the verdict rides, read
  at AUDIT from a fresh path-scoped `git archive` of the pin (21 files, the
  two lead directories only): the universal "prefix length exactly two"
  sentence (weld `_index.md:225,259-260`) and the census table starting at
  `3:2452` (line 262); the rooted "for every m, unconditionally" sentence
  (`_index.md:103-104`); fpt index advertising "53 checks" (fpt
  `_index.md:16`) and desc "Exact checks"; rooted index advertising "six
  exact witness certificates" (`evidence/_index.md:16`) against
  `certificates.json` holding 7; `fpt/main.py` `max_threshold` returning at
  `seen == 2` (lines 86–87, the tautology) and float true-division at
  verdict-bearing lines 144/145/169/170; `full_frontier.sh` ending at
  200000000000 (line 26) against the page's 2.32e11 sentences (lines
  458–462); the pricing wall citing uncarded `whole_history_weld_escape`
  PROPOSITION Δ at tier 0 with an assumed constant per-link bit cost; the
  rooted Mersenne-carrier import of uncarded THEOREM W (W2) placement 2q+3
  (`_index.md:110-112`); the weld Mersenne-tail L600 block (lines 403–405);
  `frontier_audit.py` computed gates (source SHA-256, zero-skip asserts,
  hit-cap strictness, hit replay) and `set -euo pipefail`.
- Independent AUDIT-authored derivation (my own pen, run-length-encoding
  anchor construction — not the harness's per-clock scan;
  `tmp/audit/weldlot_147_1/audit_own_pen.py`, exit 0): seeds 775835,
  1551659, 2068893 confirmed record-post-tape with compliant pd prefix
  length THREE at V=1,2,3 (775835 rows exactly (20,17,5),(42,5,4),(48,2,10)
  as the report prints); seed 737 parity word `1010111110`, anchor rows
  (0,1,9,F),(2,1,13,F),(4,5,4,T), N first-two = [7,11] against the designed
  claim Q=1,N=3; control seed 1915 (the page's own record-post-tape witness)
  shows prefix length exactly two at V=4,5,6, so the leg distinguishes;
  FACT A holds on saturation skeletons 2^96−1/−3/−5.
- Fresh re-runs (all green where the report says green, red where it says
  red): harness `disjoint_forward.py` 3M sweep → RESULT PASS exit 0 with
  the DIAGNOSIS line reproducing `{2:7,3:2452,…,12:25}` and
  `page_equals_placement_without_length2=True`; `--require-page-census`
  control exit 1 (census matches no actual-prefix inventory).
  `reverse_absolute.py --max-depth 80` → PASS exit 0, absorbed=68,
  A_zero_from=58, frozen_even=22079, width [33090,33166];
  `--accept-wrong-depth` control exit 1. Author replays fresh from frozen
  bytes: weld `main.py` exit 0 (six FC certificates: 655961, 7429887,
  173715739, 504856617, 11333377767, 41308974939; four corrupt-digit
  witness controls); `fpt/main.py` exit 0 with exactly 55 `[PASS]` lines
  (vs the advertised 53) and the 5837-pair DL-U check; rooted `main.py`
  exit 0 `certificates=7 digit_loss_cases=72`; `freeze.py` exit 0
  absorption 68 / 22079 / width [33079,33220] / checked_to 120 / 4
  controls; `run_calculus.py` exit 0 "exact on every case";
  `rs_verify.py --cases small` exit 0 ALL OK. `mutation_gate_test.py` exit
  0 reproducing the BANNED_MOVE (FPT domain widened to 800000 admits false
  seed 775835, advertised prefix-length-two line stays green) and the
  53-vs-55 FINDING; `--accept-green-mutation` control exit 1.
  `scope_audit.py` exit 0 with all five FINDINGs (true-division lines
  [144,145,169,170]; 232e9-vs-200e9; density no-reproducer; inventory
  6-vs-7; hardcoded width cap 33220); `--require-clean-scope` control exit
  1. Trim named: the 50/10 depth-110 beam was not re-run at AUDIT (a
  non-verdict-bearing contrast leg; EXECUTE's exit-0 capture stands).
- (e) re-read at AUDIT: parent tip moved since the filing read
  (`c2693449…` → `4a4589a5…`) but the consumed rows' columns are unchanged
  — L308/L328/L577/L578 `proved|1`, L600/L601 `proved|0`, zero
  `standing: stale`; L577 and L600 statement pages byte-identical
  pin-vs-tip by blob hash. No dual reading required. The whole-page (e)
  adjudications (L600 Mersenne-tail load-bearing at proved|0; two uncarded
  leads) match the contract text and this docket's precedent.
- Radio trail verified from `fractal radio sent` metadata: all ten WELDLOT
  UUIDs present outbound (4EB56D3D, 7A93961F, E585BB71, 2B9D50CE, 94BBDED1,
  FEC2AD3C, A345E599, 1BE62014, BDEC67E3, AE38A507; A345E599 appears a
  second time only inside BDEC67E3's superseding reference). Closeout
  sends verified: spares hand-up `60E7F063` (priority 6, all four spares in
  binding order). Inbox: one arrival `556F0849`, read only post-verdict at
  the re-armed closeout per the plan; subscriptions `[]`.
- Closeout EXECUTE edits audited against plan 147.1: Independence addendum
  appended in place (no filed verdict text changed), RECORD.md restamped
  `147.1` with the closeout trail, `state.md` reduced to the two remaining
  acts, gate battery re-run green (`steward gate battery: all green`,
  capture `tmp/execute/test_output_147_1.txt`).

**Label correction 1 (defect + correction, this seat's pen): the two
600-second timeout clauses.** The report filed "the exact depth-1900 probe
and 30/30 depth-116 beam: exit 124 at their respective 600-second bounds,
with no flushed output" ((d)), "…both timed out here" ((b)13), and listed
"two filed 600-second reruns time out here" among the verdict-sentence
surfaces. AUDIT's fresh reruns of the exact filed commands (`timeout 600`,
niced, idle box) COMPLETED: the probe exit 0 in bound, printing
`NO_ROOTED_WITNESS through h=1900; last_frontier=33148` and writing its
DRY JSON — reproducing the pinned page's own filed inventory (depth 1900,
33,148 retained; `_index.md:415-416`) — and the beam exit 0 in bound,
writing its dry JSON. EXECUTE's observations were real but load-borne (its
own 4-shard frontier replay was sweeping 30 billion seeds concurrently,
per RECORD.md). The clauses therefore carry no refutation weight against
the author's filed bounds. Corrected in `REPORT.md`: (b)13 and (d) now
carry the AUDIT-rerun contrast and the load-dependence diagnosis, and the
verdict sentence drops the timeout clause. The row verdict
refuted-as-stated is UNAFFECTED — it rests on the counterexample seeds,
census misconstruction, tautological checker, inventory mismatches, false
exactness scope, coverage gap, route walls, and (e) failures, every one of
which reproduced fresh at this seat.

**Label correction 2 (defect + correction, this seat's pen): the
Independence addendum's subscription attribution.** The addendum credited
the closeout PREPARE re-check with `fractal radio subs --json` printing
`[]`; PREPARE's actual command was `fractal radio subs` (header-only CSV) —
the `--json` `[]` readings are EXECUTE's and AUDIT's. Corrected in
`REPORT.md` to attribute each form to its seat. Fact unchanged: the table
is empty at every seat.

SURVIVED means "not refuted by this pass", never "verified" — grading is
the commissioning parent's.

Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
hash — the corpus surface outside the node tree carries no diff and no
untracked file, as required; the report/harness live under the node tree,
outside this hash by design). Exact command run (with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave` exported):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_reach_wave/.fractal/main.collatz.g1.verify_reach_wave/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
