---
name: spine_potential/L683_garcia_tal_floor/evidence/verify/fidelity_report
title: L683 whole-statement fidelity audit
desc: |
  The non-author steward's whole-statement fidelity audit closing
  L683's tier-2 gate: the pinned ledger row restated with its scope
  fences, the type of Collatz.L683.claim checked against it across
  the eight kernel modules and connector surfaces at the frozen
  commit, the staged author record audited rather than trusted, and
  the verdict fidelity-confirmed. Mathematical correctness is outside
  the commission; the sole question is statement fidelity.
tags: []
sources: []
created: 2026-07-31T22:16:15Z
updated: 2026-07-31T22:16:15Z
---

# L683 whole-statement fidelity audit

- **Vehicle:** `main.collatz.verify_l683_fidelity` (non-author verify steward)
- **Branch:** `main.collatz.verify_l683_fidelity`
- **Frozen commit:** `7840f2ce30cbd07cdf88029c005e29590e612c18`
- **Claim surfaces read from the freeze:** `math/lemmas.md` (L683 row),
  `math/spine_potential/L683_garcia_tal_floor/_index.md`,
  `math/spine_potential/L683_garcia_tal_floor/evidence/main.py`, and the eight
  modules under `lean/Collatz/SpinePotential/L683_GarciaTalFloor/`.
- **Connector surfaces read from the freeze:** `lean/Collatz/Core.lean`, its
  four internal modules, and
  `lean/Collatz/G2Divergence/OddPointExtraction.lean` with its internal
  `L393_ExactFactorization` import chain.
- **Author record audited, not trusted:** only the four commissioned files
  of the kernel node's staged `l683_triple` record, kept at this claim's
  `evidence/verify/staged_record/` (record bodies unchanged there except one
  path-law repair; the markdown copies carry a prepended wiki frontmatter
  block, so record line numbers cited below count from the original
  frontmatter-free bodies).
- **Path placeholders in quoted recipes and transcripts:** `<steward>/` is
  this verify steward's session node home (scratch outside the durable
  corpus); `<frozen>/` is its frozen-tree extraction `<steward>/tmp/frozen`
  of the frozen commit.

The proof's mathematical correctness is outside this commission. The sole
question is whether the type of `Collatz.L683.claim` renders the complete L683
ledger statement without a weakening, an undisclosed convention, or hidden
vacuity.

## (a) Restatement

The pinned L683 row says all of the following, with the negative clauses kept
as scope fences rather than silently discarded:

1. The map is the positive-integer shortcut map
   \[
   T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even},\end{cases}
   \qquad x\in\mathbb Z_{\ge1}.
   \]
2. The quantifier is universal over every positive starting value and hence
   every actual forward shortcut orbit from such a value.
3. The hypothesis “divergent” means that the actual shortcut-clock sequence
   \(k\mapsto T^k(n)\) tends to infinity. This is also the explicit wording of
   pinned L529; pinned L325(a) records that, for positive shortcut orbits,
   unboundedness and tending to infinity are equivalent.
4. The first conclusion concerns **all odd values on that same actual orbit**,
   in occurrence order. If they are \(x_0,x_1,\ldots\), then
   \(\sum_p 1/x_p\) converges.
5. The row strengthens (4): the reciprocal series over **every actual shortcut
   time**, \(\sum_{k\ge0}1/T^k(n)\), converges.
6. “FLOOR” is the corpus name for (1)–(5), not an additional conjunct.
7. No downstream kill is concluded. In particular, the row does not assert
   existence of a divergent orbit, does not decide L526/L527/L528/L529, and
   does not import the dependency-held L393(a) consequence sentence.
8. There is no `3n-1` counterpart theorem. The evidence's finite twin control
   is expressly a machinery control, not a mathematical conclusion of L683.

Thus the positive mathematical proposition to be rendered is exactly the
universally quantified implication in atoms 1–5, while atoms 6–8 constrain
what must **not** appear in the theorem type.

