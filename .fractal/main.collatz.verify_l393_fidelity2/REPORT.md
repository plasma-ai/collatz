# L393(a)+(b) hypothesis-fragment transcription-fidelity audit

**Overall verdict: `transcription-defect`.**  The frozen Lean fragment itself
faithfully renders the filed clauses (a)+(b), carries no fake-DIV premise in
clause (a), states only the filed direction in clause (b), renders the dip cost
exactly, stays on the standard axiom trio, creates no claim surface, and does
not consume clauses (c)/(d).  The commissioned subject nevertheless includes
the staging record, and that record is not accurate against the frozen bytes:
its `README.md` gives stale SHA-256 digests for `Definitions.lean` and
`FakeDiv.lean`.  Because `transcription-faithful` requires an accurate staging
record as well as a faithful fragment, the overall verdict is
`transcription-defect`.  No claim tier, row move, `lean:` pin, or grant is
asserted or recommended by this verdict.

## Vehicle and freeze

- **Verify vehicle:** `main.collatz.verify_l393_fidelity2`, a fresh-context
  non-author steward.  The fragment author is the kernel lane; the filed-clause
  author chain is g2p; the commissioner is `main.collatz`.  This vehicle is none
  of those authors.
- **Pin A (filed statement and fragment):**
  `5b452fa9fb5e61463189df82519fdd0ab2ec0603`.
  Read by `git archive` from:
  `math/lemmas.md`,
  `math/g2_divergence/L393_exact_factorization/_index.md`, and all three files
  under `lean/Collatz/G2Divergence/L393_ExactFactorization/`.  The full pinned
  `lean/` tree was separately archived for the build and audit.
- **Pin B (staging record):**
  `d058271760b9f342a0d1643258633452f47d7818`.
  The sole authorized outside-node read was by `git archive` from
  `.fractal/main.collatz.kernel/staged/l393/README.md`,
  `l393_ab_correspondence.md`, and `SHA256SUMS`.
- **Scope:** clauses (a)+(b) only.  Clauses (c)+(d), L393's whole-row tier, and
  any claim-surface grant are outside the audit.

The mandatory first act after extracting Pin B was:

```text
$ (cd .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_d0582717/.fractal/main.collatz.kernel/staged/l393 && shasum -a 256 -c SHA256SUMS)
README.md: OK
l393_ab_correspondence.md: OK
```

Thus the defect below is in the checksum-authenticated README content; it is
not an extraction or transmission error.

## (a) Restatement

For every positive orbit of the accelerated Collatz map (T) that diverges,
enumerate its odd values (x_0,x_1,\ldots) and write

\[
e_p=\sum_{j<p}v_j,
\qquad R_p=\frac{3^p}{2^{e_p}},
\qquad P_p=\prod_{j<p}\left(1+\frac1{3x_j}\right),
\qquad y_p=\frac{x_p}{R_p}.
\]

Let `FLOOR` mean that every such divergent orbit has
\(\sum_j 1/x_j<\infty\).  Say that an orbit is cofinally tame when some
natural (W) has arbitrarily late indices (p) with (R_p\le 2^W); for these
positive ratios this is the filed condition \(\liminf_pR_p<\infty\).  Its
complement is (R_p\to\infty).

Clause (a) partitions divergent orbits along two independent binary axes:

1. cofinally tame versus (R_p\to\infty); and
2. summable versus nonsummable reciprocal mass.

`kill(DIV)` empties the tame/nonsummable cell, and `kill(FD)` empties the
drift/nonsummable cell.  Since those are exactly the two cells forbidden by
`FLOOR`,

\[
  \mathrm{FLOOR}\quad\Longleftrightarrow\quad
  \mathrm{kill(DIV)}\wedge\mathrm{kill(FD)}.
\]

The partition alone proves this equivalence; fake-DIV emptiness is not a
premise.

Clause (b) says that no divergent positive orbit is both cofinally tame and
reciprocal-summable.  Equivalently, within divergent orbits, tame cofinality
forces nonsummable reciprocal mass.  This implication is one-way: reciprocal
nonsummability is not asserted to force tame cofinality.  Consequently
`kill(DIV)` becomes equivalent to emptiness of the whole cofinally-tame side.
Moreover, for every (p,d,W\in\mathbb N), if (p) is (W)-tame and
\(x_p\ge2^d\), then

