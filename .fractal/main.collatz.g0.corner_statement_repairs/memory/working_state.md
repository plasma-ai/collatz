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
  exit 1); staircase rule displayed in the statement; evidence ~4 s. The
  candidate-fence clause distinguishes the exact (G2) necessity s_2 >= 139
  from the sufficient staircase value P_2 = 150 (the original "needs
  s_2 >= 150" was a false necessity — a J=2, s_2=139 word satisfies every
  Theorem-G hypothesis at the cell; vacuity survives via L575's cap
  s_2 <= 114 < 139); checks 3a/3c carry the exact threshold, counts 24+20.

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

## Finish blocked: ONE inherited display-gate offender (verified)

The mission product is filed and committed, but the finish gate
(`scripts/test.sh` passes) is blocked: `tools display-gate` exits 1 on
exactly one offending display, inherited by parent merge, on a sibling's
ground, never touched by this node:

- `math/g0_cycles/L588_corner_window_word_faithfulness/_index.md:194`
  — `1106233681/5077565=217.86` (ROUND-DOWN presented as equality, no
  ellipsis/truncation marker, not a registered fixture). L588 is the
  r1_word_faithfulness sibling's mint; its directory is outside this
  node's licensed write set (the three claim directories only), so the
  one-line ellipsis repair is the parent's (or that sibling's) — unless
  the parent grants an explicit one-line license.

Verified by calling `audit_display_extinction('.')` directly
(`tools/tools/core/display_extinction.py`; the CLI exits via
`report.clean`): this is the ONLY offending hit, zero other issues. The
two g2_divergence offenders escalated previously were repaired upstream
(one-line ellipsis fixes) and confirmed non-offending after the merge —
the escalation channel works. Nuance: the L588 line reads `217.86\ldots` —
semantically honest; the gate's marker grammar accepts literal `...` but
not `\ldots`. Standing escalation `9618D99A` (p6) offers the parent three
options (page normalization / gate grammar / fixture registration) or an
explicit one-line license for this node. Once L588:194 is repaired
upstream and merged in at PREPARE (or the license arrives), the finish is
a confirm-and-close: re-run test.sh unpiped, then the finish drain.

Gate-reading discipline: never pipe test.sh/display-gate through `tail`
($? reads the pipe's last command — that green was a measurement error);
unpiped runs are the truth. Standing readings: everything before
display-gate — ledger --check, reflint, wiki lint x3 — green, the three
filed evidence legs green standalone. Finish costing: test.sh's
evidence-leg loop runs every `evidence/main.py` differing from merge-base
with main, and parent merges keep adding sibling evidence trees — the
first green test.sh run may be long.

## Timelessness: three claim dirs clean; digest recoupled

All five in-license iteration-stamp sites are repaired (docstring stamps in
`L575/evidence/util/{independent_caps,gap_bound}.py`,
`L574/evidence/util/theorem_g.py`, `L573/evidence/main.py`, and the stamp row
`"2.1",` that `L573/evidence/main.py` emitted into the generated
`classes.tsv`). The L573 frozen fingerprint moved with the emitted-row fix:
`classes.tsv` sha256 `ef716079c10408d1b3d671323c19993f767e025ed27025aecbe46c7aa2af3cef`,
337651 rows (header + 337650 classes) — reproduced independently four times.
The old flag about a "`.fractal`-reference line" in `independent_caps.py` was
imprecise (the violation was its line-1 docstring stamp) and is CLOSED —
repaired in place, withdrawal announced on the escalation radio. Four
OUT-of-license stamp sites remain (L526 window_minimum_sweep lead + three
L576 area_r_staircase_cover lead files) — parent's ground, escalation
`3F4C2F80` (p5) pending.

## Open acts (recorded as standing facts; none this node's to perform)

- The independent audit of each restated whole — the verify channel via the
  parent's pool; named as the open act on each Roadmap. Sharpest remaining
  statement question handed to that audit: L575 clause (iii) concludes over
  "candidate word" without an inline definition (the proof defines it
  parenthetically; the COMPOSITION clause scopes to L229's window, so the
  reading is determinate — not a defect, but the audit's first question).
- The four out-of-license stamp sites above (parent's; `3F4C2F80`).

## Regression fixtures (standing inventory)

- L575: (K, A, n) = (1, 3, 7) — on the excluded seam v_2(n+1) = A.
- L573: (h, t, r) = (2, 2, 16) — nonexceptional, escapes the exceptional
  enclosure, killed by the conductor.
- L574: (28, 400) nonlive-tested; census 9654/741/0 derived by RUN.

Fixture sources also preserved at the steward harness
`.fractal/main.collatz.g0.verify_corner_rows/harness/` (orientation only —
tracked pages never cite `.fractal/` paths).