## (b) Checklist verdicts

### Named check 1 — whole-statement restatement

**Independent verdict: passes the byte comparison.** The restatement above was
made from pinned `math/lemmas.md:467`; pinned claim-page lines 13–25 reproduce
the same text. Every quantifier, map branch, domain fence, both convergence
conclusions, the non-existence/non-consequence fences, and the twin disclaimer
are carried above.

### Named check 2 — per-hypothesis rendering table

| Ledger atom | Exact Lean rendering at the pin | Verdict |
|---|---|---|
| Odd branch \((3x+1)/2\) | `Core/Maps.lean:34-35`, `if ... else (3 * n + 1) / 2`; `Fidelity.lean:20-22` pins the unfolded equation | faithful |
| Even branch \(x/2\) | `Core/Maps.lean:34-35`, `if n % 2 = 0 then n / 2`; `Fidelity.lean:20-22` | faithful |
| Domain \(\mathbb Z_{\ge1}\) | `Statement.lean:30`, `∀ n : ℕ, 1 ≤ n →` | faithful |
| Every actual orbit | `Statement.lean:30` universally quantifies `n`; `OddPointExtraction.lean:16-17` uses `collatzT^[k] n` | faithful |
| Divergent | `OddPointExtraction.lean:15-17`, `Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop`; pinned L529 spells out the same limit | faithful |
| Odd points | `OddPointExtraction.lean:19-21`, subtype `{k : ℕ // Odd (collatzT^[k] n)}` | faithful |
| Reciprocal \(1/x\) | `OddPointExtraction.lean:23-25`, real inverse of the actual iterate | faithful |
| Odd-point series converges | `Statement.lean:19-20`, `Summable` over the odd-time subtype; `OddPointExtraction.lean:425-449` gives an equivalence with the natural-indexed successive odd values | faithful |
| Full actual-orbit series converges | `Statement.lean:23-24`, `Summable (tOrbitReciprocal n)` over all `k : ℕ` | faithful |
| Both conclusions under the same hypotheses | `Statement.lean:29-31`, one implication whose conclusion is the conjunction in filed order | faithful |
| No downstream/existence/shell conclusion | `Statement.lean:29-31` has no extra conjunct; its comment at lines 11–12 identifies the prose as scope disclosure | faithful omission of non-conjunct prose |
| No twin theorem | Neither `statement` nor `claim` has a sign/twin parameter or conclusion | faithful omission of non-conjunct prose |

The bridge is definitional: `Proof.lean:16-17` proves
`statement ↔ GarciaTalFloor` by `Iff.rfl`; `Proof.lean:29-30` gives
`claim : L683.statement`. No table row is weakened, strengthened, silent, or
rendered through an undisclosed convention.

### Named check 3 — vacuity hunt

**Independent verdict: no hidden trivialization.** The attack distinguishes
the row's disclosed logical conditionality from junk-value or empty-domain
vacuity:

The complete statement-bearing inventory is: the two named summability
predicates and `statement` in `Statement.lean:18-31`; the definitionally equal
primitive predicate `GarciaTalFloor` in `QualitativeTarget.lean:46-50`; and
`statement_iff_garciaTalFloor`, `claim_from_census`, `claim_from_dyadic`, and
`claim` in `Proof.lean:16-30`. `Fidelity.lean` adds anonymous elaboration
examples and a `#print axioms`, but no new exported proposition or claim. The
three proof declarations all inhabit the same `L683.statement`, so none can
evade a weakness by choosing a different surface.

- `n : ℕ` is restricted by `1 ≤ n` (`Statement.lean:30`), so the total map's
  junk value at zero is outside the quantified domain.
- `QualitativeTarget.lean:54-65` proves every iterate of a positive start is
  positive. Hence real inversion at zero cannot turn an actual reciprocal into
  zero.
