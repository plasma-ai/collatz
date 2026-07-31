---
name: audits
desc: |
  The attached-audit ledger: one entry per iteration verdict on the
  detached EXECUTE seat's central product, with correction extensions
  and the audited-state fingerprint.
created: 2026-07-31T01:50:52Z
updated: 2026-07-31T01:50:52Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T01:50:04Z — 77.1

**Central product:** the lot 1 (L619 second cycle) verdict-bearing section of
`report/report.md` plus the preserved harness (`harness/extract.sh`,
`harness/lot1_l619/`).

**Verdict: REFUTED** — narrowly, on two overstated harness-coverage labels in
the report; the lot 1 verdict itself and every load-bearing leg survived
re-execution and are untouched.

1. Report §Lot 1 (b), closing commentary: "the minted budget and mod-4
   clauses have discriminating legs and independent controls." Overstated for
   the mod-4 clause: its discriminating leg is the AUTHOR's row (f) (the
   `(3x+1) % 4 == 0` conjunct fails on any non-1-mod-4 residue class),
   exercised via the rerun, plus the verifier's prose re-derivation in (c)(3).
   No independent verifier leg and none of the seven planted controls targets
   the mod-4 clause. "Independent controls" is unsupported as applied to it.
2. Report §Lot 1 Harness and legs: "five independent attack-leg rows."
   Overcount: `scope_inventory` is a fence-documentation row (it checks fixed
   constants against the stated bound 2 <= k <= 122; its only failing input is
   its own mutated probe k=123), not an attack on the claim. Four rows are
   attack legs. The harness's own summary string `5/5 independent attack legs
   passed` (audit.py) shares the overcount — harness text is work, not label,
   so its repair is named for the next PLAN, not edited here.

**What survived my re-execution (all fresh, from
`tmp/audit/lot1_run_audit.out` and `tmp/audit/lot1_controls_audit.out`):**

- The load-bearing witness reproduced by my own read of the committed bytes at
  the pin: frozen `evidence/main.py:147` sets `last_odd` to the maximum odd
  index below k, then searches for an odd index strictly after it — identically
  empty; the advertised landing-time row cannot fail. Fresh probe: 0 firings
  among 393,233 exhaustive word-prefix inputs through length 14.
- Adjudicating run exit 0 with every report count matched exactly: author
  16/16 with byte-identical regenerated `result.json`; 1,386 fibres / 42,987
  orderings / 1,386 unique odds-first minima; 400 fresh exponent pairs; 70,777
  rotations including the nonminimum even element 2; 189 near-boundary pairs +
  4,096 fresh prefix states.
- Controls run exit 0, 7/7 fired, including author K+1 -> 14/16 and the
  D-for-D+1 witness `(b,f)=(4732072587778593411131,46)` as reported.
- Extraction integrity: `tmp/frozen/.../evidence/main.py` SHA-256 equals the
  `git show` bytes at pin `95fc8d11`; `.frozen-pin` correct.
- (e) re-checked live at parent tip `019f0313` (= the report's filing tip,
  unmoved): L2 proved/tier 2; L230, L370, L371 proved/tier 1; zero `stale`
  tokens on those four rows; L588 open, consumed only in fenced Part II —
  matching the frozen card's `depends_on` exactly.
- Restatement fidelity (a) checked against the frozen card: the element-form
  clause 1 matches the card's "moreover, none is an ELEMENT" strengthening;
  clause 2 and the fences match; the card's evidence page consumes all 16
  driver rows ("exits 0 iff all 16 pass"), so the vacuous row sits on the
  pinned surface — the narrow refuted-as-stated verdict word is correctly
  applied and does not overclaim.

**Repair shapes for the next PLAN (work, not labels — not edited here):**
harness `audit.py` summary string overcounts attack legs (5/5 -> 4 attack +
1 fence-documentation row); optionally add an independent mod-4 leg or planted
control if lot-1 harness completeness is wanted before the pooled report
files.

**Correction extension (2026-07-31T01:52Z):** both overstated labels are
corrected in `report/report.md` — §Lot 1 (b)'s coverage sentence now states
the budget clause's independent legs/controls and the mod-4 clause's actual
coverage (author row (f) via rerun + re-derivation (c)(3), no independent
verifier leg or control); §Harness and legs now counts four attack-leg rows
plus the `scope_inventory` fence-documentation row and names the harness
summary line's overcount. The lot 1 verdict line (`refuted-as-stated`, the
evidence-gating witness) stands as filed. No other surface touched.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the tracked project diff and untracked project files
outside memory and the node tree are both empty: the corpus surface is
untouched, as the verify fence requires). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`.