\[
  \sum_{j<p}\frac1{x_j}
  \;\ge\;
  3\ln 2\,\bigl(d-W-\log_2x_0\bigr).
\]

The hypothesis-form Lean carrier is slightly more general but points in the
safe direction.  It quantifies arbitrary indexed real coordinate packages for
the propositional factorization.  Its filed-facing clause-(b) wrappers quantify
positive real sequences (x:\mathbb N\to\mathbb R), valuation words
\(v:\mathbb N\to\mathbb N), and the exact Syracuse recurrence
\(x_{j+1}=(3x_j+1)/2^{v_j}\); they derive the transfer identity internally.
Actual positive integer orbits form a subclass.  The abstraction neither adds
a premise to clause (a) nor weakens a filed conclusion.

## (b) Checklist verdicts

Each canonical and named mode in `wiki/nodes/verify.md` is adjudicated.

1. **“Almost all” upgraded to “all” — not applicable.**  Every theorem is
   pointwise or universally quantified over the explicitly supplied family;
   no density-one premise occurs.
2. **Induction presupposing termination — not applicable.**  The only
   load-bearing induction derives the finite transfer identity at arbitrary
   (p).  It neither assumes nor concludes orbit termination.
3. **Probabilistic/averaging heuristic presented as proof — not applicable.**
   The fragment uses exact finite products, real-series summability, filters,
   and propositional case splits.
4. **Circular use of a Collatz-equivalent statement — absent.**  Clause (a) is
   a four-cell tautology after the two axes are defined.  Clause (b) takes the
   filed Syracuse recurrence, positivity, and odd-point divergence as explicit
   hypotheses; it imports no claim namespace.
5. **Exceptional sets dropped from density arguments — not applicable.**  No
   density or exceptional-set argument occurs.
6. **Two-adic conjugacy misuse — not applicable.**  No two-adic conjugacy or
   shift-to-integers transfer occurs in clauses (a)+(b).
7. **Finite verification overclaimed — absent.**  Exact test points in the
   independent harness are attack evidence only; the theorem is carried by
   Lean proofs, not extrapolated from samples.
8. **Relaxed/averaged dynamics substituted for the orbit — absent.**  The
   filed-facing wrappers use the exact Syracuse recurrence.
9. **Model-class transport instead of entailment — not applicable.**  No
   axiom-system extension is classified.  The real-coordinate generalization
   is checked directly as a weakening of carrier restrictions.
10. **Finite instances asserted uniform over an infinite family — absent.**
    Every uniform theorem displays all sequence and family quantifiers; no
    sample-derived constant is used.
11. **Consequence sentences as claim surfaces — checked.**  The exact
    factorization, the whole-tame-side identification, the one-direction fence,
    and the displayed dip cost were attacked separately.  Their Lean types
    match those four consequences.
12. **Sequence inventory bounds omitted — absent.**  Cofinal tameness is
    literally `∃ W : ℕ, ∀ M : ℕ, ∃ p : ℕ, M ≤ p ∧ R p ≤ 2^W`; the dip theorem
    quantifies `p d W : ℕ` and binds both hypotheses at the same (p).
13. **Reproducibility notes as claims — defect found.**  Pin B
    `README.md:30-31` and `:48-49` give module digests contradicted by the Pin A
    blobs.  The build/audit counts and the 17-declaration axiom statement do
    reproduce.
14. **Verdict words spelled in full — satisfied.**  This report uses only
    `transcription-faithful` and `transcription-defect` for this commissioned
    audit.
15. **Certified-bracket routines fail loudly — not applicable to the
    artifact.**  The independent rational enclosure routine has no cap-return
    path: its finite term count determines and proves an explicit remainder
    bound.
16. **Harness decoration — absent.**  Four in-memory mutations were actually
    rejected, and the wrong expected-defect input returned 1; details and
    output are in section (d).

The two neighboring disciplines were checked at their own homes rather than
counted as checklist entries.  Merged-orbit deduplication is inapplicable (no
orbit statistics).  Clause-sensitive evidence is present: wrong killed cell,
wrong dip coefficient, forbidden converse, stale-digest correction, and fourth
axiom each change a leg's result.