- `OddPointExtraction.lean:303-310` constructs
  `ℕ ≃ OddTOrbitTime n` for every positive `n`. Thus the odd-time index type is
  nonempty and infinite, not an empty/finite subtype on which `Summable` is
  automatic.
- `TOrbitDiverges` unfolds directly to a nontrivial `Tendsto` proposition
  (`OddPointExtraction.lean:15-17`); it is not a Boolean/default, selected
  subsequence, or definitionally false proposition.
- The universal statement **is** logically true if no divergent positive orbit
  exists. That is the row's intended and claim-page-disclosed conditional
  shape, not hidden vacuity; L683 does not assert such an orbit exists.

The preserved Lean probe typechecked a primitive transcription, the positive
iterate/nonzero-reciprocal facts, and the natural-indexed odd-time equivalence.
It also contains separate examples for (i) the logically vacuous implication
under an assumed absence of divergent orbits and (ii) an inhabited `atTop`
divergence proposition, so those two notions cannot be conflated. Its command
and printed output are in section (d).

### Named check 4 — map, divergence, odd-point, and constant conventions

**Independent verdict: faithful.** Pinned L260 fixes exactly the two shortcut
branches used by `collatzT`; `Core/Maps.lean:30-35` uses the same constants and
same parity-before-step convention. Pinned L529 identifies “diverges” with
`T^k(n) → ∞`, exactly `TOrbitDiverges`. The odd-time subtype tests parity of
the value before applying the next step, and the reindex theorem proves it is
exactly the sequence of successive Syracuse odd values. The only numerical
constants in the row's mathematical proposition are `3`, `1`, and `2`; each
occurs literally in the map definition, and the positive-domain cutoff `1`
occurs literally in `1 ≤ n`. There is no hidden analytic cutoff or finite cap.

### Named check 5 — axiom and dependency surface

**Independent verdict: standard trio only; no foreign claim dependency.** I
enumerated imports from the explicit 17-file pinned Collatz closure rather than
trusting the manifest. The eight modules close through `Collatz.Core`, its four
internal modules, `OddPointExtraction`, and the
`L393_ExactFactorization/{FakeDiv,Factorization,Definitions}` connector chain;
all remaining imports are Mathlib. A comment-insensitive source scan found no
`axiom`, `opaque`, `partial`, `unsafe`, `macro`, `implemented_by`,
`native_decide`, `sorry`, or `admit` in code. The only claim namespace in code
is `Collatz.L683`; the textual `Collatz.L393` occurrence is a comment expressly
denying a claim surface.

Each connector was extracted by a path-explicit `git archive` at the same
freeze; `<steward>/tmp/execute/d3_internal_extract.txt` records the commands, each
printed connector path, and the import walk through its first Mathlib-only
boundary. `<steward>/tmp/execute/d6_static_scan.txt` records every import and both the
raw and comment-insensitive token scans.

A fresh build of the tracked Lean tree—first delimited by an empty
`git diff <freeze> HEAD -- lean/`—printed
`Build completed successfully (8783 jobs).` Independent `#print axioms` calls
for `statement_iff_garciaTalFloor`, `claim_from_census`,
`claim_from_dyadic`, and `claim` each printed exactly
`[propext, Classical.choice, Quot.sound]`. The universal audit then printed
`audited 4207 constants in 128 modules, 28 claims: AUDIT PASS`. Only after
these checks, pinned `Manifest.json:476-486` was consulted: it corroborates the
same trio, `depends: []`, the exact pretty statement, and only the expected
`statement`/`claim` surface.

### Named check 6 — author correspondence cross-check

**Independent verdict: the rendering claims are substantively true, with four
locator/reproduction defects in the author record.** The correspondence was
opened only after section (c)'s attack list had been fixed. Its rendering
claims cross-check as follows.