## Claude Fable 5 (claude-fable-5) — 2026-07-31T02:55:07Z — 77.2

**Central product:** the lot 2 (block_compression, cover-pricing walling
brick) verdict-bearing section of `report/report.md` (§Lot 2, verdict
**refuted-as-stated**) plus the preserved harness
(`harness/lot2_block_compression/`) and Piece 0's lot-1 harness repair
(`harness/lot1_l619/audit.py` summary split, `run.sh` mod-4 planted control,
report §Lot 1 label updates).

**Verdict: SURVIVED** — not refuted by this pass. Every load-bearing leg
re-ran fresh under my own commands and every reported count, constant, and
witness reproduced exactly.

**What I re-ran and re-derived (fresh, from `tmp/audit/lot2/`):**

- Adjudicating driver `audit.py --root tmp/frozen --scratch <own scratch>`:
  exit 0, `SUMMARY 6/6 independent attack legs adjudicated`, identical
  findings to the report — FINDING finite_closure (4^91 =
  6.13e54-point family, finite closure ≠ nondegenerate interval), FINDING
  truncation_bound (all-(5,2) prefix, c_k92 < 3 < 1995/601), PASS
  corrected_finite_net (N_occ >= 1200537821090292873155, leaves >=
  600268910545146436578), FINDING decimal_precision (T60−T0 =
  −48605.299…, T80−T0 = +0.4388…), FINDING horn_floor_direction (P(4)=6
  vs one-word actual language), FINDING evidence_gate_mutations (4 rc=0
  sites), FINDING membership_reproducibility (docstring 65,536 vs loop 256).
- Controls `controls.sh`: 8/8 CONTROL FIRED, each with a concrete failing
  assertion — every survivor leg has a demonstrated failing input (the
  lot-1 vacuity catch applied and passed).
- Lot-1 repaired harness both modes: run prints the corrected split
  (`4/4 independent attack legs; 1/1 fence-documentation row`), controls
  print 8/8 including `author evidence rejects mod-4 residue mutation
  (exit=1)`; the mutation runs on a copy with a uniqueness guard — frozen
  bytes untouched.
- Gate battery `scripts/test.sh`: exit 0, `steward gate battery: all green`.
- Dependency check re-executed myself: `git show main.collatz.g0:math/lemmas.md`
  at tip `019f03137a4d3ed1b31b8a8a7550edd2dd9689b9` (same tip the report
  records) — L118/L229/L230/L370/L371 proved tier 1 no stale mark, L526
  open, L573/L574/L575 and L619 proved tier 0, matching report (e) including
  its two filed readings of the L619 mention.

**Hand-checked mathematics the verdict rides:** the four exact map constants
(r = 64/243, 128/243, 128/729, 256/729; c = 211/81, 665/243), both extreme
fixed points ((211/81)/(115/243) = 633/115; (665/243)/(601/729) = 1995/601),
the counter-witness inequality (c_k92 = 3(1−(2/3)^k92) < 3 < 1995/601, so the
all-(5,2) error strictly exceeds r_max^91|I|), and the horn-2 countermodel's
logic (subset premise yields an upper envelope, not a floor). All correct.

**Witness fidelity at the frozen bytes (my own reads):** page lines 128–145
(Lemma D's closure identification + r_max^91|I| corollary) and 190–192 (the
P(n) floor sentence) say what the report claims; `comb_membership.py:40`
(65,536) vs its `range(4**4)` loop; `full_modulus_congruence.py:91` prints
FAIL without a failing exit; restatement (a) items 1–5 match the frozen
Lemma A identity, Lemma C union-pieces floor, IFS system, scope paragraph,
and the census's own prose-judgment label. Independence item 3's pin-parent
fact verified: `95fc8d11^` = `af14b436…` = the merge-base.

