---
name: audits
desc: Attached-audit verdict ledger for this verify steward's iterations.
created: 2026-08-01T04:12:40Z
updated: 2026-08-01T06:34:17Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-08-01T04:12:03Z — 150.1

Central product: `report/report.md` sections RECURRENCE and PDHORIZON
((a)–(e) + verdicts, both refuted-as-stated), with the tracked harness
`report/harness/` and the mandated five-row skeleton.

Verdict: **REFUTED** — one overstated survival claim in the RECURRENCE
section contradicts the node's own reproducing evidence.

What was re-run fresh (all from `tmp/audit/`, judged by printed output):
both author-gating reproducers (doubled counts still green — DEFECT
REPRODUCED twice), the constant certificate (harness AND an independent
auditor-written integer-power check: 12.2392 < 3/log2(32/27) < 12.2393,
so the pinned `12.2394…` at page line 574 is false while `<12.24`
survives), the depth-zero scope probe (seed 3, states 8 and 4 omitted by
the author's `depth[j] >= 1` filter at line 171), the H1 counterfamily
(auditor's independent script with the run-depth score W(t)=3·depth−2t:
anchors pd with depths 2..9 growing, depth-1 last-odd points pd — H1
fails), both independent harnesses (green, boundary family included),
both negative controls (red, named failing inputs). Attacked text
confirmed present at the pin. Contract check passed structurally:
exact skeleton headings, 16 checklist items per row, verdict words in
full, header + independence complete (inbox UUID 64CF39A3 logged
unopened; subscription table empty), L601 dual reading filed, batch
ordering stated.

THE DEFECT: the pinned page's hit-recurrence paragraph inherits the
transfer law's quantifier ("For forced windows `(t,L)`, `(t',L')` of one
word") and reserves "both windows at exact depth" for the LATER
valuation-form sentence only; under that stated quantification the
nested hit clause `H' = 3^(t'−t)H` is FALSE — hand-checked
counterexample seed 7, forced nested windows (0,2),(1,2): H=2, H'=3,
claimed 6; algebraically `H' = 3^s·H·2^(L−s−L')`, so the clause needs
co-terminality (L'=L−s), which exact depths supply. The boundary hit
clause is exactness-independent (two merely-forced instances hand-check:
56=56, 36=36) and genuinely survives. EXECUTE's own first session
radioed exactly this as P10 UUID `1E1A3E7C` ("nested positive-term hit
clause false as stated", unretracted, no reply consumed), yet the filed
report (i) lists "the positive-term hit and exact valuation identities"
among SURVIVING fragments in `## RECURRENCE Verdict`, (ii) says in
(c).2 "This algebra survived the independent word-first checks", and
(iii) claims in (d) "All algebraic identities and the integer freeze
survived this attack" — while the harness's nested-hit leg hard-codes
co-terminality (`Hs = (ys+1) >> (L+1−s)`, check_recurrence.py:157) and
so passes whether or not the as-stated clause holds: a no-failing-input
leg relative to that clause, one of the two report-killers. The
work-record (`tmp/execute/RECORD.md`) also omits the first session's two
sends (1E1A3E7C, 0EF9CF1C), stating five findings where seven exist.

The RECURRENCE row verdict DIRECTION (refuted-as-stated) is unchanged —
indeed strengthened: the unfiled nested-hit defect is a further
refutation ground. PDHORIZON is untouched by this defect and survived
the audit whole.

CORRECTION (labels only, this seat's pen): the three overstated
sentences in `report/report.md` corrected to what the evidence supports
— (c).2's "survived" line, (d)'s "all algebraic identities survived"
line, and the verdict's surviving-fragments list now state that the
nested hit clause survives only in its exact-depth/co-terminal form and
is false as stated over merely-forced windows (seed-7 counterexample,
radioed as 1E1A3E7C). The full repair — a proper (d) exhibit of the
nested-hit counterexample, a harness leg that exercises the
non-co-terminal case red-capably, and the radio reconciliation of
1E1A3E7C with the corrected report — is the next PLAN's to pose, not
this seat's.

EXTENSION (correction applied): the three label corrections are in
`report/report.md` — (c).2 now states the boundary conversion survived
and the nested clause is false over the merely-forced quantifier
(co-terminal-only survival, seed-7 counterexample, `1E1A3E7C`); (d) now
names the nested-hit leg's co-terminal blind spot instead of "all
algebraic identities survived"; the `## RECURRENCE Verdict` fragments
list now includes the nested-hit falsity among the refutation grounds
and qualifies survival to the BOUNDARY hit identity and the
exact-depth/co-terminal nested form. No other report text touched;
PDHORIZON untouched.

FINGERPRINT: token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
empty-stream hash — the corpus surface carries no tracked diff and no
untracked file outside the excluded node tree and memory). Exact
command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Fable 5 (claude-fable-5) — 2026-08-01T05:31:34Z — 150.2

Central product: `report/report.md` THETA2 sections ((a)–(e) + Verdict,
refuted-as-stated) plus the RECURRENCE audit repair (the (d) seed-7
worked exhibit, the red-capable as-stated/co-terminal harness leg, the
radio reconciliation), with the tracked harness `report/harness/theta2/`
and `report/harness/recurrence/check_nested_hit_as_stated.py`.

Verdict: **SURVIVED** — not refuted by this pass. Every load-bearing leg
was re-run fresh from this seat's own extraction and every claimed
attack was exhibited, two of them re-derived by hand independently of
the harness.

What was re-run fresh (all from `tmp/audit/150.2/`, my own `git archive`
extraction of the four frozen roots, judged by printed output):

- RECURRENCE repair legs: default as-stated mode exited 1 with seed 7
  first (192 counterexamples over 350 exact pairs); `--coterminal`
  exited 0 over 158 pairs. The (d) exhibit's algebra
  (H' = 3^s H 2^(L−s−L'), co-terminality iff clause) matches.
- `check_core.py` green; all four negative controls (identity,
  threshold, membership, r2) red — the core leg is red-capable with
  named failing inputs.
- `audit_surfaces.py` on my extraction: 8/8 expected outcomes
  (three ungated author results, three red repaired-THETA controls,
  stale bracket, false scope sentence). `mutation_matrix.py`: 15/15,
  with the three SURPLUS leaf rc=0 cases disclosed in the report's
  (d) parenthetical exactly as observed.
- HAND reproductions independent of the harness: (i) L600 —
  `tot = 2*sum(agree.values())` in a copied frozen tree printed
  `hops = 3562258` while `main.py` exited 0 and printed ALL CHECKS
  PASS; (ii) SURPLUS — `fires = False` hand-edit flipped the baseline
  8/5 classification (baseline True) yet `main.py` exited 0 with
  `all legs green`. Mechanism read from pinned code: the three-ray
  classification ends in a literal `check(..., True)` — the computed
  `fires` values are printed and discarded, a hardcoded-PASS banned
  move, stronger than the report's wording and consistent with it.
- Defect 4 verified from bytes: pinned page and `main.py` both claim
  integer/rational on every claim-bearing decision with floats in
  report lines only; `strata_and_rays.py` line 13 `from math import
  log`, float quotients decide PASS booleans (lambda, height-trend,
  L614-slack lines). Defect 5 verified by hand arithmetic:
  `virtual_lock.py` docstring still claims [1/2,1]; one-block formula
  gives 4/67 < 1/2 at (d,g)=(1,5) and 1394/857 > 1 at (6,1) — exact.
- Restatement fidelity spot-checks against the pinned pages: 1,781,129
  (L600), 34,502 (LIFTBIT), [0.0198,1.479] (SURPLUS), theta* formula
  and 0.2375013... (THETA) all present as restated; theta* algebra
  re-derived by hand from gamma < (5−sqrt(17))/4.
- Contract: 33 exact skeleton headings; THETA2 checklist walks 16 items
  matching the canon section's 16 bullets; verdict words in full;
  independence section carries the four isolation facts, the
  auto-unsubscribe record, and UUID 64CF39A3 unopened; (e) re-read live
  at parent tip d86ffc439759f038fbc5bd0ae10a1d8ad957c49e — L326/L379/
  L577 proved|1, L600/L601/L614 proved|0, L683 proved|2, matching the
  report, with the L601 dual reading filed. EXECUTE's 23-script author
  baseline is preserved (`tmp/execute/150.2/author_runs/manifest.json`:
  23 entries, no nonzero rc); radio duties discharged (six P10 finding
  sends, two P6 reconciliations naming 1E1A3E7C, P7 verdict send
  75AA3351 with verdicts in the subject).

No overstated sentence found; no correction required. L604CARD and
L605CARD remain the open rows, as the record and memory state.

FINGERPRINT: token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
empty-stream hash — the corpus surface carries no tracked diff and no
untracked file outside the excluded node tree and memory; the report
and harness live under the node tree, outside this hash by design).
Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Fable 5 (claude-fable-5) — 2026-08-01T06:34:17Z — 150.3

Central product: `report/report.md` L604CARD and L605CARD sections
((a)–(e) + Verdict, both refuted-as-stated on their evidence surfaces,
L605 additionally on the failed L604 batch citation) plus the docket
closure (finalized Batch ordering with all four spares handed up by
name, refreshed Independence, report-ready P7 radio), with the tracked
harnesses `report/harness/l604card/` and `report/harness/l605card/`.

Verdict: **SURVIVED** — not refuted by this pass.  Every load-bearing
leg was re-run fresh from this seat's own `git archive` extraction
(`tmp/audit/150.3/`), judged by printed output, and the exhibited
attacks were reproduced with this seat's own hand-written mutations,
not the author's or EXECUTE's copies.

What was re-run and re-derived fresh:

- L604 author baseline PASS (6618/6126); advertised `drop_sign_site`
  fired at ATS0 pair 0.  My own `orbit_pairs += 2` corruption printed
  PASS with 13,236 and exited 0; my own activity-predicate reversal
  flipped all schedule `toll_active_pairs` (15/15/15/20 → 0) and
  exited 0 — the gating defect reproduces two independent ways.
  Mechanism read from pinned code: counts gated only by `> 500`/
  `> 100` floors; schedule activity recorded in JSON with no gate.
- L604 tracked harness: default green with the report's exact counts
  (1,860 hits, 5,120 triples, 216 transfers, 281 saturation pairs);
  negative control red at the named `(d,g,d',H)=(1,1,3,5)`; gating
  reproducer printed all three corrupted PASS lines and DEFECT
  REPRODUCED.
- L605 author baseline PASS (first pairs 20/23, 25+25 active);
  advertised `inverse_direction` fired.  My own clearance corruption
  (`Q_10 → 1`) exited 0 with unchanged PASS — mechanism read from
  pinned code: `Q = 3*d_next - 2*g` is ASSIGNED, gated only by
  positivity and a first/last comparison; the first-subcritical index
  and `selector_plus_one_count` carry no expected-value gate.
- L605 tracked harness: default green with the report's exact numbers
  (clearances 84/80 → 87076/87072, 34 grid schedules, four 564–614-bit
  prefix searches with no realizer below 2^16, nine saturation
  controls); negative control red at named ATS0 pair 19; gating
  reproducer printed the false 19/22 first pairs green.
- Hand re-derivations independent of any harness: the L604 (c) chain
  (hit congruence, odd `K_0(v)`, lift dichotomy faces, adjacent-gap
  mod-8 obstruction via the constant-bits argument) and the L605 (c)
  chain (`B_{i+1}-B_i ≤ 3-(3/2)d_i`, the suffix-max identity
  `Q_i = 3d_{i+1}-2g_i` from the strictly decreasing scores,
  `A`-contraction from `2(d+g+1) ≤ 3d` with `3^{2d} > 2^{3d}`, margin
  positivity `3log₂3 > 19/4` certified by `3^12 = 531441 > 524288`)
  all check.
- Mint fidelity spot-checked by this seat against the frozen route
  sections: the dichotomy, adjacent-gap lemma with the
  alternative-completions fence, general `K_0(v)` form, and the L605
  family quantifier with the not-a-region fence all match at strength;
  the wedge exclusion is by mission design; the card's self-contained
  proof versus the route's L577-provenance sentence is flagged and
  resolved honestly in the report.
- Live dependency reads at filing: parent tip
  `d86ffc439759f038fbc5bd0ae10a1d8ad957c49e` (unchanged at this
  audit); L577 proved|1 with clause (E)'s eventually-always TENDING
  text matching the report's use; L604/L605 proved|0.  The batch rule
  read from the canon ("satisfies (e) if and only if the cited claim
  itself passes in that report", verify.md) — the L605 (e) failure is
  canon-correct.
- Contract: 33 exact headings, 16-bullet checklist walks on both new
  rows matching the canon's 16 bullets, verdict words in full, no
  pending strings, header/independence accurate (subs `[]`, UUID
  `64CF39A3` unopened), author-runs manifest complete (2 baselines
  rc 0, 6 advertised mutations rc 1), all five radio sends verified by
  UUID (`22AD902F`, `7A04672B`, `034F34C1`, `1478FF3A`, `F7C9A7A9` —
  the P7 subject carries all five verdicts; spares handed up by name).
  The work record logs every send.

No overstated sentence found: every survival claim is qualified to
exactly what the evidence supports (L605's surviving mathematics filed
as conditional on the consumed L604 fragments).

Process notes, no correction required: (i) EXECUTE deleted this
ledger (`memory/audits.md`) during its memory terminalization — before
the audit seat had run; restored from HEAD by this seat and this entry
appended.  (ii) The theta2 harness edits (machine-local interpreter
paths replaced by `sys.executable`/`python3`) are corrective per the
corpus law, disclosed generically as "formatting refinements";
verified behavior-preserving by py_compile and a green core-leg
re-run.

FINGERPRINT: (appended below after all writes.)

FINGERPRINT (150.3): token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-stream hash — the corpus surface carries no tracked diff and
no untracked file outside the excluded node tree and memory; the report
and harness live under the node tree, outside this hash by design).
Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Fable 5 (claude-fable-5) — 2026-08-01T07:31:00Z — 157.1

Central product: `report/report.md` SUBKAPPA section ((a)–(e) + Verdict,
refuted-as-stated on the name-resolution and evidence-gating surfaces),
with the tracked harness `report/harness/subkappa/`
(check_quantifiers.py, audit_author_gating.py, README.md), the harness
aggregate README update, and the Batch-ordering/Header/Independence
reconciliation (three spares handed up as not reached in this pass; the
honest post-filing 64CF39A3 read recorded).

Verdict: **SURVIVED** — not refuted by this pass.  Every load-bearing
leg was re-run fresh from this seat's own `git archive` extraction
(`tmp/audit/157.1/`), judged by printed output, and both exhibited
gating attacks were reproduced with this seat's own hand-written
mutations, not EXECUTE's runner or copies.

What was re-run and re-derived fresh:

- Resolution probe from my own extraction: case-insensitive
  sub_kappa/sub-kappa/subκ grep over the pinned `math/lemmas.md`, the
  full pinned L601 tree, and the pinned tape_infinitude_form lead —
  zero matches, rc 1, matching the report's as-filed resolution defect.
- Author baseline from frozen bytes: `main.py` rc 0, pd counts
  43/64/69/113/170/183 and first-row ones count 33 — the exact values
  the report attacks.
- MY OWN mutation A (pd inventory truncated to `pd[-1:]` in
  h1_implies_div_check.py): every orbit printed `1 pd times`, gap 0,
  yet `[ok] (b) pd times recur` and `TAPE-INFINITUDE EVIDENCE: ALL
  CHECKS PASS`, rc 0 — DEFECT REPRODUCED.  Mechanism read from pinned
  code: line 65-66 gates `all(v[1] > 0)` — existence standing in for
  the labeled recurrence quantifier.
- MY OWN mutation B (`R ^= 1` inserted after the line-106 assert in
  tape_infinitude.py): first-row ones tally 33 → 32 (and 95 → 94)
  while `main.py` stayed rc 0 with ALL CHECKS PASS — the exact printed
  table metrics carry no gate; DEFECT REPRODUCED.  Red control (my own
  `xs[N] + 1` corruption of the identity gate in
  divergence_is_positional.py): rc 1 with 120 mismatches per seed — the
  defect channels are specific, the evidence is not a cannot-fail
  wrapper.
- Tracked harness from the delivered path with bare python3: positive
  leg rc 0 with the report's exact counts (2,046 words / 2,044 prefix
  compatibilities / 256 roundtrips / 9 saturation seeds / 518
  quantifier checks); all four negative controls rc 1 at the named
  inputs (word `(1,)` vs false residue 0; seed 6 vs false 7; boundary
  `2^16-3` vs injected +1; singleton pd inventory {3} at K=4).
  `audit_author_gating.py` against my own extraction: rc 0 printing
  DEFECT REPRODUCED for both green-after-corruption defects plus the
  red control.  Code inspection: negative controls inject false
  expected values into the live computation path (no hardcoded exits);
  the residue-first + closed-carry route is genuinely disjoint from the
  author's word-first affine lift.
