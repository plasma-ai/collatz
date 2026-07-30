---
name: working_state
desc: |
  Standing state of the three corner-row statement repairs
  (L575, L573, L574): all filed in place, claim-law reading, fixture
  inventory, earmark disposition, and what remains open.
tags: []
sources: []
created: 2026-07-30T00:29:18Z
updated: 2026-07-30T00:29:18Z
---

# working_state

## Standing state: all three repairs FILED

All three rows stand repaired in place under `math/g0_cycles/` — statements
restated per their REPAIR boxes, status `proved`, tier 0, refutation cards
byte-untouched, killing witnesses executed as run regression fixtures,
REPAIR boxes checked, the independent audit the open act on each Roadmap:

- **L575** `L575_corner_deviation_gap_fence` — cell translation fenced by
  v_2(n+1) < A (honest equivalence: 2^A ∤ (n+1); n+1 < 2^A sufficient
  only); corner discharge n+1 < 2^74 < 2^A explicit; design fence carries
  the exact inequality 2^{s_{m+1}+m} < 3^{s_m}(X*+2^m)+2^{s_m+m}; evidence
  15+12 checks, ~2.4 s, witness (1,3,7) fenced out and printed.
- **L573** `L573_m92_sparse_comb_conductor_sieve` — interval sentence
  scoped to exceptional progressions (r >= 154); all-member nonintegrality
  kept; candidate relevance consumes L575's REPAIRED fence with corner
  discharge; evidence 30 checks, ~28 s, witness (2,2,16) checked
  nonexceptional + escaping + still nonintegral.
- **L574** `L574_corner_unit_interval_certificate` — Corollary G2 restated
  over the outer box t <= 28, t' <= 400 with liveness a tested predicate:
  9654 live-tested / 741 nonlive-tested / 0 undecided; (28,400)
  nonlive-tested regressed; census leg FAILS on mismatch (mutation-proven
  exit 1); staircase rule displayed in the statement; evidence ~4 s.

Gates green after filing: `tools ledger` + `--check`, `tools reflint`,
`wiki update`/`wiki lint --path math`, node test.sh/lint.sh. Ledger rows
read `proved | 0` for all three. Audit verdict: SURVIVED (see audits page).

## Claim-law reading (decided, recorded in the plan of record)

Statement repairs are **in-place restatements**: same id, statement
restated, status `refuted` -> `proved` (tier 0, author-recorded),
`_refutation.md` byte-untouched as artifact of record. Grounds: anatomy's
ids-immutable/status-mobile law, the proof/refutation coexistence clause,
the stale-standing machinery, the cards' own in-place language, orders §10.
**Earmarks L589/L590 returned unspent.**

## Finish blocked: inherited display-gate offenders (verified, escalated)

The mission product is filed and committed, but the finish gate
(`scripts/test.sh` passes) is blocked: `tools display-gate` exits 1 on two
offending displays INHERITED at the spawn base commit `cca1dc2a`, both on
another front's ground, neither touched by this node:

- `math/g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence/sharpness_check.py:143`
  — `4/3 = 1.333333` (ROUND-DOWN presented as equality).
- `math/g2_divergence/div/L547_logarithmic_corset/leads/location_threshold_1_over_log3/_index.md:26`
  — `2/3 = 0.66667` (ROUND-UP presented as equality).

Verified against code and pristine bytes: the CLI exits via
`report.clean` (`tools/tools/cli/cmd/tools.py`, display-gate command;
`audit_display_extinction` in `tools/tools/core/display_extinction.py`),
and the audit on a clean `git archive cca1dc2a math` extraction returns the
SAME two offenders — pre-existing, not this node's. Writing into
`g2_divergence/` is outside this node's licensed set (the three claim
directories only), so the repair is the parent's (or that front's).
Escalated to the parent by radio with this evidence. Once the offenders are
repaired upstream and merged in at PREPARE (or a commission arrives), the
finish is a confirm-and-close: re-run test.sh, then the finish drain.

Also recorded: the earlier gate readings piped test.sh/display-gate through
`tail`, so `$?` read the pipe's last command — the green readings were a
measurement error; unpiped runs are the truth (test.sh exit 1 at
display-gate; everything before it — ledger, reflint, wiki lint x3 — green,
and the three filed evidence legs run green standalone).

## Open acts (recorded as standing facts; none this node's to perform)

- The independent audit of each restated whole — the verify channel via the
  parent's pool; named as the open act on each Roadmap.
- The `.fractal`-reference line in tracked
  `L575/evidence/util/independent_caps.py` (a file this filing did NOT
  write) — flagged to the parent in the completion radio, its routing call.

## Regression fixtures (standing inventory)

- L575: (K, A, n) = (1, 3, 7) — on the excluded seam v_2(n+1) = A.
- L573: (h, t, r) = (2, 2, 16) — nonexceptional, escapes the exceptional
  enclosure, killed by the conductor.
- L574: (28, 400) nonlive-tested; census 9654/741/0 derived by RUN.

Fixture sources also preserved at the steward harness
`.fractal/main.collatz.g0.verify_corner_rows/harness/` (orientation only —
tracked pages never cite `.fractal/` paths).