## (c) Weakest steps re-derived

### 1. The first-axis complement

Pin A `Definitions.lean:151-177` states
`L393RatioDrifts R ↔ ¬ L393CofinallyTame R`.  If (R_p\to\infty), then for a
fixed (W), eventually (R_p\ge2^W+1), contradicting any arbitrarily late
index with (R_p\le2^W).  Conversely, if (R) does not tend to infinity,
there is a real threshold (b) below which (R_p) returns arbitrarily late.
Choose (n\in\mathbb N) with (b<n\le2^n).  Those returns satisfy
\(R_p< b<n\le2^n\), so (W=n) witnesses cofinal tameness.  This uses no orbit,
positivity, or fake-DIV premise.

### 2. Fake-DIV emptiness

For positive (x_j), Pin A `FakeDiv.lean:32-59` proves

\[
3\log P_N\le \sum_{j<N}\frac1{x_j}
\]

from \(\log(1+t)\le t\).  If the reciprocal series is summable, then
`FakeDiv.lean:67-107` also gives the uniform bound

\[
P_N\le D:=\exp\!\left(\frac13\sum_{j\ge0}\frac1{x_j}\right).
\]

At any (W)-tame index, the exact transfer identity gives
\(x_p=x_0P_pR_p\le x_0D2^W=:B\).  Cofinal tameness supplies such indices
arbitrarily late, whereas `L393Divergent x` eventually forces
\(x_p\ge B+1\).  This contradiction is precisely the type at
`FakeDiv.lean:121-130`; the Syracuse wrapper at `:158-170` derives, rather
than assumes, the transfer identity.

### 3. The exact dip constant

At the same (p), positivity, depth, transfer, and tameness yield

\[
 2^d\le x_p=x_0P_pR_p\le x_0P_p2^W,
 \qquad
 P_p\ge\frac{2^d}{x_0\,2^W}.
\]

Taking logs and using the preceding lower constant,

\[
\sum_{j<p}\frac1{x_j}
 \ge 3\log P_p
 \ge 3\bigl(d\log2-\log x_0-W\log2\bigr)
 =3\log2\bigl(d-W-\log_2x_0\bigr).
\]

Pin A `Definitions.lean:71-73` defines
`l393Log2 z = Real.log z / Real.log 2`; `FakeDiv.lean:215-273` proves the
generic display and `:276-290` gives the recurrence-specialized wrapper.  No
rational surrogate, rounding, strict inequality, or base change occurs.

## (d) Strongest attack

### The exhibited refutation of staging-record accuracy

The authenticated staging README records:

```text
Definitions.lean  1e4fa2498422a6adfd45efec3b7009583e698d925683b16c33246ecf87ba3787
Factorization.lean 6cc5d874184abb6f9610cc0b0bf649a653db5a5639ee5058bed14afeea671733
FakeDiv.lean       91113b98577677afea979efcbd51fce20de923e419a48ec8546563ee1194981b
```

Hashing the Pin A archive, then independently hashing fresh `git show` blob
streams, produced the same actual values in both routes:

```text
Definitions.lean  1e4fa2492ca57fccb70922f084c9e93d561febc45ae7a17eb6638e796bab3787
Factorization.lean 6cc5d874184abb6f9610cc0b0bf649a653db5a5639ee5058bed14afeea671733
FakeDiv.lean       91113b98802a056b2efed50c12c9c1e4b7add4c580e551449366f03bdd68981b
```

Thus two of three recorded module digests are false for the commissioned
fragment.  The exact repair is to replace Pin B `README.md:31` and
`README.md:49` by the
two actual hashes above (or repin the artifact to the bytes those old hashes
really identify), regenerate Pin B `SHA256SUMS` because README changes, and
rerun the build, universal audit, and statement-fidelity pass.  This verifier
did not alter either owner surface.

### Structurally disjoint exact-arithmetic leg

The author's route was Lean proof plus the repository audit executable.  This
leg is disjoint: verifier-authored Python uses exhaustive Boolean enumeration,
source/type invariants, Git-byte hashing, `fractions.Fraction`, and a rational
remainder bound for
\(\log2=2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)\).  It does not call the artifact's
scripts or reproduce Lean tactics.