- Restatement fidelity spot-checked against the pinned L601 page: the
  TIF* equivalence, WordH1 literal quantifier convention (line ~190),
  H1-implies-DIV* collapse (~200-206), redundancy sentences, and
  finite-support/positive-integer clauses are all present as restated;
  the (c) chain (finite-support unique realizer with no quantifier
  swap; exact sandwich transfer; H1 + kernel pd-recurrence →
  unbounded → injective → divergent) checks by hand.
- (e) live reads re-performed: parent tip
  `e24c889429b39bf2fca01a5f1a312d8d18ce4a16` (moved outward from the
  five-row filing's d86ffc43; both recorded in the report; merge-base
  unmoved at the pin — no isolation impact); L379 and L577 proved|1,
  L601 proved|0, L527 and L529 open — matching the report; the dual
  reading is grounded in L601's pinned frontmatter
  `depends_on: [L527, L529, L577, L379]`.
- Contract: all six SUBKAPPA headings at report lines 1261-1489; the
  16-item walk corresponds one-for-one, in order, with the canon
  section's 16 bullets; verdict words in full; no
  TODO/TBD/pending/placeholder strings; header roots extended;
  independence carries the continued-PREPARE isolation facts and the
  honest post-filing 64CF39A3 read.  All four claimed radio sends exist
  in the sent log (P10 5C864323, 499D2533, 72FFF54F; P6 A735172D).

