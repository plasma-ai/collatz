75.1

# L683 GT-FLOOR Lean obligation dossier

**Status of this document.** This is an author-recorded lift analysis awaiting
the detached CONVERGE audit.  It neither promotes L683 nor supplies a kernel
proof.  The filed statement is `math/lemmas.md:465`; the proof body is the
import record
`math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index.md`.
The custody-frozen reconstruction used to price the proof is
`.fractal/main.collatz.verify_garcia_tal/frozen/garcia_tal_dossier/AUDIT.md`,
and the whole-statement fidelity anchor is Lot 1 of
`.fractal/main.collatz.verify_second_cycle/REPORT.md`.

The current local Mathlib checkout is revision
`79aee35d9696d759b73eed71d7dde666750bc35e`; the source survey and its exact
rerun command are recorded in section 4.  The node configuration says
`max_cost = $200`, `max_iter_cost = $60`, and `reserve_budget = $20`; the plan
prices the possible later construction tranche at about $158.  Prices below
are commissioned-agent effort estimates, not mathematical lower bounds.

**Lens declaration.** The two-completion-pinch lens is inapplicable.  This
iteration is an integration/verification instrument for an already filed
theorem, not an attack on a transfer identity.  For proof provenance only, the
source map's sign seam is explicit: with \(d=2,m=3,R_2=\{0,-1\}\), the
nonzero-residue branch is
\((3x-(-1))/2=(3x+1)/2\).  That is where the \(+1\) enters.  The reciprocal
summation itself is sign-blind, as the filed finite twin control records.

## 1. Statement-fidelity ledger

### 1.1 Proposed plain-namespace statement shape

The following is the direct rendering tested in
`.fractal/main.collatz.kernel.l683/tmp/attack/StatementDraft.lean`.  The file
compiled while importing only `Collatz.Core` and Mathlib.

```lean
namespace Collatz

def TOrbitDiverges (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => collatzT^[k] n)
    Filter.atTop Filter.atTop

def OddTOrbitTime (n : ℕ) :=
  {k : ℕ // Odd (collatzT^[k] n)}

noncomputable def tOrbitReciprocal (n k : ℕ) : ℝ :=
  ((collatzT^[k] n : ℕ) : ℝ)⁻¹

def GarciaTalFloor : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n →
    Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ∧
    Summable (tOrbitReciprocal n)

end Collatz
```

These are vocabulary-landing names in plain `namespace Collatz`; they are not
a claim surface.  A later surface, if ever authorized by the parent, can state
the proposition without importing any other claim.

### 1.2 Clause-by-clause correspondence

