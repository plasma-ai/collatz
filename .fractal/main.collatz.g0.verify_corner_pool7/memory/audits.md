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