No overstated sentence found: the survival list is qualified to the
(c) derivations and cited kernel rows, and the report's "stops at that
complete spare, as required" is accurate — the seed's EXECUTE step
mandates one docket row per pass ("one row discharged whole"), which
overrides the 157.1 plan's four-spare-plus-closeout ambition.  Process
notes for the next PLAN, no correction required: (i) three spares
(MPLUSN, UNDERCUT, L614RECHECK) remain open — pose one per pass under
the seed law, then the closeout; (ii) the plan's "closeout
unconditional this iteration" clause was unsatisfiable under the seed's
one-row law and should not be re-posed in that form; (iii)
`report/harness/subkappa/__pycache__/` is git-ignored (checked) — no
commit pollution.

FINGERPRINT: (appended below after all writes.)

FINGERPRINT (157.1): token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-stream hash — the corpus surface carries no tracked diff and
no untracked file outside the excluded node tree and memory; the report
and harness live under the node tree, outside this hash by design).
Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Fable 5 (claude-fable-5) — 2026-08-01T08:42:21Z — 157.2

Central product: `report/report.md` section MPLUSN ((a)–(e) + verdict,
refuted-as-stated on resolution, mathematical, dependency, citation, and
evidence surfaces), with the tracked harness `report/harness/mplusn/`
(check_n_family.py, exact_deficit_probe.py, resolution_probe.py,
audit_author_gating.py, README) and the reconciled Header, Independence,
and Batch ordering sections.