| Author-record claim | Frozen location independently checked | Result |
|---|---|---|
| map/domain and divergence (`statement_correspondence.md:29-30`) | `Core/Maps.lean:34-35`, `Statement.lean:29-31`, `OddPointExtraction.lean:15-17`, `Fidelity.lean:20-29` | located and exact |
| odd-time reciprocal/reindex (`:31`) | `OddPointExtraction.lean:19-25,303-310,425-449`, `Fidelity.lean:31-55` | located and exact |
| full series and common quantification (`:32-33`) | `Statement.lean:19-31`, `Fidelity.lean:59-87,91-100`, `Proof.lean:16-17` | located and exact |
| rigid claim and two same-type packagings (`:35-49`) | `Proof.lean:19-30`; both routes call the shared `o3d_dyadic_card_le` census core | located and exact; not independent proof routes |
| negative scope disclosures (`:71-81`) | absence exhibited directly in `Statement.lean:29-31` | located and exact |
| no foreign L-claim dependency (`:104-107`) | explicit closure scan plus pinned `Manifest.json:482` | located and exact |

The supplied SHA-256 list was path-adjusted onto the `git archive` extraction;
all eight module digests and the pinned manifest digest printed `OK`.

The four record defects are exact and repairable, but none changes the frozen
Lean theorem type:

1. `statement_correspondence.md:19` cites `math/lemmas.md:466`; frozen line 466
   is L647 and L683 is line 467. Repair: change `:466` to `:467` for this
   freeze (or use a stable L683 locator).
2. `statement_correspondence.md:33` attributes an `rfl` row transcription to
   “CONVERGE's own” check without a frozen file/line locator. Repair: cite the
   equivalent pinned checks at `Fidelity.lean:63-70` and `Proof.lean:17`, or
   adopt a frozen probe.
3. `statement_correspondence.md:169-175` offers a placeholder command for a
   `tmp/attack/verify_l683_candidate.sh` driver absent from the permitted
   four-file record. Repair: stage the byte-pinned driver or replace the
   placeholder with a command runnable from committed bytes.
4. `LANDING.md:15-19` invokes historical
   `tmp/review/ReviewProbe706.lean`, also absent from the frozen subject and
   permitted record. Repair: adopt that probe or cite a pinned replacement.

The author record is also silent on the two strongest general-domain vacuity
risks: why `OddTOrbitTime n` is infinite for every positive `n`, and why real
inverse never sees zero on such an orbit. Those gaps in the prose are closed by
the frozen theorems at `OddPointExtraction.lean:303-310` and
`QualitativeTarget.lean:54-65`, respectively. Historical custody comparisons,
gate counts, and quantitative side claims outside statement rendering were not
used as fidelity evidence.

### Canonical failure-mode checklist

Proof-correctness modes outside statement fidelity are marked not applicable
rather than left silent.

| Canonical or named mode | Fidelity-audit verdict |
|---|---|
| “Almost all” upgraded to “all” | no such quantifier transport in the theorem type |
| Induction presupposes termination | not applicable to the statement surface |
| Probabilistic/averaging heuristic as proof | not applicable to the statement surface |
| Circular use of a Collatz-equivalent statement | not applicable to type fidelity; dependency surface checked separately |
| Exceptional set dropped | no exception or almost-all qualifier occurs in the row or type |
| 2-adic conjugacy misuse | not applicable; the theorem type is an actual positive natural orbit statement |
| Finite verification overreach | twin evidence is excluded from the type exactly as the row requires |
| Relaxed/averaged convergence for actual convergence | absent: both conclusions use actual `collatzT^[k] n` values |
| Model-class transport instead of entailment | not applicable |
| Finite instances asserted uniformly | no finite cap appears in the theorem type |
| Consequence sentence stronger than display | downstream kill sentence is absent from the type |
| Sequence inventory bound dropped | odd points are explicitly the full actual odd-time subtype; the inventory attack is section (c) |
| Reproducibility note mismatch | four author-record locator/rerun defects are exhibited above; independent replacements are in section (d) |
| Verdict-word ambiguity | final verdict is written in full below |
| Certified-bracket routine returns a cap artifact | not applicable to the theorem type or audit harness |
| Decorative harness with no failing input | each executable leg's concrete failing mutation is named in section (d) |