Exact rerun command from the worktree root (the two pinned archives and the
standard-library venv are under the node-local `tmp/` named in the command):

```sh
.fractal/main.collatz.verify_l393_fidelity2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393_fidelity2/scripts/l393_fidelity_reproduction.py \
  --fragment-root .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_5b452fa9/lean/Collatz/G2Divergence/L393_ExactFactorization \
  --readme .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_d0582717/.fractal/main.collatz.kernel/staged/l393/README.md \
  --correspondence .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_d0582717/.fractal/main.collatz.kernel/staged/l393/l393_ab_correspondence.md \
  --manifest .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_5b452fa9/lean/Manifest.json \
  --expect-stale-digests Definitions.lean,FakeDiv.lean \
  --self-test-mutations
```

Fresh printed output:

```text
PUBLIC_THEOREMS=22
PRIVATE_HELPERS=1
LOAD_BEARING=17
LOAD_BEARING_ROSTER=l393Ratio_pos,l393_syracuse_transfer,l393Y_eq_x0_mul_product_syracuse,l393_ratioDrifts_iff_not_cofinallyTame,l393_four_cell_classification,l393_cells_pairwise_disjoint,l393_exact_factorization,l393_exact_factorization_syracuse,l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV,l393_l325c_lower_constant,l393Product_bounded_of_reciprocalConvergent,l393_fakeDIV_empty,l393_fakeDIV_empty_syracuse,l393_killDIV_iff_wholeTameSideEmpty,l393_killDIV_iff_wholeTameSideEmpty_syracuse,l393_quantified_dip_cost,l393_quantified_dip_cost_syracuse
FAKE_DIV_PREMISE_IN_FACTORIZATION=0
FORBIDDEN_CONVERSE_DECLARATIONS=0
TRUTH_TABLE_ROWS=16
TRUTH_TABLE_MISMATCHES=0
A_ONLY_MASK=1,0,0,0 FLOOR=1 RHS=1 FAKE_DIV_EMPTY=0
CONVERSE_MODEL=x_n=n+1,R_n=2^n
CONVERSE_MODEL_GROUPS=12 EACH_HARMONIC_GROUP_LOWER=1/2
CONVERSE_MODEL_TAME_WIDTHS_CHECKED=13 FAILURES=0
DIP_CASE label=two_step_x0_eighth p=2 d=0 W=2 x0=1/8 xp=49/32 R=9/4 P=49/9 mass=104/11 log2_x0=-3 log_coefficient=3 ln2_lower=5796068539909855793494541848/8361959339180483840538659925 ln2_upper=857818143906658657604325935279/1237569982198711608399721668900 certified_margin=3042402406052917320382675687921/412523327399570536133240556300
DIP_CASE label=two_step p=2 d=0 W=2 x0=1/16 xp=89/64 R=9/4 P=89/9 mass=336/19 log2_x0=-4 log_coefficient=6 ln2_lower=5796068539909855793494541848/8361959339180483840538659925 ln2_upper=857818143906658657604325935279/1237569982198711608399721668900 certified_margin=2789756540468491346100116878321/206261663699785268066620278150
DIP_CASES=2 FAILURES=0
MANIFEST_MODULES=112
MANIFEST_CLAIMS=27
FRAGMENT_MODULES=Collatz.G2Divergence.L393_ExactFactorization.Definitions,Collatz.G2Divergence.L393_ExactFactorization.Factorization,Collatz.G2Divergence.L393_ExactFactorization.FakeDiv
FRAGMENT_CLAIMS=0
DIGEST Definitions.lean recorded=1e4fa2498422a6adfd45efec3b7009583e698d925683b16c33246ecf87ba3787 actual=1e4fa2492ca57fccb70922f084c9e93d561febc45ae7a17eb6638e796bab3787 state=MISMATCH
DIGEST Factorization.lean recorded=6cc5d874184abb6f9610cc0b0bf649a653db5a5639ee5058bed14afeea671733 actual=6cc5d874184abb6f9610cc0b0bf649a653db5a5639ee5058bed14afeea671733 state=MATCH
DIGEST FakeDiv.lean recorded=91113b98577677afea979efcbd51fce20de923e419a48ec8546563ee1194981b actual=91113b98802a056b2efed50c12c9c1e4b7add4c580e551449366f03bdd68981b state=MISMATCH
STALE_DIGESTS=Definitions.lean,FakeDiv.lean
MUTATION_TESTS=4/4
TRANSCRIPTION_CORE=PASS
STAGING_ACCURACY=DEFECT
AUDIT_EXPECTATION=PASS expected_overall=transcription-defect
```