Verdict: **SURVIVED** — not refuted by this pass.

What was re-run fresh (all from `tmp/audit/157.2/`, judged by printed
output): the harness green leg (PASS; 4,088 N1 windows, 3,232 forcing, 33
vacuity, 4,088 gap pairs, 4,096 quotient-first N2 states, 1,113 boundary
triples); all three negative controls (rc 1 at the named inputs —
`(d,g,d_next,k)=(1,1,1,0)`, cylinder `0^1 1^2`, seed `2^16-3` with
injected +1); the gating reproducer against a freshly archived pinned
evidence tree (rc 0, all four DEFECT REPRODUCED lines: bridge 23-word
scope-24 green, dictionary ceiling-13 32/32 green, trend block-1
corruption rc 0 with no FAIL channel, R2 11-block 20/20 green); the
author's own `deficit_trend.py 20` (prints `-delta_hat = -22465548` at
block 20, rc 0 unconditionally — no failure channel, confirmed by code
read: the MATCH string at line 79 is display-only); the exact big-integer
block-20 probe (author 22,465,548 vs exact 22,477,159, difference
11,611; the probe's floor is `(3**o_t).bit_length()-1`, genuinely exact);
the resolution probe positive (43 arithmetic `M+` hits itemized, zero
named M-plus spellings, exactly three bridge N-family headings) and its
virtual-`THEOREM M-plus` negative control (rc 1).

Independent auditor checks beyond the harness: the author constant
`29234206027478508735 / 2^64 = 1.58478948...` is visibly not
`log2(3) = 1.58496250...`; `(53*const)>>64 = 83` against the exact floor
84 certified by the printed integer comparisons
`2^84 < 3^53 < 2^85`; the error model (`~1.73e-4 * O_t`) reproduces the
block-20 discrepancy (`1.73e-4 * 67.1e6 ≈ 11,610`); the limit
certificate `3^12 = 531441 > 524288 = 2^19` gives
`4*log2(3) - 5 > 4/3` strictly, and the author's own exact block-20
ratio `22477159/16777216 ≈ 1.33975` corroborates the corrected limit
against the page's `4/3`.  Attacked text confirmed present at the pin:
N1(5)'s `δ̂/L_i → 4/3` (bridge line 242), N1(3)'s `δ̂ ≥ 1` hypothesis
(line 234), COROLLARY N1′'s "any argument whose only input ... is an
archimedean bound" ruling (line 244), the tracking page's `δ̂_i ≥ 0`
criterion crediting N1(3) (lines 357/371), and T5's lower-bound-only
`margin ≥ (4/3)L_i − O(i²)` on `reanchor_realizer_pinch` (line 270).
The report's "no separate unprimed COROLLARY N1 heading" is correct (the
line-29 index text and line-244 heading are both the primed corollary).