## (c) Weakest steps re-derived

This attack list was fixed **before opening the author correspondence, pinned
manifest entries, any `audits.md`, or any other grading record**. These are the
four renderings with the greatest risk of concealing a weakening.

1. **Divergence.** Bottom-up chain: `TOrbitDiverges n` unfolds at
   `OddPointExtraction.lean:15-17` to `Tendsto` of `collatzT^[k] n` from
   `atTop` to `atTop`; `collatzT` unfolds at `Core/Maps.lean:34-35` to the
   two-branch shortcut map. The quantifier is the full actual clock, not a
   chosen subsequence. Pinned L529 uses the identical limit formulation, so no
   stronger hypothesis has replaced the row's vocabulary.
2. **Odd-point inventory.** `OddTOrbitTime n` is exactly the subtype of all
   actual times carrying odd values (`OddPointExtraction.lean:19-21`). The
   recursively extracted Syracuse values occur at `oddPointTime n j`
   (`:184-202`); no other odd time is skipped (`:246-291`); strict monotonicity
   and surjectivity assemble the equivalence `ℕ ≃ OddTOrbitTime n`
   (`:293-310`). The first series therefore ranges over the whole successive
   odd-point inventory, not a finite or selected family.
3. **Reciprocal convergence.** `tOrbitReciprocal n k` is the real inverse of
   the actual natural iterate (`OddPointExtraction.lean:23-25`). Positivity is
   preserved at every iterate (`QualitativeTarget.lean:54-65`), excluding the
   inverse-at-zero junk convention. `Summable` over the odd-time subtype is
   reindexed by an actual equivalence to `Summable (fun j =>
   (oddPointValue n j)⁻¹)` (`OddPointExtraction.lean:425-449`), which is exactly
   the row's \(\sum_p1/x_p<\infty\).
4. **The full-orbit strengthening.** `fullOrbitReciprocalSummable n` unfolds
   at `Statement.lean:22-24` to `Summable (tOrbitReciprocal n)` with the
   implicit domain `k : ℕ`. It is conjoined—not substituted for the odd
   conclusion—at `Statement.lean:29-31`. Thus every actual shortcut time is
   included, with no dyadic window, eventual-tail, or odd-only restriction.

## (d) Strongest attack

The strongest attack was a two-pronged attempt to make the proposition pass
while losing content: empty the odd-time domain, or delete the full-orbit
conjunct. Both attacks fail on frozen definitions and executable checks.

### Author digest custody check

The author's manifest was path-adjusted, without changing either hash or
subject filename, onto the frozen extraction and checked from the repository
root:

```sh
BASE=<frozen>
REC=math/spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record/LANDED_DIGESTS.sha256
ADJ=<steward>/tmp/execute/LANDED_DIGESTS.final.adjusted.sha256
awk -v base="$BASE" '{ if ($2 == "lean/Manifest.json") \
  { path = base "/" $2 } else \
  { path = base "/lean/Collatz/SpinePotential/L683_GarciaTalFloor/" $2 }; \
  print $1 "  " path }' "$REC" > "$ADJ"
shasum -a 256 -c "$ADJ"
```

The complete printed check was:

```text
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/CensusAssembly.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/CensusCore.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/Dyadic.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/Fidelity.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/O3dFundamental.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/Proof.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/QualitativeTarget.lean: OK
<frozen>/lean/Collatz/SpinePotential/L683_GarciaTalFloor/Statement.lean: OK
<frozen>/lean/Manifest.json: OK
```

The preserved transcript `<steward>/tmp/execute/gate_digest_fresh.out` additionally
prints status `0`. Any one-byte change to a frozen subject is the concrete
failing input.

### Static semantic/digest attack with destructive self-test