| Filed clause | Lean counterpart | Fidelity check / proof duty |
|---|---|---|
| “Map convention \(T(x)=(3x+1)/2\) for odd \(x\), \(x/2\) for even \(x\)” | Core's `collatzT`; `collatzT_of_odd` and `collatzT_of_even` | `lean/Collatz/Core/Maps.lean:30-65` is exactly the filed shortcut convention.  No new map is substituted. |
| “on \(\mathbb Z_{\ge1}\)” / “positive” | `n : ℕ` together with `1 ≤ n` | Core totalizes the map at zero, so fidelity additionally needs positivity invariance.  `PositiveOrbitDraft.lean` compiled proofs of `collatzT_pos` and `collatzT_iterate_pos`; thus every reciprocal is of an actual positive orbit value. |
| “Every divergent positive \(T\)-orbit” | `∀ n : ℕ, 1 ≤ n → TOrbitDiverges n → ...` | This is universal implication, not existential data.  It remains vacuously true if no divergent orbit exists. |
| “divergent” | `Tendsto (fun k => collatzT^[k] n) atTop atTop` | This is the corpus's exact shared meaning, inlined because Core has no divergence definition.  It is not weakened to unboundedness or “infinite value set.” |
| “actual orbit” | the literal iterate `collatzT^[k] n` indexed by time `k : ℕ` | No averaged orbit, representative sequence, accelerated odd-only map, or set chosen independently of the start is used. |
| “odd points” | subtype `{k : ℕ // Odd (collatzT^[k] n)}` | This selects exactly the times whose actual \(T\)-orbit values are odd.  O2 proves divergent orbit times are injective, so it also agrees with the source's set of odd orbit values, without multiplicity drift. |
| “reciprocal sum” | `((collatzT^[k] n : ℕ) : ℝ)⁻¹` and `Summable` | The natural value is coerced to \(\mathbb R\) before inversion.  Positivity makes this the ordinary \(1/x\), never the totalized inverse of zero. |
| “convergent reciprocal sum over its odd points” | the first conjunct, `Summable` over `OddTOrbitTime n` | A real nonnegative series is represented by Mathlib's unconditional `Summable`; for nonnegative terms this is exactly finite ordinary sum. |
| “and in fact the full actual-orbit reciprocal sum converges” | the second conjunct, `Summable (tOrbitReciprocal n)` | It is time-indexed and therefore preserves the filed strengthening.  The source first proves a set sum; O2's injectivity is the indispensable bridge to this time series. |
| “This is ... FLOOR” | plain vocabulary name `GarciaTalFloor` and documentation | `FLOOR` is a corpus name, not an extra mathematical conjunct. |
| No “hence kill(DIV) and kill(FD)” | no kill proposition, theorem, import, or conjunct | This is a scope fence, not a claim that the kills are false.  Encoding a negation would change the filed statement.  Whole-statement fidelity carries the exclusion in documentation and by exporting no such theorem. |
| Nothing proves divergent orbits exist | no existential theorem or witness; divergence occurs only left of an implication | The proposition remains conditional even if the antecedent is never inhabited. |
| Nothing decides L526/L527/L528/L529 | no constants, definitions, or conclusions from those claims | The exclusions are carried by module scope and the fidelity note, not by adding mathematical negations. |
| No \(3n-1\) counterpart claim | no minus-map proposition | The R5 runner remains finite evidence about the proof machinery only.  It is not imported into the Lean theorem. |
| `[map: T]` | every orbit expression uses `collatzT` | This is metadata/provenance rather than an additional `Prop`. |

The positive mathematical content has no statement-level obstruction.  In
particular, `StatementDraft.lean` also compiled

```lean
theorem oddTOrbitSummable_of_full {n : ℕ}
    (h : Summable (tOrbitReciprocal n)) :
    Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1)
```

by the generated Mathlib theorem `Summable.subtype`.  Keeping both conjuncts
in the filed order is still the faithful surface even though the first follows
from the second.

## 2. Exact Lean proof-obligation tree

### 2.1 Root and dependency order

The root is a term of `GarciaTalFloor`.  For fixed \(n\ge1\) and
`TOrbitDiverges n`, its shortest dependency chain is:

1. **O6** gives the exact divergence normal form and positivity of all values.
2. **O1** defines the Hasse carrier and identifies its classical specialization
   with Core's `collatzT`.
3. **O3** proves the universal complete-transversal window estimate GT(6),
   including the exceptional census.
4. **O2** shows the divergent orbit is a pairwise inequivalent set and extends
   it to a complete transversal, so O3 bounds this particular orbit.
5. **O4** converts the window estimate into summability of the full reciprocal
   series and uses injectivity to retain actual-time multiplicity.
6. **O5** restricts the full series to odd times and forms the filed
   conjunction.

The classification table gives each top-level obligation exactly one dossier
class.