Contract check passed structurally: six MPLUSN headings in order before
`## Batch ordering`; the 16-item walk corresponds one-for-one, in order,
with the canon section's 8 bulleted modes + 8 named patterns, and the two
pointed-elsewhere disciplines are addressed; verdict words in full; no
TODO/TBD/pending/placeholder and no tier assertion in the MPLUSN
sections; Header roots extended (bridge, T5 source, resolution-inventory
roots — the T5-source read is licensed by the plan's (e) clause and
disclosed); Independence carries this pass's four isolation facts and the
no-new-arrivals inbox state (sole UUID 64CF39A3, body unopened this
pass); Batch ordering files SUBKAPPA and MPLUSN and hands up UNDERCUT and
L614RECHECK explicitly.  The survival list was checked item-by-item: the
nine displayed δ values are backed by the dictionary driver's exact
bit-length recomputation (`delta = (Lam.bit_length()-1) - t_i - L_i`,
checked against the displayed list, PASS read in the fresh rerun
stdout), and every other surviving fragment has an exhibited leg.  All
ten claimed radio sends exist in the sent log (P10 6AFFE902, 204BA968,
457F8E04, 165F6BB2, 70961C7E, 383A3E35, 59D1819E, 333C2448; P9 C98F9BAC;
P6 F9A34554 with the verdict in the subject).  README states the
exact-arithmetic discipline and the quotient-first disjointness; no
machine-local interpreter paths in the tracked harness.