From the repository root:

```sh
<steward>/tmp/venv/bin/python \
  <steward>/tmp/execute/docket_check.py \
  --frozen <frozen> \
  --record math/spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record \
  --self-test
```

The relevant printed output was:

```text
PASS positive universal hypotheses and full conjunct
PASS odd-time natural reindex
PASS forbidden-token scan (17 explicit pinned Collatz files)
PASS sha256 CensusAssembly.lean
...
PASS sha256 Statement.lean
PASS sha256 lean/Manifest.json
PASS mutation self-test: deleting the full-orbit conjunct is caught
VERDICT: semantic statement checks pass; author-record locator/rerun defects exhibited
```

The complete output is `<steward>/tmp/execute/docket_check.out`. The self-test actually
removes the full-orbit atom from an in-memory copy and requires the checker to
reject it. Other concrete failing inputs are a changed required statement
atom, a changed author-listed byte, or any banned proof token in the explicit
closure.

### Structurally disjoint Lean transcription and vacuity probe

The local `lean/` bytes were first shown identical to the freeze by a delimited
empty diff. Then:

```sh
cd lean
lake build
lake env lean \
  ../<steward>/tmp/execute/L683FidelityProbe.lean
lake exe audit --check
```

The build printed `Build completed successfully (8783 jobs).`; the probe
printed:

```text
[0, 2, 1, 5, 2]
Collatz.L683.statement : Prop
Collatz.L683.claim_from_census : L683.statement
Collatz.L683.claim_from_dyadic : L683.statement
Collatz.L683.claim : L683.statement
'Collatz.L683.statement_iff_garciaTalFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.L683.claim_from_census' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.L683.claim_from_dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.L683.claim' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The audit printed
`audited 4207 constants in 128 modules, 28 claims: AUDIT PASS`.
Complete transcripts are `<steward>/tmp/execute/full_lean_build_confirm.out`,
`<steward>/tmp/execute/lean_probe.out`, and `<steward>/tmp/execute/lean_audit_check.out`. The probe
independently spells the primitive statement rather than aliasing
`L683.statement`, constructs the general odd-time equivalence and positivity
facts, and separates disclosed conditional vacuity from definitional collapse.
A deleted primitive conjunct, changed map branch/value, unavailable odd-time
bijection, zero positive-orbit reciprocal, or extra axiom changes its printed
surface or makes elaboration fail.

### Frozen evidence scope reproduction

The claim wrapper and its referenced canonical evidence were extracted from
the freeze and run using only Python 3.13.12 standard-library exact arithmetic:

```sh
<steward>/tmp/venv/bin/python \
  <frozen>/math/spine_potential/L683_garcia_tal_floor/evidence/main.py