| Obligation | Single classification | Priced result |
|---|---|---|
| O6 | **BESPOKE-PROOF SKETCH — $3** | Inline the Core-compatible divergence predicate; use `Filter.tendsto_atTop_atTop` for its quantified form; prove positivity of `collatzT` and all iterates by parity and induction.  The positivity proof already compiles in scratch. |
| O1 | **BESPOKE-PROOF SKETCH — $18** | Define the Hasse-map parameter record/residue selector and prove that \(d=2,m=3,R_2=\{0,-1\}\) is pointwise `collatzT`, using Core's branch lemmas. |
| O3 | **OBSTRUCTION RECORD** | No local Mathlib or Core theorem carries Garcia–Tal GT(6), Heppner's exceptional census, or the Hasse-map fundamental lemma.  A kernel proof of the universal theorem is absent and its minimum bespoke program is priced at $215, outside the approximately $158 construction tranche. |
| O2 | **BESPOKE-PROOF SKETCH — $12** | Define synchronized collision as a setoid; prove divergence gives time injectivity; prove the orbit range pairwise inequivalent; choose one representative from every remaining quotient class.  All generic logical components already compile in scratch. |
| O4 | **BESPOKE-PROOF SKETCH — $28** | Partition positive values into dyadic blocks, apply GT(6), dominate the block sums by polynomial-times-geometric series, pay the finite head, and reindex the injective time series. |
| O5 | **GREP-VERIFIED MATHLIB COVERAGE** | `Summable.subtype` (generated from `Multipliable.subtype` by `@[to_additive]`) restricts a summable full series to the odd-time subtype.  `Summable.of_nonneg_of_le` is an alternative comparison carrier. |

The final module/fidelity/gate assembly would add an estimated $9 after all six
obligations close.  Were O3 available, the total construction estimate from
this tree would therefore be
\[
  \$3+\$18+\$215+\$12+\$28+\$0+\$9=\$285.
\]

### 2.2 O6 — divergence and positive-domain normalization

The bespoke proof is:

1. define divergence by the displayed `Filter.Tendsto`;
2. rewrite it when needed with `Filter.tendsto_atTop_atTop`, locally
   grep-verified at
   `Mathlib/Order/Filter/AtTopBot/Basic.lean:185`;
3. split `collatzT` on `n % 2 = 0`; positivity of each branch is Presburger
   arithmetic;
4. induct over `Function.iterate` to keep every orbit value positive.

`PositiveOrbitDraft.lean` and `OrbitInjectiveDraft.lean` compiled this
normalization and its most important consequence.  No other claim's shared
divergence name is required.

### 2.3 O1 — the Hasse family and the \(H=T\) seam

The required bespoke carrier has parameters \(m>d\ge2\), coprimality, a
complete system \(R_d\) of nonzero residues modulo \(d\), and a selector
\(\phi:\mathbb N\to R_d\).  On positive naturals it defines

\[
H(x)=
\begin{cases}
x/d,&x\equiv0\pmod d,\\
(mx-\phi(mx))/d,&\text{otherwise}.
\end{cases}
\]

The implementation must prove exact divisibility and positivity rather than
use natural division silently.  At \(d=2,m=3,R_2=\{0,-1\}\), the even branch
is `x / 2`; on odd `x`, \(3x\) has representative \(-1\), so the second branch
is \((3x+1)/2\).  Extensionality plus `collatzT_of_even` and
`collatzT_of_odd` then gives `H = collatzT`.

The source's inequalities \(\gcd(2,3)=1\) and \(3<2^{2/(2-1)}=4\) are easy,
but neither the parameter structure nor the residue-selector/divisibility
library exists in `Collatz.Core`.  The $18 price includes these definitions,
integer/positive coercion seams, and the specialization proof.

### 2.4 O3 — GT(6), the verdict-critical obstruction

The minimum missing kernel theorem is the \((m,d)=(3,2)\) specialization of
the paper's complete-transversal estimate; the full Hasse-family theorem need
not be retained in the final dependency closure.  There must be
\(\delta_1,\delta_2\in(0,1)\) and an exceptional census for `collatzT`

\[
N(k)=\lfloor\log_2 k\rfloor,\qquad
g(k)=\#\{n\le k:T^{N(k)}(n)\ge n k^{-\delta_1}\},
\]