No overstated sentence found.  Process notes for the next PLAN, no
correction required: (i) two spares remain (UNDERCUT, then L614RECHECK) —
one per pass under the seed law, then the closeout with `node finish`;
(ii) the gating reproducer needs >2 minutes wall clock (my first rerun
attempt hit a 120 s timeout; rerun with a generous window — the README
makes no runtime claim, so this is a rerun-ergonomics note, not a
defect); (iii) `report/harness/mplusn/__pycache__/` is git-ignored
(untracked-clean confirmed by `git status` showing only the harness dir
itself).

FINGERPRINT: (appended below after all writes.)

FINGERPRINT (157.2): token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-stream hash — the corpus surface carries no tracked diff and
no untracked file outside the excluded node tree and memory; the report
and harness live under the node tree, outside this hash by design).
Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Fable 5 (claude-fable-5) — 2026-08-01T09:32:54Z — 157.3

Central product: `report/report.md` section UNDERCUT ((a)–(e) + verdict,
refuted-as-stated on the mathematical consequence-sentence and
evidence-gating surfaces), with the tracked harness
`report/harness/undercut/` (check.py, mutate_author.py, README.md) and
the reconciled Header, Independence, Batch ordering, and
`memory/state.md` surfaces.

Verdict: **SURVIVED** — not refuted by this pass.

What was re-run and re-derived fresh (all from `tmp/audit/157.3/`, my
own `git archive` extraction of the pinned lead, judged by printed
output):

- Author baseline from frozen bytes via the page's verbatim
  `python3 main.py`: rc 0 with both PASS first lines and the report's
  exact counts (1,523 seeds / 1,719 sources / 1,145 undercuts, three
  own-implementation controls firing; 1,526 orbits / 2,377 pairs /
  3,389 C1 blocks / 694 telescopes, mutation tallies
  1,496/1,468/1,468/546).
- MY OWN mutation A (the live `tallies['mut_d'] += 1` increment changed
  to `+= 0` in a copied frozen tree): `main.py` stayed rc 0, printed
  both PASS lines and `'mut_d': 0` — the advertised four-control firing
  result is not exit-determining; DEFECT REPRODUCED independently of
  EXECUTE's reproducer.  Mechanism read from pinned code: `main()`
  prints `PD-BLOCK CHAIN CHECK PASS` before the tally print and no
  assertion touches any mutation tally.
- MY OWN mutation B (red control: `lhs += 1` inserted before the C4
  bank-identity assert): rc 1 at `('battery', 27, 3, 'C4 bank
  identity')` — the author's mathematical clause channels are genuinely
  red-capable, matching EXECUTE's twelve-case manifest (eleven red +
  the one disclosed green defect).
- The tight-case refutation ground re-derived by hand from the pinned
  bytes: the sharpness sentence "tight at `x_{r_t} = 13, J_t = 1`"
  confirmed at page line 116; the page's own definitions (line ~46:
  `D_u = a_{r_u}`, `a_k = v2(x_k+1)`) give `D_t = v2(14) = 1`, and
  (D)'s own `Q_t > 0` forces `h_t = ceil(Q_t/5) >= 1`, so
  `J_t = D_t − h_t <= 0`, never 1.  The integer certificate
  `13^24·2^39 = 298407879296195459704416306334760173568` against
  `40^24 = 281474976710656000000000000000000000000` was verified with
  my own python.