Inputs that make the leg fail were run, not merely named.  Replacing the
expected list by `--expect-stale-digests none` printed

```text
AUDIT_EXPECTATION=FAIL reason=stale digest set ['Definitions.lean', 'FakeDiv.lean'] != expected []
```

and returned 1.  The self-test also rejected: kill(DIV) aimed at the wrong
cell; coefficient 4 in place of 3; an injected
`¬Summable → CofinallyTame` theorem; and a README whose stale hashes were
corrected while the expected-defect input remained unchanged.

### Independent axiom leg

The frozen repository audit, run only after the full pinned build, printed:

```text
$ lake build
Build completed successfully (8767 jobs).
$ lake exe audit
audited 3804 constants in 112 modules, 27 claims: AUDIT PASS
$ lake exe audit --check
audited 3804 constants in 112 modules, 27 claims: AUDIT PASS
```

Independently, `scripts/L393AxiomProbe.lean` hand-transcribes the 17-member
roster and applies `#print axioms` to every member.  The validator is run by:

```sh
.fractal/main.collatz.verify_l393_fidelity2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393_fidelity2/scripts/l393_axiom_probe.py \
  --lean-root .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_5b452fa9/lean \
  --probe .fractal/main.collatz.verify_l393_fidelity2/scripts/L393AxiomProbe.lean
```

Its load-bearing printed tail was:

```text
'Collatz.l393_syracuse_transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393Ratio_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393Y_eq_x0_mul_product_syracuse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_ratioDrifts_iff_not_cofinallyTame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_four_cell_classification' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_cells_pairwise_disjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_exact_factorization' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_exact_factorization_syracuse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_l325c_lower_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393Product_bounded_of_reciprocalConvergent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_fakeDIV_empty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_fakeDIV_empty_syracuse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_killDIV_iff_wholeTameSideEmpty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_killDIV_iff_wholeTameSideEmpty_syracuse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_quantified_dip_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.l393_quantified_dip_cost_syracuse' depends on axioms: [propext, Classical.choice, Quot.sound]
EXPECTED_DECLARATIONS=17
PARSED_DECLARATIONS=17
EXPECTED_AXIOMS=propext,Classical.choice,Quot.sound
MISSING=none
EXTRA_L393=none
AXIOM_PROBE=PASS
```

The failing input `--inject-fourth-axiom` added `Verifier.injected` to the
first parsed dependency list, printed `AXIOM_PROBE=FAIL`, and returned 1.

## (e) Dependency check

At verdict drafting, the sanctioned live read

```sh
git show main.collatz:math/lemmas.md | rg '^\| L(315|325|393) \|'
```

showed:

- **L325:** `proved`, tier 1, no stale mark.  This is the sole substantive
  external row consumed: it supplies the filed Syracuse setting and the
  identification of divergent positive orbits with odd points tending to
  infinity.  The finite transfer identity and lower constant used in the Lean
  proof are also reproved inline.
- **L393:** `proved`, tier 0, no `lean:` pin.  It is the statement under audit,
  not a premise.  Its whole-row tier is outside this fragment.
- **L315:** `proved`, tier 2, with `Collatz.L315.claim`.  It is context for the
  later kernel pipeline, not a premise of clauses (a)+(b).

The fragment imports no L330, L341, L343, or L535 module and names none of
their constants.  Those rows belong only to clause (d)'s cone.  There is no
batch-internal dependency and no tier-0 premise on which this transcription
audit rides.

## Attack point 1 — no fake-DIV premise in clause (a)

The frozen `#check` output is:

```text
Collatz.l393_exact_factorization.{u} {ι : Type u} (x R : ι → ℕ → ℝ) :
  Collatz.L393Floor x ↔ Collatz.L393KillDIV x R ∧ Collatz.L393KillFD x R
Collatz.l393_exact_factorization_syracuse.{u} {ι : Type u}
  (x : ι → ℕ → ℝ) (v : ι → ℕ → ℕ) :
  Collatz.L393Floor x ↔
    (Collatz.L393KillDIV x fun o => Collatz.l393Ratio (v o)) ∧
      Collatz.L393KillFD x fun o => Collatz.l393Ratio (v o)
```

Neither type has a fake-DIV, recurrence, transfer, positivity, or clause-(b)
premise.  Pin A `Factorization.lean:44-59` exhausts the four cells;
`:65-68` proves first-axis disjointness; and `:77-94` proves the equivalence
solely by deciding tame versus not tame.  The independent 16-mask table has
zero mismatches.  Its A-only mask `(1,0,0,0)` has `FLOOR=1` and the kill
conjunction `=1` while fake-DIV emptiness is false, exhibiting that clause (b)
is unnecessary for exactness.

The coordinate definitions are literal: Pin A `Definitions.lean:13-31`
renders (e_p,R_p,\sum_{j<p}1/x_j,P_p,y_p), and `:51-73` renders the four
axis predicates and \(\log_2\).  Quantifying larger real-coordinate families is
a safe strengthening; actual positive Syracuse orbits instantiate it.

**Attack-point verdict: `transcription-faithful`.**

## Attack point 2 — clause (b) is one-direction only

Pin A `FakeDiv.lean:158-170` has hypotheses positivity, exact recurrence,
odd-point divergence, cofinal tameness, and reciprocal convergence, with
conclusion `False`.  No theorem header concludes cofinal tameness from
nonsummability.  `Factorization.lean:111-128` uses fake-DIV emptiness only to
identify `kill(DIV)` with emptiness of the whole tame side.

Semantic composition does not create the converse.  In the abstract vocabulary,
take (x_n=n+1) and (R_n=2^n).  Then (x_n\to\infty), and the harmonic
grouping

\[
\sum_{n=2^{r-1}}^{2^r-1}\frac1{n+1}\ge\frac12
\]

shows nonsummability, while for every (W), choosing (M=W+1) makes every
\(p\ge M\) satisfy (R_p>2^W).  Thus (R) drifts and is not cofinally tame.
This model refutes any converse at the fragment's abstraction level.  The
independent source-type scan found zero forbidden converse declarations and
its injected-converse mutation failed.

**Attack-point verdict: `transcription-faithful`.**

## Attack point 3 — exact quantified dip cost

The frozen specialized type printed:

```text
Collatz.l393_quantified_dip_cost_syracuse (x : ℕ → ℝ) (v : ℕ → ℕ)
  (hx : ∀ (j : ℕ), 0 < x j)
  (hStep : ∀ (j : ℕ), x (j + 1) = (3 * x j + 1) / 2 ^ v j)
  {p d W : ℕ} (hTame : Collatz.l393Ratio v p ≤ 2 ^ W)
  (hDepth : 2 ^ d ≤ x p) :
  3 * Real.log 2 * (↑d - ↑W - Collatz.l393Log2 (x 0)) ≤
    Collatz.l393ReciprocalPartial x p
```

Thus (3\ln2), base-two `l393Log2`, the same-index (p) hypotheses, the
non-strict direction, and the sum over `Finset.range p` are exact.  The
independent exact-rational cases printed positive certified margins, and
changing coefficient 3 to 4 was rejected.

**Attack-point verdict: `transcription-faithful`.**

## Attack point 4 — hypothesis form, axioms, and zero claim surface

The independent source inventory finds 14 public definitions, 22 public
theorems, and one private helper.  The staging map's statement-carrying roster
is exactly the 17 declarations printed in section (d); the remaining five
public theorems are recurrence/positivity helpers and the private theorem is a
growth helper.  Every roster member printed exactly
`[propext, Classical.choice, Quot.sound]`.  The full frozen build completed
8767 jobs, and both audit modes printed `AUDIT PASS` over 3804 constants in 112
modules and 27 claims.

The fresh manifest read has the three ordinary fragment modules and zero claim
rows containing L393.  Source code contains no `Collatz.L393.statement`,
`.claim`, or `.refutation`, no grant, no `sorry`, and no `native_decide`.
The Pin A L393 card has no `lean:` key and the ledger's Lean column is empty.