```

It ran the canonical four-leg aggregator, including the structurally disjoint
word-first reverse-lift reproduction, and ended:

```text
D1 VERDICT: author parity and translation counts reproduced disjointly
signed affine identity checks: 3900
failure input: --sign 0 is rejected by argparse
R5 TWIN VERDICT: the arithmetic sparsity theorem is sign-twin safe
OVERALL PASS -- all four verify legs green
L683 OVERALL PASS -- canonical verify legs green
```

The twin check is explicitly finite (`max-n 300`, depth `12`, census powers
through `18`), so this is evidence-scope control, not proof of a twin conjunct.
The printed failing inputs also include `--branch-shift-multiplier 2`,
`--delta2-num 200`, and `--start-j 28`. Full exact-integer output is
`<steward>/tmp/execute/pinned_l683_evidence.out`.

## (e) Dependency check

At filing time I made the sanctioned read-only copy with
`git show main.collatz:math/lemmas.md` and parsed only L260, L261, L315, and
L683. It printed:

```text
L260 status=proved tier=2 lean=`Collatz.L260.claim` stale_mark=False
L261 status=proved tier=2 lean=`Collatz.L261.claim` stale_mark=False
L315 status=proved tier=2 lean=`Collatz.L315.claim` stale_mark=False
L683 status=proved tier=1 lean=`Collatz.L683.claim` stale_mark=False
```

The live L683 statement is unchanged (now at live line 469). L260/L261 fix map
conventions and L315 fixes the corpus position, but none is a proof premise of
L683. The independent source scan and pinned manifest both show no imported
L-claim dependency (`depends: []`). Thus no stale or missing dependency
undermines the fidelity adjudication. This report does not change any tier.

## Independence

The four required isolation checks were run before subject reading and replayed
at close:

1. `git branch --show-current` printed
   `main.collatz.verify_l683_fidelity`; tracked changes before the audit were
   confined to this node's seeded surfaces.
2. `.git/MERGE_HEAD` was absent, the bounded merge log was empty, and no merge
   was performed. `git merge-base HEAD main.collatz` printed the frozen commit
   `7840f2ce30cbd07cdf88029c005e29590e612c18`.
3. `git rev-parse <freeze>^{commit}` resolved exactly that object. Every subject
   byte was extracted with path-specific `git archive <freeze> ...`; a
   delimited `git diff <freeze> HEAD -- lean/` was empty.
4. PREPARE found two automatically wired subscriptions and removed them before
   any feed was read. The sealed verify profile thereafter printed an empty
   subscription set and `0 unread (0 total; --all shows everything)`; no
   KILL/STOP message was present.

The exact subject extraction was:

```sh
git archive 7840f2ce30cbd07cdf88029c005e29590e612c18 \
  lean/Collatz/SpinePotential/L683_GarciaTalFloor \
  math/lemmas.md \
  math/spine_potential/L683_garcia_tal_floor \
  lean/Manifest.json \
| tar -x -C <frozen>
```

Its bounded listing printed exactly the eight modules
`CensusAssembly.lean`, `CensusCore.lean`, `Dyadic.lean`, `Fidelity.lean`,
`O3dFundamental.lean`, `Proof.lean`, `QualitativeTarget.lean`, and
`Statement.lean`; the claim page `_index.md`, `evidence/_index.md`, and
`evidence/main.py`;
and the two singleton files `math/lemmas.md` and `lean/Manifest.json`.
`<steward>/tmp/execute/d0_extraction.txt` preserves the full printed paths.

The plan itself contains a custody contradiction: its Mission section pins
`7840f2ce...`, while stale PREPARE boilerplate names `009a3af4...`. The docket
does not exist at the stale object, whereas the branch's merge-base and all
mission/custody premises resolve at `7840f2ce...`. PREPARE reported this seed
defect to the commissioner (radio message `75C2E196`) and, per the plan's own
disposition, this audit proceeded only at the Mission pin.

No inbox/feed, `audits.md`, or grading record was read before the independent
attack list was fixed. No other node estate was read except the
four explicitly permitted author-record files. Every search named an explicit
file or directory; there was no repository-wide search, unscoped listing grep,
or process listing. No subject, `math/`, `wiki/`, or `helm/` file was written.
The author's correspondence was evidence to attack, never authority.

## Verdict

**fidelity-confirmed.** At frozen commit
`7840f2ce30cbd07cdf88029c005e29590e612c18`, the type of
`Collatz.L683.claim` faithfully renders the L683 ledger statement whole: the
positive universal domain, exact shortcut map, actual-clock divergence, the
complete odd-point reciprocal series, and the full actual-orbit reciprocal
series all occur with the filed quantifier order and constants. There is no
material omission, weakening, strengthening, undisclosed convention, or hidden
definitional vacuity.

The four author-record defects in named check 6 concern stale/unavailable
locators and historical rerun reproducibility; the frozen theorem type itself
independently survives all checks. The theorem remains conditional on a
divergent positive orbit, with no known witness and no downstream or twin
conclusion. The tier consequence is the commissioner's to book; this verifier
asserts none.