- Tracked harness from the delivered path: positive leg rc 0 printing
  the report's exact witness record (seed 447, anchors [4,9,15,23],
  `x_rt=767`, `D_t=8`, `Q_t=1`, `h_t=1`, `J_t=7`,
  `target_deep_adequate: False`,
  `advertised_tight_case_admissible: False`, 576 boundary step-law
  checks on `2^N−1/−3/−5`); all four negative controls rc 1 at the
  named inputs (false anchor 22 at seed 447; reversed exact integer
  pair; the impossible tight tuple; injected `+1` at step 0 of
  `2^16−3`).  The tight-case leg is computed, not hardcoded: it decides
  `1 − ceil(Q/5) == 1` over the complete feasible domain `Q in {1..5}`
  (larger `Q` violates (D)'s own `J_t >= 0`), and its negative control
  fires.  Disjointness verified by code read: `check.py` evaluates pd
  by direct pairwise future-score comparison while the author builds
  suffix-maximum arrays and a chain walker.
- The withdrawn cascade attack checked for honesty: the pinned (B)
  text introduces `p'` as a target "satisfying the same deep
  hypotheses"; seed 447's target has depth 8 with `K = 23 < 30`, so
  target adequacy fails, and an adequate cascade target forces
  `h_t = D_t`, `J_t = 0` — the report files the dual reading in (c).2,
  (d), and the verdict, and does NOT ride the cascade; the P10
  correction `CA7E205A` expressly withdraws it.
- (e) live reads re-performed at audit time: parent tip
  `e24c889429b39bf2fca01a5f1a312d8d18ce4a16`; L332/L334/L379/L577/
  L578/L579 `proved|1`, L683 `proved|2`, L336 `proved|0`, L527 open —
  all matching the report's dependency section.
- Contract: six UNDERCUT headings in order at report lines 1825–2175
  before `## Batch ordering`; the 16-item walk corresponds one-for-one,
  in order, with the canon section's 8 bulleted modes + 8 named
  patterns, and the two pointed-elsewhere disciplines are addressed;
  verdict words in full; no TODO/TBD/pending/placeholder and no tier
  assertion in the UNDERCUT sections; Header roots carry the undercut
  lead; Independence carries this pass's four isolation facts and the
  no-new-arrivals inbox state (sole UUID `64CF39A3`, body unopened this
  pass); Batch ordering files UNDERCUT and hands up L614RECHECK
  explicitly.  All five claimed radio sends exist in the sent log
  (P10 41445164, C9363493, 86299F8F; P10 correction CA7E205A; P6
  B26EF16A with the verdict in the subject).  `memory/state.md` is
  updated and timeless.

No overstated sentence found: the verdict rides only the two grounds
the evidence supports (the inadmissible advertised tight tuple and the
ungated advertised mutation-firing result), the cascade withdrawal is
disclosed in every surface that mentioned it, and every survival claim
is qualified to an exhibited leg.  Process notes for the next PLAN, no
correction required: (i) the aggregate `report/harness/README.md`
run-block and detail paragraphs cover recurrence/pdhorizon/l604card/
l605card/subkappa/mplusn but were not extended with the undercut
sub-harness — wire it in during the closeout pass (the undercut README
is self-contained, so the report contract is satisfied as filed);
(ii) one spare remains (L614RECHECK) — one row per pass under the seed
law, then the closeout with `node finish`.

FINGERPRINT: (appended below after all writes.)

FINGERPRINT (157.3): token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-stream hash — the corpus surface carries no tracked diff and
no untracked file outside the excluded node tree and memory; the report
and harness live under the node tree, outside this hash by design).
Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Fable 5 (claude-fable-5) — 2026-08-01T10:13:41Z — 157.4

Central product: the L614RECHECK spare filed whole in
`report/report.md` (six exact headings before `## Batch ordering`,
verdict `refuted-as-stated` on three surfaces) with the tracked
harness `report/harness/l614recheck/` (`check.py`,
`audit_author_gating.py`, `README.md`), plus the closeout
reconciliation (title, Header roots, Independence, Batch ordering,
aggregate `report/harness/README.md` wiring, terminal memory).

VERDICT: SURVIVED — not refuted by this pass.

Every load-bearing leg was re-derived fresh from the artifacts in
`tmp/audit/`, never from the record's self-assessment:

- Surface (i), the 2-adic gluing attack, is EXHIBITED, not asserted:
  the pinned `_proof.md` COROLLARY 1 closes with "every finite-window
  input consumed is true of it, and the tail inputs are true of `w`
  itself. So the composition's conclusion fails on an object
  satisfying all its inputs" — two objects (the finite-prefix integer
  realizer; the infinite word) glued into "an object", read directly
  from my own `git archive` extraction of the pin.  The statement text
  embeds the same hybrid ("w satisfies every one of those inputs, and
  … its realizations have no bank…"), and the instrument class
  expressly admits the infinite-tail inputs, so the report's
  both-readings-fail argument in (d) matches the stated text.  The
  card's own scope line (integrality of nu(w) open) confirms no single
  object is supplied.
- Surface (ii), the evidence-gating defect, reproduced TWICE
  independently: (1) my own injection — copy the pinned tree, set
  `results[0]["raw_parity_word_is_exact"] = False` immediately before
  the final gate — printed `RESULT PASS`, returned 0, and wrote JSON
  with the leaf `false` under aggregate `PASS`; (2) the tracked
  `audit_author_gating.py` run fresh printed all three
  `*_mutation_stays_green=True` and `DEFECT REPRODUCED`.  The quoted
  scope sentence exists at the pin (the driver docstring's "Exits 0
  iff every check is true and every control fires") and is false: the
  gate at main.py:395 reads only the cached aggregates computed at
  lines 262/earlier.  The unmutated baseline reproduced first
  (`RESULT PASS`, rc 0, empty stderr).
- Surface (iii), dependencies, verified live: `git show
  main.collatz.g1:math/lemmas.md` at parent tip
  `e24c889429b39bf2fca01a5f1a312d8d18ce4a16` prints L600, L601, L614
  `proved|0`; the pinned proof expressly consumes "LEMMA A, THEOREM 2
  and the COROLLARY" of L600 and L601's route-(i) identification —
  COROLLARY 2's proof opens on L600's COROLLARY.  The batch reading
  follows the L605CARD precedent already accepted in this report
  (THETA2 refuted L600's evidence surface; SUBKAPPA's plausible L601
  referent filed refuted-as-stated).
- Report-killer hunt 1 (claimed-but-not-exhibited attack): none — both
  attacks exhibited as above.
- Report-killer hunt 2 (decoration legs): none — the tracked
  `check.py` positive leg passed (628 saturation-family hops,
  exhaustive descending-cylinder uniqueness `9359 mod 16384`, banks
  `1008783,1276741,2423813`), and all five negative controls
  (`score clearance cylinder bank boundary`) returned 1 with
  `failing_input=` lines naming their inputs (`depth schedule [4,9]`;
  `seed 2^32-3, step 0, injected shortcut image +1`; …); the
  saturation-family leg's failing input is the `boundary` mutation;
  the gating auditor goes red if the author gate is repaired (README
  states it; the script gates on all three reproductions).
- Disjointness verified by code read: `check.py` enumerates every odd
  residue DESCENDING over the finite cylinder (`range(modulus-1, 0,
  -2)`) and computes clearances by all-later-anchor maxima — no
  author `A/D/C` recurrence, no modular inverse, no author module
  import.
- Contract: six L614RECHECK headings in order at report lines
  2205–2528 before `## Batch ordering`; the 16-item (b) walk maps the
  canon section's 8 bulleted modes + 8 named patterns one-for-one in
  order, with the two pointed-elsewhere disciplines addressed;
  verdict words spelled in full; no tier assertion, no
  TODO/TBD/placeholder in the new sections; Header roots now carry
  the four-file card; Independence carries this pass's four isolation
  facts, the empty subscription table, and the unchanged sole inbox
  UUID `64CF39A3`; Batch ordering files all five rows and all four
  spares with none handed up; the title is reconciled to delivered
  content.  All four claimed radio sends exist in the sent log at
  their stated priorities (P10 `1AAA0520`, P10 `04167168`, P7
  `3E7D361F`, P7 `12B4E09C`).  `memory/state.md` is terminal (the
  sole-spare-open line removed; no forward-looking lines);
  the aggregate harness README wires undercut and l614recheck —
  both process notes from the 157.3 audit are discharged.

No overstated sentence found: the verdict rides only the three
exhibited grounds; every survival claim in (c)/Verdict is qualified to
the finite seams the disjoint checker actually certified; the
corollary-vs-clauses split is stated on both the attack and survival
sides.  Process note for COMMIT: the tree also carries this pass's
plan file and the audit scratch under `tmp/` (git-ignored); the
lifecycle tail (gates, commit, final `node finish`) is COMMIT's.

FINGERPRINT (157.4): token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-stream hash — the corpus surface carries no tracked diff and
no untracked file outside the excluded node tree and memory; the report,
harness, and plan live under the node tree, outside this hash by
design).  Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle`
exported first:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_recycle/.fractal/main.collatz.g1.verify_mint_recycle/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