**Attack-point verdict: `transcription-faithful`.**

## Attack point 5 — staging-record accuracy

The checksum-protected semantic correspondence is otherwise accurate:
definitions, hypotheses, safe carrier generalizations, no-fake-premise
factorization, one-way fake-DIV theorem, exact dip display, the 17-member
statement roster, standard axiom trio, zero claim rows, and exclusion of
clauses (c)+(d) all agree with Pin A and fresh runs.  Its helper declarations
carry only the mapped finite-product, transfer, positivity, and dichotomy
derivations; no extra mathematical sentence lies outside that map.

But the README's byte correspondence is false at two exact coordinates:

- Pin B `README.md:30-31` records the wrong `Definitions.lean` digest;
- Pin B `README.md:48-49` records the wrong `FakeDiv.lean` digest.

The values and repair shape are exhibited in section (d).  Since staging-record
accuracy is conjunctive in the commissioned question, semantic agreement does
not erase these reproducibility defects.

**Attack-point verdict: `transcription-defect`.**

## Attack point 6 — scope-fence integrity

The import chain is exactly:

```text
Definitions.lean:   import Mathlib
Factorization.lean: import Collatz.G2Divergence.L393_ExactFactorization.Definitions
FakeDiv.lean:       import Collatz.G2Divergence.L393_ExactFactorization.Factorization
```

No source-code token names L330, L341, L343, or L535.  Clauses (c)+(d) occur
only in the opening exclusion comment of `Definitions.lean:4-6`; no definition,
theorem type, or proof consumes or restates either clause.  L325's coordinate
identity is proved inline from the recurrence, exactly within clauses (a)+(b)'s
filed setting.  The absence of a `Collatz.L393.*` triple and the manifest's zero
L393 claim rows prevent this fragment from acting as a row pin or grant.

**Attack-point verdict: `transcription-faithful`.**

## Independence

The attack list at `tmp/attack_list.md` was stamped `97.1` and frozen after
reading only Pin A's filed row/page and three fragment sources, before opening
Pin B's README/correspondence or any artifact audit.  No predecessor worktree,
predecessor report, sibling verifier directory, or non-granted `.fractal`
surface was read.  Every search was path-scoped, and no process-listing command
with other processes' command lines was run.

The four PREPARE facts were freshly rechecked and read from command output:

1. **Committed-clean/no merge.**

   ```text
   $ git status --short --branch
   ## main.collatz.verify_l393_fidelity2
   ?? .fractal/main.collatz.verify_l393_fidelity2/
   $ git rev-parse -q --verify MERGE_HEAD
   absent
   $ git log --merges main.collatz..HEAD --oneline
   <empty>
   ```

   The only untracked path is this verifier's own seed/output tree; no project
   surface is modified and no merge exists.

2. **Invariant merge base.**

   ```text
   $ git merge-base HEAD main.collatz
   fe05a1d6d8c611b19d03bf47916a36f6e64fb2b3
   ```

   This equals the first-PREPARE baseline.

3. **Pins resolve.**

   ```text
   5b452fa9fb5e61463189df82519fdd0ab2ec0603 resolves as commit
   d058271760b9f342a0d1643258633452f47d7818 resolves as commit
   ```

4. **Archive reads, never working-tree artifact bytes.**  The named Pin A
   surfaces and then the full Pin A `lean/` tree were extracted with
   `git archive 5b452fa9...`; the three authorized Pin B staging files were
   extracted with `git archive d0582717...`.  The initial inventory printed
   exactly the three Lean fragment files, the L393 row/page, and the three
   staging-record files.

The subscription command printed only its header
`sub_id,node,target,channel,created_at`, hence zero rows.  The sealed inbox
printed `0 unread (0 total)` and supplied no UUID.  The two automatically wired
subscriptions found at PREPARE had consumed zero messages and were removed
before mission work; the table remained empty throughout.

## Overall verdict

Five mathematical/kernel attack points are `transcription-faithful`; the
staging-record-accuracy point is `transcription-defect` at two exact digest
lines.  Under the docket's conjunctive definition, the final and only overall
verdict is:

**`transcription-defect`.**