with \(g(k)=O(k^{\delta_2})\), such that every complete synchronized-collision
transversal \(P\), every \(a\ge1\), and every \(k\ge1\) satisfy

\[
\#(P\cap[a,a+k-1])
\le 2(\lfloor\log_2 k\rfloor+1)
       \bigl(k^{1-\delta_1}+g(k)\bigr). \tag{GT6}
\]

Here \(P\) is a complete transversal for synchronized collision under \(T\).
The source proves the stronger result for every admissible Hasse map with
\(m<d^{d/(d-1)}\); specializing at the theorem statement, or reconstructing
the audit's direct classical-case proof, avoids asking Lean for that unnecessary
generality.  A faithful Lean form may coerce the cardinality and right side to
\(\mathbb R\), but it may not replace this power-saving estimate by Banach
density zero.  That qualitative conclusion is too weak for O4.

The local survey found useful generic components:

- `Finset.exists_ne_map_eq_of_card_lt_of_maps_to` for the paper's
  pigeonholes;
- `Nat.sum_range_choose` for the total number of parity words;
- `ProbabilityTheory.measure_sum_range_ge_le_of_iIndepFun` and
  `hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero` for Hoeffding bounds.

It found **no** Garcia–Tal, Heppner, Hasse-map, generalized-\(3n+1\), Collatz,
or Syracuse theorem.  The generic probability lemmas do not construct the
finite product probability space, establish independence of bit coordinates,
identify its tail measure with a binomial cardinality, or transport that
cardinality to the exceptional set.

The minimum bespoke program reconstructed from the import record is priced as
follows:

| O3 component | Exact proof obligation | Price |
|---|---|---:|
| O3.a | Formalize the affine/carry identity \(2^N T^N(n)=3^q n+c\), prove \(0\le c\le3^N-2^N\), and prove the parity-word/residue-class bijection modulo \(2^N\). | $42 |
| O3.b | Formalize the split \(n\le k^{4/5}\), derive \(q\ge11N/20\) from insufficient drop for \(k\ge2^{29}\), and close every real-power/logarithm inequality and rounding boundary. | $38 |
| O3.c | Build the finite Bernoulli model or a combinatorial substitute; prove the binomial upper tail \(\le e^{-N/200}\); deduce \(g(k)\le3k^{199/200}\) for every \(k\ge2^{29}\), not merely sampled depths. | $62 |
| O3.d | Formalize source Lemmas 1–2, Proposition 2, the two interval-translation pigeonholes of Fundamental Lemma 3 (including the \(z_1=0\) boundary repair), and collision transport. | $48 |
| O3.e | Package the contrapositive as GT(6), with all quantifiers uniform in \(a,k,P\), and reconcile natural cardinalities with real powers and finite small \(k\). | $25 |
|  | **O3 total** | **$215** |

The canonical runner executed in this workspace and supports only the seams:

- B1 certifies, by exact rational arithmetic, the dyadic majorant once GT(6)
  and \(g(k)\le3k^{199/200}\) are assumed.
- B2 checks the numerical Chernoff/exponent certificates and an exact
  binomial-tail sweep for \(29\le N\le200\); its printed “symbolic
  consequence” is mathematical narration, not a Lean proof term.
- D1 exhausts parity lifts only through depth 12 and checks a finite
  translation range.
- R5 is the explicitly fenced finite minus-sign control.

Thus none of the executable legs proves the universally quantified theorem
above.  The source paper itself imports Heppner's Proposition 1; the
custody-frozen audit supplies a valid paper proof sketch specialized to
\((3,2)\), but that sketch has not been formalized in Mathlib or this tree.
Introducing it as a custom axiom is not an admissible lift: the repository
audit permits only its sanctioned foundational axioms.  Importing another
claim cannot fill the gap either, because of section 3's dependency fence.

This is an out-of-price obstruction, not a claim that GT(6) is false or
unformalizable.  It occurs before the orbit embedding and summation can be
used.

