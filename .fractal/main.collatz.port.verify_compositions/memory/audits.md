---
name: audits
desc: The in-loop audit ledger — one verdict entry per iteration on the central product.
tags: []
sources: []
created: 2026-07-31T19:25:55Z
updated: 2026-07-31T19:25:55Z
---

# audits

## Claude (Fable 5) — 2026-07-31T19:25:55Z — 118.1

**Central product:** the verify report at
`.fractal/main.collatz.port.verify_compositions/report/verify_report.md`
(with harness at `report/harness/`), verdicts C1–C8 over the two pinned
docket cards.

**Verdict: REFUTED.**

**Defect 1 (decisive — C4's "decisive counterexample" is invalid).** The
report claims C4 refuted-as-stated by exhibiting, on the tight ladder
`(3,1),(4,3),(A,1) A>=5`, the permanent fiber `E_1(0) = {0,1}` and
concluding "the finite nonsingleton prefix at J=1 is an exact stopping
certificate." A finite stopping certificate must be sound over EVERY valid
extension of the finite prefix. Fresh audit computation
(`tmp/audit/c4_dropper.py`, card-(RF) reimplemented independently,
brute-force cross-checked): at EVERY depth J on that ladder the all-zero
prefix admits a valid extension that drops — seed `2^{A_J}` reads 0 through
rung J and gives `|E_{J+1}| = 1` (e.g. seed 8: readings (0,8),
`E_2 = {8}`). No finite prefix certifies the plateau, so the card's
sentence ("the only finite stopping certificate is the trivial one
`|E_J|=1`") SURVIVES the exhibited attack. The report conflates an
(undetectable) permanent plateau with a (finitely detectable) certificate —
a distinction the pinned card itself draws ("It does not claim a finite
observer can recognize the final plateau"). The harness leg
(`nonsingleton_stopping_counterexample` in `verify_l315.py`,
`l315_result.json`) verifies ONLY plateau-permanence along the all-zeros
reading — it passes whether or not the card's sentence holds (the
audit-charge report-killer: a leg with no failing input); its "conclusion"
field is asserted prose, not a computed check. Corroboration from the live
ledger read: the exhibited ladder is exactly L691(iv)'s optimum ladder
`L*`, whose `{0,1}` whole-family collision is recorded corpus content the
pinned card itself cites (Question 3(i)/(iv)) — permanence of that fiber
refutes nothing. What survives of the report's C4 finding, at most: the
card's Theorem-6 proof covers `3<=k<=Q'` plus `k=Q'+1` (R1); the lossy
`k=2 < Q'+1` dropper case is not spelled out on the card (and on the
exhibited tight ladder k=2 IS the R1 boundary case, covered) — a coverage observation about the
proof, not the exhibited refutation.

**Defect 2 (verdict-vocabulary misuse — C1, C3, C8).** The charter defines
refuted-as-stated as "the pinned statement fell"; the report's own
checklist rows repeat it. C1/C3/C8 are labeled refuted-as-stated while the
report's own body states their mathematics SURVIVED (C1: "Mathematical
reconstruction survived"; C3: "survived, including under the post-repair
semantic reading"; C8: "The reach lemma/counts survived"). The ground in
each case is the (e) dependency standing (live L690/L601/L684–L689 at
`proved | 0` — facts I re-read from `git show main.collatz.port:math/lemmas.md`
and confirm), which the seed explicitly instructs to file as the dual
reading "and the commissioning chain classifies" — the cards carry the
tier-0 conditionality in-statement. Issuing refuted-as-stated for a
dependency-standing outcome mislabels surviving statements as fallen and
preempts the chain's classification.

**Correction applied (labels only, per this seat's pen):** C4's (d)
decisive-counterexample claims and dependent (b)/(e) rows corrected with
an audit-correction note; the four Verdicts bullets (C1, C3, C4, C8)
corrected to evidence-supported labels (attack outcome in charter
vocabulary + (e) standing recorded for the chain); the C1 (b)
cross-reference to C4's refutation corrected; RECORD.md reconciled. The
re-pose of C4's (d) strongest attack (and any verdict the repaired
analysis warrants) is the next PLAN's to pose — the report as corrected
carries no unsupported refutation claim and the findings radio must not
ship the withdrawn C4 refutation.

**Audited-state fingerprint (run after all writes, corrections included):**
token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash:
this node's whole product lives under the node tree (excluded by design;
the token certifies the corpus surface alone), and the corpus surface
carries no tracked diff and no untracked file. Exact command run, from the
worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_compositions/.fractal/main.collatz.port.verify_compositions/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_compositions/.fractal/main.collatz.port.verify_compositions/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_compositions/.fractal/main.collatz.port.verify_compositions`.

## Claude (Fable 5) — 2026-07-31T20:12:41Z — 118.2

**Central product:** the completed verify report at
`.fractal/main.collatz.port.verify_compositions/report/verify_report.md`
(harness beside it at `report/harness/`), now carrying final full-word
verdicts C1–C8, including the re-posed C4 filed **refuted-as-stated**.

**Verdict: SURVIVED** — not refuted by this pass.

**What was re-run fresh (all judged from printed output, exact integers):**

1. **The decisive C4 exhibit, by an independent route.** Fresh script
   `tmp/audit/c4_certificate_recheck.py` (built on the 118.1 audit's own
   card-(RF) reimplementation, independent of the report harness):
   on `(3,1),(4,3),(A,1)`, rung parameters `(8,5,1,3)/(16,11,1,5)/`
   `(2^A-3,1,3)` confirmed; `E_1(1) = {5,6}` by (RF) and brute;
   `c = 11*5 mod 8 = 7 >= S' = 5` (R1: no keeper); all four one-rung
   extensions `{2:[6],4:[13],7:[5],10:[14]}` singletons by (RF) == brute;
   singletons persist to depth 10; keeper grid `{7,15}` empty below the
   `M'-D' = 5` threshold. The report's giant greedy-L(6) size-2 census
   satisfies the exact identity `keepers + singletons/2 = 2^65` (grid
   size), an independent consistency check.
2. **Harness battery quick run** (`--max-k 1000`): printed
   `L315 INDEPENDENT HARNESS: PASS` including the new REFUTATION line.
3. **Mutation audit fresh:** all six mutations killed (`AssertionError`,
   exit 1 each), including the Theorem-6 drop-block move and the k=2 wrap
   threshold shift — both new legs have real failing inputs; the
   decoration leg (`nonsingleton_stopping_counterexample`) is gone from
   the harness.
4. **Contract checker fresh:** `REPORT AND HARNESS CONTRACT: PASS`
   (headings, 16 checklist rows per component, full-word verdicts,
   C4 result keys, RECORD.md pointer).

**Why the C4 verdict word stands.** The exhibit is not the withdrawn
plateau argument: it is a forced-singleton certificate supplied by the
card's own R1 at a no-keeper maximal-size prefix, and it directly falsifies
the unqualified pinned sentence ("the only finite stopping certificate is
the trivial one `|E_J|=1`") and the docket's "singletons the exact
decidable boundary" under their plain readings. The plan's verdict rule is
met: the card claims the consequence with "Consequently", unfenced, while
Theorem 6's own hypothesis is `3<=k<=Q'`.

**Residual defense, noted for the findings radio (not a defect in the
filing):** the card's Theorems 1–2 commentary ("does not claim a finite
observer can recognize the final plateau — that impossibility is Theorem 6
below") suggests a narrower permanence-recognition reading of "stopping
certificate". The report does not quote-and-dispatch that reading in (d) as
the plan's borderline clause contemplated. It does not change the outcome:
under the narrow reading the exhibit leaves Theorem 6's moral intact (the
report itself scopes "Theorem 6 proper remains valid in its stated range"),
but the consequence sentence then rests on k=2 / maximal-size-dropper cases
the card nowhere proves — an unproved load-bearing step presented as a
consequence, still a refutation-charge success — and the report's own wrap
analysis (C4 (c) steps 1–2) supplies the missing argument. The
per-component summary radioed at COMMIT should carry this one-sentence
nuance so the commissioning chain grades with both readings visible.

**Audited-state fingerprint (run after all writes; no corrections were
needed this pass):** token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the
empty-input hash: the whole product lives under the node tree (excluded by
design), and the corpus surface carries no tracked diff and no untracked
file. Exact command run, from the worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_compositions/.fractal/main.collatz.port.verify_compositions/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_compositions/.fractal/main.collatz.port.verify_compositions/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_compositions/.fractal/main.collatz.port.verify_compositions`.