**Coverage note (not a defect):** I did not re-run the nine author-engine
invocations myself; I read the captured `tmp/execute/lot2_rerun_77.2.out`
(stamp 77.2, `AUTHOR RERUN SUMMARY 9/9`) and independently reproduced the
load-bearing constants through the adjudicating driver, which the verdict
actually rides. Bounded-audit judgment.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — corpus surface untouched). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`.

## Claude Fable 5 (claude-fable-5) — 2026-07-31T03:35:48Z — 77.3

**Central product:** the lot 3 (signed_residual_carry) verdict-bearing section
of `report/report.md` (§Lot 3, lines 591–817) plus the preserved harness
(`harness/lot3_signed_residual_carry/`, 14 planted controls, six independent
mathematical/scope legs, three fence groups).

**Verdict: SURVIVED** — not refuted by this pass.

**What I re-ran fresh (all under `tmp/audit/lot3/`, judged from printed
output):**

- Pristine frozen engine from my own copy: exit 0, 21 PASS rows + terminal
  `INDEPENDENT RECHECK PASS: 0 failures`, quoted carriers reproduced
  (51,870 prefix states, 47 closed orbits, 15 representatives).
- Three of the four refutation witnesses reproduced by my own sed mutations
  on copies: `range(1, 400)` → `range(1, 1)` gives exit 0 + terminal PASS
  with `0 prefix states, bad=0`; dropping `34` from the line-266 tuple gives
  exit 0 with `14 representatives`; `prefix_states += 2` gives exit 0 with
  the false `103740 prefix states`. The fourth (zeroed closure domain,
  rc=0) exhibited by the preserved harness's `author_gate_mutations.py`
  in my fresh driver run.
- The adjudicating driver at its stated command, my own scratch dir: exit 0,
  6/6 independent legs + 3/3 fence groups, summary counts matching the six
  leg files and three fence files exactly (no overcount — the lot-1 catch
  applied and clean); the coverage-gate row honestly labeled FINDING, not
  PASS.
- `controls.sh` fresh: 14/14 controls fired, each with a discriminating
  assertion message; all six plan-mandated mutation families present.

**Contract checks (verify.md, clause by clause):** (a) restatement checked
against the frozen page clause by clause — faithful, including the sign-site
fence sentence and the tier-0/rung label; (b) canonical + named mode tables
present and consistent with my reruns; (c) weakest-step re-derivations'
claimed numbers (25,600 backwards-lift states; 32,767 words / 32,752
first-even valuations through length 14; Decimal 800/1000) all printed by the
fresh driver run; (d) strongest attack exhibited, witnesses at real line
numbers verified against frozen bytes (line 81 range, line 102 increment,
141–148 denominator-parity-only `bad_v2` vs the 139–140 comment, line 266
tuple containing 34, terminal gate 390–392 keyed only on FAILURES); (e)
dependency check re-evaluated against the LIVE parent bytes at tip
`019f03137a4d3ed1b31b8a8a7550edd2dd9689b9` (identical to the tip the report
recorded): L119/L183/L229/L230/L370/L371 proved, standing 1, no stale mark;
L118 not consumed (the page's sub-proof explicitly replaces the L118 route);
L526 open target. Verdict word spelled in full (`refuted-as-stated`); repair
shape named, not executed; no tier asserted.

**Report-killer hunt:** no claimed-but-unexhibitable attack found (every
quoted attack constant reproduced in my fresh runs); no leg that passes
regardless (all 14 controls fire; the engine-screening row itself names the
decorative author rows as the finding rather than blessing them).

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the corpus surface outside the node tree is
untouched). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Claude Fable 5 (claude-fable-5) — 2026-07-31T04:32:41Z — 77.4

**Central product:** the lot 4 (demand_set package) verdict-bearing section of
`report/report.md` (§Lot 4, verdict **refuted-as-stated**) plus the preserved
harness (`harness/lot4_demand_set/`, 8 attack legs, 12 verifier controls, 16
engine-screen mutations) and the updated independence section (including the
77.4 dead-predecessor quarantine note).

**Verdict: SURVIVED** — not refuted by this pass.

**Load-bearing witnesses reproduced by my own independent means (not the
harness's mutation code), all under `tmp/audit/lot4/`:**

- Title/body nomenclature: my own reads of the frozen bytes confirm
  `demand_set.md:3,25` say "for DE(b): HR, WR, CP exactly" while `:94-99`
  define DE_b as the W-question and `:125-130` say "Likewise DE_b(J) is
  obtained by dropping CP."
- Dangling citation: my own `find`/`grep` over the ENTIRE frozen tree —
  zero files matching `average_failure*`; the only mention of the name is
  the citing sentence itself (`demand_set.md:42-44`).
- Source acceptances: my own `sed` mutations on fresh copies —
  `range(8, 118)` → `range(8, 117)` (109 levels) and
  `if activation(p, r) >= 0` → `if True or ...` (active predicate dropped) —
  both print `"status": "pass"` with exit 0 from the pristine-interface run.
- Payload acceptances: my own JSON corruptions —
  `max_chosen_determinant` 667→9999 and row-0 `active_count` →77 — both
  accepted by `independent_audit.py` with exit 0 and empty `failures`; its
  output computes `maximum_selected_determinant` from its own recomputation
  and never compares the payload's advertised field
  (`independent_audit.py:267-283`, read by me).

**What I re-ran fresh (judged from printed output):**

- Adjudicating driver at its stated command, my own scratch: exit 0,
  8 legs, `restatement_findings=2`, `engine_false_content_acceptances=10`
  (4 source + 6 payload, names identical to the report), verdict line
  `refuted-as-stated`; every quoted count matches the report exactly
  (376/110/36,289 theorem-D; 115/252/8,184 HR; 43/145/67 WR; 39/9,722
  identity-9 with (8,13,12,455,1) and the residue-sensitive witness
  (4,11,1551,285407,23); CF 140 common digits from 800 terms).
- `controls.sh` fresh: 12/12 verifier controls fired, each with a
  discriminating assertion (leg coverage: restatement carrier, two
  theorem-D bookkeeping breaks, two HR identity breaks, WR coefficient,
  two identity-9 breaks, two CF breaks, dependency staleness, screen
  inventory 16≠17).
- `rerun.sh` fresh: 4 author engines exit 0, regenerated payload
  BYTE-IDENTICAL to the committed json, quoted carriers match
  (levels=110 cond3=68 undecided=0 max_d=667 direct=6 min_G=665/8@(6,8)),
  7/7 author controls fired.
- Dependency check re-executed myself: `git show main.collatz.g0:math/lemmas.md`
  at tip `1a6475f4f402b8044b5a38bc4a40260f64daa56f` (matches the report's
  recorded tip; the parent advanced since lot 3 — live read, sanctioned):
  L328 proved/ledger-1/no stale mark carrying exactly the CF-denominator
  interface `q_(k+1) < 360 * q_k^(133/10)` for all k >= 0; L372
  proved/ledger-1/no stale mark, identification-only role. Matches (e).
- Gate battery `scripts/test.sh` from the worktree: exit 0,
  `steward gate battery: all green`.

**Contract checks (frozen verify.md, clause by clause):** (a) restatement in
the verifier's own words, faithful to the frozen page including the DE_b/DE_sel
split and the sign-scope fence; (b) canonical + named mode tables itemized;
(c) three weakest steps re-derived (theorem-D equivalence incl. vacuous
conditionals; HR/WR constants — I hand-checked 14.3·(8/5) = 572/25 and the
(7)–(8) assembly; identity (9) incl. prime powers — I hand-checked the
coprime-to-6 and cross-powering steps at PLAN); (d) strongest attack exhibited
with witnesses at real line spans, all verified against frozen bytes by my own
reads (259 range, 266 active predicate, 236–240 known_head prefix pinning only
18 of 120 digits, 36–50 atanh tail, 525–530 terminal gate keyed only on
`failures`, 296–347 unchecked payload fields); (e) at the live tip with both
rows quoted; verdict word spelled in full; repair shape named, never executed;
no tier asserted.

**Report-killer hunt:** no claimed-but-unexhibitable attack (every witness
class reproduced by my own independent means above); no leg that passes
regardless (all 12 verifier controls fire with concrete assertions; the screen
inventory is itself guarded by a control). The 77.4 stamps are present on all
execute artifacts; the dead-predecessor quarantine is recorded in independence
item 9 and nothing from it was adopted.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the corpus surface outside the node tree is
untouched). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Claude Fable 5 (claude-fable-5) — 2026-07-31T05:33:05Z — 77.5

**Central product:** the lot 5 (hr_geometric_gap, HR pair) verdict-bearing
section of `report/report.md` (§Lot 5, lines 1134–1436, verdict
**refuted-as-stated**) plus the preserved harness (`harness/lot5_hr_pair/`,
6 independent legs, 13 planted verifier controls, 13-case engine screen)
and the memory state advance to the five-lot standing.

**Verdict: SURVIVED** — not refuted by this pass.

**Load-bearing witnesses reproduced by my own independent means (own code
under `tmp/audit/lot5/`, own CF digits from a two-precision Decimal
interval route, not the harness's or the author's):**

- Witness 2 (the G2 ten-level census): from my own convergents, at
  `(r,j) = (15,24)`: r admissible, `N_15 = 33873815 >= 0` (active),
  `G(15,24)` true, `W(15,24)` true, `d = |p_15 q_24 − p_24 q_15| = 13263`,
  and `gcd(2^13263 − 1, 3^13263 − 1) = 1` — a W/G survivor with `H_d = 1`
  at a listed level, killing the frozen page's lines 373–378 sentence
  ("every (W)/(G) survivor has H_d != 1" at the ten levels incl. 24).
- Witness 1 (the density consequence): my own matrix product for
  `w = 222222121212121111` gives trace 257579, det 1,
  `f(2^18) = 1196687361 > 0` with the vertex condition `2^18 > trace/2`
  satisfied — Perron root below `2^18`, so the periodic tail loses (G)
  though density `10/18 = 5/9 > 7/13`, killing line 330's "Above it, HR
  never fails" under either crossover reading.
- The blocked witness at density `52/98 = 26/49 < 7/13` survives
  (`f(2^98) < 0`, own computation) — supporting the crossover-endpoint
  finding (natural infimum = sigma*, not strictly above it).
- Censuses, own sweeps: (13,7) survivors = exactly the 13 rotations of
  `2^7 1^6`; (18,10) split 33,201 survive / 10,557 fail (sum 43,758 =
  C(18,10)); (18,11) zero failures among 31,824. All match the report.
- The sigma* bracket both directions by my own exact integer arithmetic
  (Pell + Fibonacci/Lucas pairs with directed integer-sqrt brackets at
  scale 10^60): `(1+sqrt2)^5296 phi^4704 < 2^10000 < (1+sqrt2)^5297
  phi^4703`.
- Engine acceptance class reproduced by my OWN sed mutation (not the
  harness's code): `cp_witness_periods.py` with `range(8, 118)` →
  `range(8, 117)` still exits 0 and prints the terminal `[N4] PASS
  (0 failures)`.

**Witness fidelity at the frozen bytes (my own reads):** page lines
327–336 carry the "Above it, HR never fails" reconciliation; 373–378 the
ten-level H_d sentence; 396–402 the pure-position "exactly" sentence with
window constant 1.864; `cp_witness_periods.py:155–158` is a bare print of
the ten-level sentence with no inventory computation; my own grep confirms
canonical `depth_free/main.py` references none of the four engines and no
frozen `.py` outside the engines themselves names their four payloads.

**What I re-ran fresh from the preserved harness at its stated commands
(own scratch, judged from printed output):** the adjudicating driver —
exit 0, `AUDIT PASS legs=6 findings=10 engine_false_content_acceptances=13
controls_required=13`, `VERDICT refuted-as-stated`, all ten FINDING rows
and all quoted counts identical to the report (160 common CF digits,
110 A/A'' rows, first active depth 6 — hand-checked N_3, N_4, N_5 < 0 <=
N_6 from my own convergents — 45/44 gap data, worst ratio 14/9, sharpness
last levels 60/158/322/649/1303, T_1(8) = 37 with next numerator
1012694259971, beta_10 949-alive/950-dead with G alive at 950 and 1100,
88/110 adjacent, 89/200 H-free, exceptional digit list, Cond_3 68/110 with
L0 = 17 at n = 13); `controls.sh` — 13/13 CONTROL FIRED with
`legs_covered=6` (summary counts cross-match the driver's
`controls_required=13`; the lot-1 overcount catch applied and clean);
`rerun.sh` — 4 pristine engines exit 0, 4 byte-identical payloads,
7/7 advertised author controls fired.

**Contract checks (frozen verify.md, clause by clause):** (a) restatement
in the verifier's own words, faithful including the standing/sign-scope
labels and the explicit decision to treat the three consequence sentences
and the ten-level census as claim surfaces; (b) canonical + named mode
tables itemized with per-row grades; (c) weakest steps re-derived (HR
algebra and closed form; the norm chain with the a = 0 endpoint repair
honestly labeled prose-repair-not-refutation; sigma directions; the
sharpness-family activation question answered with exact last levels and
the symbolic limit); (d) strongest attack exhibited with witnesses at real
line spans, all verified against frozen bytes by my own reads; (e) at the
live tip `1a6475f4f402b8044b5a38bc4a40260f64daa56f` — I re-executed
`git show main.collatz.g0:math/lemmas.md` myself: L328 proved/standing
1/no stale token, carrying exactly the CF-denominator consumption
interface `q_(k+1) < 360 * q_k^(133/10)`; L372 proved/standing 1,
identification/sign-site role — matching the report's (e). Verdict word
spelled in full; repair shapes named, never executed; no tier asserted.

**Report-killer hunt:** no claimed-but-unexhibitable attack — both
mathematical counterexamples, the blocked-density witness, the censuses,
the bracket, and one engine acceptance were reproduced by my own
independent means above; no leg that passes regardless — all 13 verifier
controls fire with concrete assertions and the screen inventory is itself
guarded by a control (`engine_screen_inventory`). The 77.5 stamps are
present on the record and all execute artifacts; the record's
`RECORD.md:61` correction note (the provisional G2 wording superseded by
the counterexample) is honest bookkeeping, consistent with the filed
report.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the corpus surface outside the node tree is
untouched, as the verify fence requires). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Claude Fable 5 (claude-fable-5) — 2026-07-31T06:28:05Z — 77.6

**Central product:** the lot 6 (corner re-scope batch vs pool4 license)
verdict-bearing section of `report/report.md` (§Lot 6, verdict
**refuted-as-stated**), the pooled wrap (six-lot summary table, independence
items 1–12, exact-debt closure), the preserved harness
(`harness/lot6_corner_rescope/`, 8 legs, 8 planted controls), and the memory
state advance to the closed six-lot standing.

**Verdict: REFUTED** — narrowly, on two report label surfaces that
misdescribe the frozen `mixed_rung.md` exit-contract sentence; the lot 6
verdict itself, both refutation witnesses, every other per-surface grade,
the harness, and the wrap survived my independent attack.

1. Report §Lot 6 (b) grading table, `mixed_rung.md` row: grade **BROADER
   THAN THE IMPLEMENTATION** with witness "Lines 382–394 say the checker
   exits 0 iff all of its stated checks pass." My own read of the frozen
   page shows its ONLY exit-contract passage (lines 383–393; no other
   iff/exit sentence exists — own grep) splits the contract per program:
   `census.py`/`independent_audit.py`/`kill_tests.py` "exit 0 iff all their
   checks pass"; `per_site_certificate.py` "exits 0 iff its failure set
   equals EXACTLY the certified baseline." That failure-set iff is TRUE of
   the frozen implementation (`if ALL_FAILS == EXPECTED_FAILS`), and the
   level-deletion mutant even satisfies it. The prose is accurate to the
   implementation; what the evidence supports is narrower: the sentence's
   "repaired per pool4 lot 6" provenance overstates license-fidelity
   because the gate it describes is strictly weaker than pool4's exhibited
   exact-advertised-totals control gate (pool4 report.md:2270–2275, own
   read).
2. Report §Lot 6 (b) named-pattern row "Reproducibility notes are claims:
   refuted" closes with "The M21-X 'exits 0 iff' sentence fails under the
   level-deletion witness." Same misdescription: the witness kills the
   GATE's license-completeness, not the frozen sentence's truth.

**What survived my independent re-execution (own scratch `tmp/audit/lot6/`,
judged from printed output I produced now):**

- Refutation witness 1 (L573 false attribution), by my own reads: frozen
  `L573.../_index.md:219-225` attributes and ADOPTS "pool4's own
  conditional-clear ('if the commissioner classifies…')"; my own greps for
  "conditional-clear" and "commissioner classifies" over the ENTIRE frozen
  pool4 node tree exit 1 (absent); pool4 report.md:893–908 (own read)
  rules the opposite: "the only contract-compliant whole-row verdict is
  `refuted-as-stated`", explicitly rejecting the fragment-level reading.
- Refutation witness 2 (M21-X coverage acceptance), by my OWN mutation
  (authored by my own script, not the harness's): `range(3, 14)` →
  `range(3, 13)` on the frozen `per_site_certificate.py` prints 81,254
  certified sites (T=37,756, H=43,498) instead of 146,008 (T=64,711,
  H=81,297), retains exactly the five base failures, and prints
  `FAILURE SET == CERTIFIED BASELINE ... exit 0` (artifact
  `tmp/audit/lot6/own_mutant/own_drop_j13.out`).
- The preserved harness end-to-end from the frozen extraction and my own
  live-ledger pull: all 8 legs PASS, `LOT6 VERDICT: refuted-as-stated`,
  both repair shapes, then all 8 planted controls FLIPPED
  (`tmp/audit/lot6/rerun1.out`, exit 0) — no leg passes regardless; each
  control names the failing input.
- Exact-match grades spot-checked at frozen bytes by my own reads: L575
  mirrored twin transport (1 mod 4, v_2(x-1), 5→7→5 witness) + 15+13=28
  counts + honest 071D1582 re-scope annotation; L574 J=91 fence + general-J
  budget warning in statement AND proof + positive-Δ domain
  (2,014,585/2,015,538, 953 skipped) + bracketed 44-row correction at
  `evidence/verify/report.md:935-936`; L618 two-implementations sentence
  with rational-elimination cross-check (`_proof.md:24-28`); L573 statement
  conditionality (`_index.md:55-70`) honest, conditional on L575 at
  tier >= 1 while recording its tier-0 standing.
- License fidelity of the report's anchors: pool4:638–643 ("additional and
  conditional… does not use them") and pool4:2270–2275 (exact advertised
  totals gate) read by my own sed — the report's license readings are
  faithful; the exact-totals condition IS load-bearing in pool4's exhibited
  standard, so refutation 2 and the "sound in direction but incomplete"
  replacement-judgment grade are correctly calibrated.
- Clause (e) live, by my own `git show main.collatz.g0:math/lemmas.md`
  (parent tip 1a6475f4, unchanged): L372 proved/tier 1; L573, L574, L575,
  L618 proved/tier 0; the ledger's only `stale` tokens sit on L302/L303 —
  none of the five rows. Matches the report's (e).
- Contract completeness: (a)–(e) present per claim; canonical + named mode
  tables itemized; verdict words spelled in full; repair shapes named,
  never executed; no tier asserted; pooled summary lists all six lots;
  independence section items 1–12 carry the boundary facts including the
  lot-6 closing sweep; debts section names none dropped.

**Repair executed at this seat (labels only, next entry extension):** the
two report rows above are corrected to what the evidence supports; the lot
verdict line and both filed witnesses stand untouched.

**Correction extension (2026-07-31T06:31Z):** both misdescribing label
surfaces are corrected in `report/report.md`, each carrying a bracketed
audit note naming the old text: the §Lot 6 (b) grading-table row for the
`mixed_rung.md` exit-contract sentence now reads **ACCURATE TO THE
IMPLEMENTATION; OVERSTATES LICENSE-FIDELITY** with the failure-set-iff
reading and the provenance-clause defect as its witness; the named-pattern
row "Reproducibility notes are claims" now locates the overstatement in the
"repaired per pool4 lot 6" provenance rather than asserting the sentence
fails under the level-deletion witness. `memory/state.md` carries no
instance of the misdescription (own grep, no matches). The lot 6 verdict
line (`refuted-as-stated`), both filed refutation witnesses, the repair
shapes, and every other surface stand as filed. No harness or corpus byte
touched.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the tracked project diff and untracked project files
outside memory and the node tree are both empty: the corpus surface is
untouched, as the verify fence requires). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