### 2.5 O2 — synchronized collision and complete-transversal embedding

The $12 bespoke route is already de-risked by three compiled scratch files:

1. `SynchronousCollisionDraft.lean` defines
   \(a\sim_f b\iff\exists r,\ f^r(a)=f^r(b)\), and proves reflexivity,
   symmetry, and transitivity by raising two collision identities to a common
   time.  It also proves an injective orbit range is pairwise inequivalent.
2. `OrbitInjectiveDraft.lean` proves, for every \(f:\mathbb N\to\mathbb N\),
   that `Tendsto (fun k => f^[k] n) atTop atTop` makes the time map injective:
   a repeat creates a periodic subsequence fixed at one finite value,
   contradicting the at-top lower bound.
3. `TransversalDraft.lean` uses `Quotient.out`, `Quotient.out_eq`,
   `Quotient.exact`, and `Quotient.sound` to choose a representative from
   every equivalence class while retaining all members of a prescribed
   pairwise-inequivalent set.

Specializing \(f\) to `collatzT` composes these results.  The remaining $12 is
for merging their interfaces, handling `Set.range`/positive-domain coercions,
and proving the exact orbit-subset/cardinality transport used by O4.

### 2.6 O4 — exact dyadic summation and actual-time series

Assume O3 transported through O2.  Put \(a=k=2^j\).  With
\(\delta_1=1/20\) and \(g(k)\le3k^{199/200}\) for \(k\ge2^{29}\), each block
obeys

\[
\sum_{x\in\mathcal O\cap[2^j,2^{j+1})}\frac1x
\le
2(j+1)\left(2^{-j/20}+3\,2^{-j/200}\right).
\]

The bespoke proof must define the finite block, bound every reciprocal by
\(2^{-j}\), apply the cardinality estimate, partition every positive natural
into exactly one block, and pass from increasing finite unions to `Summable`.
The first 29 blocks are finite and are paid explicitly.  Mathlib's
`summable_norm_pow_mul_geometric_of_norm_lt_one` and
`Summable.of_norm_bounded` carry the final two comparison series, but not the
set partition, cardinality-to-sum inequality, or reindexing.

Finally, O2's injectivity identifies the set enumeration with the actual time
series without duplicate terms.  The $28 price includes that reindexing and
all casts/rounding.  The independently re-derived Abel identity in the
second-cycle report is a valid alternative, but would require a comparable
finite summation-by-parts development; it is not a cheaper Mathlib theorem
that bypasses GT(6).

### 2.7 O5 — odd-point extraction and filed conjunction

This top-level obligation has grep-verified Mathlib coverage.  In
`Mathlib/Topology/Algebra/InfiniteSum/Group.lean:292-302`,
`Multipliable.comp_injective` and `Multipliable.subtype` carry `@[to_additive]`,
generating `Summable.comp_injective` and `Summable.subtype`.  The latter has
the exact checked type

```lean
(hf : Summable f) (p : β → Prop) :
  Summable (f ∘ (Subtype.val : Subtype p → β))
```

and compiled the odd-time theorem in `StatementDraft.lean`.
`Summable.of_nonneg_of_le`, grep-verified at
`Mathlib/Topology/Algebra/InfiniteSum/ENNReal.lean:530`, gives the direct
comparison alternative.  After O4 supplies the full series, O5 is a two-line
proof and conjunction constructor; no bespoke mathematical theorem remains.

## 3. Dependency-fence check

L683's frontmatter and `math/lemmas.md:465` declare no `depends_on`.  Therefore
the eventual proof closure must contain only `Collatz.Core`, Mathlib, and
plain-namespace vocabulary developed for this lift.  Definitions count in the
closure just as the final theorem does.

The executed Core survey found:

- map vocabulary: `collatzT`, `collatzT_of_even`,
  `collatzT_of_odd`;
- orbit syntax support: generic `Function.iterate` from Mathlib and Core's
  unrelated `ReachesOne`;
- optional parity vocabulary: `parityVec` and `oddSteps`;
- no hit for divergence, reciprocal summability, synchronized collision,
  transversals, Hasse maps, or GT(6).

It follows that O6 must inline the same formula as the other claim's natural
divergence vocabulary rather than import `L529.DivergentOrbit`.  Likewise,
although L260 contains useful parity-schedule machinery, it is outside Core
and cannot be a premise.  Reusing either would put another claim constant in
the closure and violate the filed dependency row.  O1–O4 must consequently be
new plain-namespace declarations over Core + Mathlib.

All five compiled scratch drafts import only `Collatz.Core` and/or Mathlib.
The executed check

```sh
rg -n 'Collatz\.L[0-9]+' \
  .fractal/main.collatz.kernel.l683/tmp/attack/*.lean
```

has no hit.  No forbidden dependency can repair O3: the repository contains no
Core-level GT(6) theorem, and a claim-level import would be undisclosed even if
one existed.

## 4. Verification record and closing decision

Executed artifacts and exact rerun commands:

1. Local Mathlib survey:

   ```sh
   .fractal/main.collatz.kernel.l683/tmp/attack/survey_mathlib.sh \
     --root "$PWD" \
     --output "$PWD/.fractal/main.collatz.kernel.l683/tmp/attack/mathlib_survey.log"
   ```

   The output names every declaration cited as coverage and records
   `SPECIALIZED_TERM_HIT=NO`.

2. Core vocabulary survey:

   ```sh
   .fractal/main.collatz.kernel.l683/tmp/attack/survey_core.sh \
     --root "$PWD" \
     --output "$PWD/.fractal/main.collatz.kernel.l683/tmp/attack/core_survey.log"
   ```

3. Scratch Lean checks, each run from the repository root:

   ```sh
   cd lean && lake env lean \
     ../.fractal/main.collatz.kernel.l683/tmp/attack/StatementDraft.lean
   cd lean && lake env lean \
     ../.fractal/main.collatz.kernel.l683/tmp/attack/PositiveOrbitDraft.lean
   cd lean && lake env lean \
     ../.fractal/main.collatz.kernel.l683/tmp/attack/OrbitInjectiveDraft.lean
   cd lean && lake env lean \
     ../.fractal/main.collatz.kernel.l683/tmp/attack/SynchronousCollisionDraft.lean
   cd lean && lake env lean \
     ../.fractal/main.collatz.kernel.l683/tmp/attack/TransversalDraft.lean
   ```

   Their captured logs are respectively `statement_draft_build.log`,
   `positive_orbit_build.log`, `orbit_injective_build.log`,
   `synchronous_collision_build.log`, and `transversal_build.log`; each
   invocation returned status 0.

4. Canonical L683 evidence, executed in the scratch virtual environment:

   ```sh
   .fractal/main.collatz.kernel.l683/tmp/venv/bin/python \
     math/spine_potential/L683_garcia_tal_floor/evidence/main.py
   ```

   Output is `l683_evidence_run.log`; it printed all four named passes and the
   aggregate L683 pass.  Its warranted role is the finite/exact seam evidence
   described under O3, not a universal kernel proof.

No tracked Lean product was written, so this ATTACK did not run or claim a
full `lake build` or universal audit result.

VERDICT: WALLED at O3

The precise wall is the absent kernel proof of the universally quantified
Garcia–Tal window theorem GT(6), including the Heppner exceptional-census
power bound.  Mathlib supplies generic pigeonhole, Hoeffding, and summability
components but no specialization theorem, and the corpus runners certify only
constants and bounded seams.  The reconstructed bespoke O3 program costs an
estimated $215 before the remaining $70 of obligations and assembly, exceeding
the approximately $158 construction tranche.  Neither a custom axiom nor a
cross-claim import is admissible under the audit and dependency fences.
