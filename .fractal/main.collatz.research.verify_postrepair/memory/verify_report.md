---
name: verify_report
title: Five-lot frozen-package verification
desc: |
  Fresh-context adversarial verification report for the five frozen
  TRANSPORT, BARRIER, STEPCL, DRIFT, and FLOOR packages.
tags: []
sources: []
created: 2026-07-30T22:40:31Z
updated: 2026-07-30T22:40:31Z
---

# Five-lot frozen-package verification

## Header block

- **Verify vehicle:** `verify_postrepair`.
- **Vehicle branch:** `main.collatz.research.verify_postrepair`.
- **Frozen author branch:** `main.collatz.research`.
- **Pinned commit:** `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`.
- **Repository-rooted Lot A / Lot D page and code tree:**
  `/math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index.md`
  and
  `/math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/`.

- **Repository-rooted Lot B page and code tree:**
  `/math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/_index.md`
  and
  `/math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/`.

- **Repository-rooted Lot C page and code tree:**
  `/math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index.md`
  and
  `/math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/`.

- **Repository-rooted Lot E page and code tree:**
  `/math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`
  and
  `/math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/`.

- **Repository-rooted context pages read from the same pin:**
  `/math/g2_divergence/L568_coset_minimum_reduction/_index.md`,
  `/math/spine_potential/L315_reaching_one_iff_kills/_index.md`,
  `/math/spine_potential/L527_g1_tower_kill/_index.md`,
  `/math/spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/_index.md`,
  `/math/g1_tower/L601_tape_infinitude_form/_index.md`, and
  `/math/spine_potential/L683_garcia_tal_floor/_index.md`.

Every path above was extracted from the pinned commit with `git archive`; no
`math/` byte was read from a working tree. The historical L419 directory name
and Lot E's two stated post-freeze path de-localizations are treated as supplied
data, not findings.

## Independence

- **Committed-clean/no-merge state:** at PREPARE the printed `git status`
  contained no modified tracked file, `MERGE_HEAD`, or conflict marker and
  listed only this vehicle's pre-first-commit seed directory.  At filing,
  after checkpointing the dossier, `git status --porcelain=v1` printed
  nothing.  Both times
  `git log --merges main.collatz.research..HEAD` printed nothing.
- **Invariant merge-base:** `git merge-base HEAD main.collatz.research` printed
  `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`, identical to the first recorded
  value in `memory/merge_base.md`, even though the parent tip at filing was
  `44df22cd23c45e16d30051fb45a7cb5b8b16f003`.
- **Resolving pin:** `git cat-file -t
  cfc37e3c8924eb6e78bffca9d633a8fa09be3c10` printed `commit`.
- **Archived artifact:** bounded `git archive <pin> <path> | tar -x` commands
  produced 41 files; the printed inventory and SHA-256 sweep included every
  retained file, including `three_twist.py`, `sigma_itinerary.json`, Lot B's
  `run.log`, Lot C's `prune_census.json`, and Lot E's complete
  `evidence/output/` tree.  The filing-time fresh extraction's inventory hash
  was
  `0bbef4085def345057be8e8e961489ea2ebb45efa4fa5e94077e25e96a1afdc4`.
- **Subscriptions:** `fractal radio subs --json` printed `[]`; nothing was
  unsubscribed because no row existed, and no subscription was created.  The
  filing-time rerun also printed `[]`.
- **Inbox arrivals:** PREPARE and filing-time sealed metadata listings printed
  `0 unread (0 total)` and `[]` under `--all`.  There are no UUIDs to log and
  no message body was opened.
- **Structural separation:** this vehicle did not author, build on, or receive
  a route summary for any package; it spawned no child and made no merge.
- **Live dependency surface:** the filing-time parent-branch
  `math/lemmas.md` bytes had SHA-256
  `257e8fde4c020b0baa392eb0afa1a75e69e1b7762ed5f9c17b19b89f65d20c56`;
  every tier cited in parts (e) below was re-read from those bytes.

## Lot A claim TRANSPORT — (a)–(e)

### (a) Restatement

For consecutive recorded conductors \(D_p,D\), the package claims that every
strictly guarded signed \(3^\beta2^t\)-section member has a canonical carry
\(s_t\in\{1,\ldots,D_p-1\}\), with an explicit transported residue, exact
normalized drift, and asymmetric sign floors. It also claims the precise
limits of this device: same-offset guard iteration cannot carry a natural
window through a second rung (and reaching conductor \(5\) requires \(T\le2\));
\(\gcd(e',D_p)=1\) is redundant; raw and reduced carries satisfy
\(s=r+\lambda D_p\); the cap-32 predecessor representation census has 36
cells of the declared shapes and no current \(\beta=0\) cell; seven phase/order
certificates are exact; changing the representing denominator cannot improve
the mechanism beyond the \(D/D_p\) scale; and any consumer still owes the five
separate ANCHOR-ID, SIDE, GUARD-COVER, DOMINANCE, and
POSITION/COHERENCE obligations.

### (b) Audit-checklist verdicts

**Canonical modes.**

1. **“almost all” quietly upgraded to “all”: not applicable.** No density-one
   set is used. The defect below is finite-family coverage overreach, not an
   exceptional-density deletion.
2. **induction that presupposes termination: not applicable.** The
   anti-telescope argument is a direct strict-guard calculation and invokes no
   Collatz termination.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** All displayed evidence is deterministic modular arithmetic.
4. **circular use of a statement equivalent to Collatz: not found.** L568 is a
   target/coordinate setting and its missing bound stays an open obligation;
   no Collatz-equivalent conclusion is assumed.
5. **exceptional sets dropped from density arguments: not applicable.** There
   is no density argument.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not found.** The transport claims are finite modular
   identities and do not infer integer-orbit realization from a shift model.
7. **finite verification cited as more than base-case coverage: found.** The
   denominator section advertises a whole-family/mechanism ceiling and a search
   box \(i\le40,j\le4000\), while its sole cited checker executes only
   `i=0..30` and `j=0..T_k`, with \(T_k\le142\). This is not the stated
   computation and cannot certify the whole family.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** No convergence result is claimed.

**Named patterns.**

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   found.** The finite denominator grid is promoted to “the whole
   coset-representing family” and a dead improvement direction. The package
   supplies neither an exhaustive-period argument nor a theorem bridging its
   actual loops to that quantifier.
3. **Consequence sentences are claim surfaces: found.** “Hence
   \(D_k/D_{k-1}\) is the ceiling” is unsupported by the cited run. In addition,
   the sentence that the natural guarded floor “sits at exponent
   \(1-\log D_p/\log D\)” is false on its own listed minus cell:
   \(D=7153,D_p=13,T=12\) gives floor \(236\), whereas equality of those
   exponents would force \(236\cdot13=7153\), not \(3068\).
4. **Sequence quantifiers carry inventory bounds in the claim text: passed.**
   The transport spine, cap-relative beta census, strict guards, natural
   windows, and five consumer obligations are stated. No omitted position
   inventory was found in the generic lemma.
5. **Reproducibility notes are claims: found.** `loss_law.py` contradicts the
   advertised \(40\times4000\) bounds. Its description says “exact integers
   throughout,” but its exponent verdict computes binary floating-point
   quotients and compares to the float literal `0.7`.
6. **Verdict words spelled in full: passed.** The frozen prior fold and this
   report use `refuted-as-stated` / `refutation-failed` in full.
7. **Certified-bracket functions fail loudly: not applicable.** No capped
   bracket routine enters the package.
8. **A harness leg with no failing input is decoration: failed for the
   whole-family clause.** The finite rigidity loop can fail if a sampled
   denominator improves a floor, but no input outside its much smaller grid can
   make it red. It therefore does not test the clause it is cited to certify.
   Other main legs have concrete failing inputs: a changed carry, census cell,
   factor, order cofactor, or phase residue makes their checks fail.

**Pointed-elsewhere disciplines.**

- **Merged-orbit deduplication:** not applicable; no orbit-ensemble statistic is
  used.
- **Evidence tests every statement clause:** failed. The whole-family ceiling
  and exact-exponent consequence have no exit-determining exact leg. This is the
  same defect identified above, not an additional unsupported allegation.

### (c) Weakest steps re-derived

1. Put \(u=3^\beta2^t<D\) and let
   \(yD_p=\sigma u+sD\), \(0<y<D\). For \(\sigma=+1\),
   \(-D<yD_p-u<DD_p\); \(s=0\) would force \(D_p\mid u\). For
   \(\sigma=-1\), positivity is immediate, \(s=D_p\) would again force
   \(D_p\mid u\), and hence \(1\le s<D_p\). Reducing
   \(D=\varepsilon(2^{a}e_p+3^{K_p}e')\) modulo \(D_p\) gives the claimed
   residue. Dividing the defining equality by \(DD_p\) gives the drift and both
   sign floors. This part survives.
2. A second same-offset use at the predecessor requires its own strict guard
   \(3^{\beta'}2^T<D_p\), hence at least \(2^T<D_p\). At the current natural
   window \(2^T>D/2\), conductor doubling implies \(2^T\ge D_p\); to retain
   the same window down to the smallest nonunit conductor \(5\), strictness
   forces \(2^T<5\), i.e. \(T\le2\). This qualified anti-telescope statement
   survives.
3. The denominator-ceiling step does not follow from the checker. The frozen
   source loops over 31 values of \(i\) and at most 143 values of \(j\), not
   the page's 41 and 4001 values and not a proved full orbit. Thus the earliest
   unsupported implication is the jump from that grid to the
   mechanism-wide ceiling.

### (d) Strongest attack

The strongest attack was source-to-claim coverage reconstruction, followed by
an exhaustive independent guard-domain computation. It succeeded against the
package as filed: the page's claimed search scope is not the code's scope, its
whole-family conclusion has no proof, and its exact-exponent consequence fails
on a listed cell. As an adversarial control, the independent leg then exhausted
all signed guard-admissible multipliers \(\pm3^i2^j\) on the seven recorded
pairs; it found zero aggregate improvements. That failed to produce an opposite
finite count, but it cannot repair the frozen filing's false reproducibility
statement or unsupported quantifier.

### (e) Dependency check

The live parent-branch ledger was read from committed bytes. L261, explicitly
consumed for its certified convergents, stands at tier 2; L146, used for the
orientation atom classification, stands at tier 1. L260 is analogy/context.
L337 and L568 stand at tier 0 but are used only for well-defined coordinates
and the target setting; all displayed algebra was re-derived and L568's missing
bound remains an open condition, not a premise. L580 stands at tier 0 and is
explicitly disclaimed as a premise; under the alternative reading that consumes
it, (e) fails, exactly as the page itself says. The sibling STEPCL evidence file
is a shared finite certificate carrier rather than an assumed package verdict:
the seven phase/order statements were reconstructed independently in the Lot A
leg. Consequently no external tier-0 mathematical assertion is needed for the
surviving transport identities. This dependency reading does not cure the
intrinsic findings above.

## Lot A — disjoint reproduction leg

Run from the repository root:

`python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_a_transport.py`

The leg uses Python integers only. The author routes data forward by transport
and checks phase factors by complete trial division. This leg constructs each
section independently with its own extended-Euclidean inverse, exhausts the
entire finite guard-admissible signed multiplier domain without a search box,
and certifies primes by deterministic Miller–Rabin plus global order-cofactor
tests. A shared transport-recursion error or trial-division stopping error
therefore cannot make both legs agree. It printed 20,544 direct guarded cells,
1,580,062 admissible denominator bounds, zero aggregate improvements, seven
independent certificates, and both expected filing defects.

Failing inputs are explicit: changing any conductor, guarded carry, phase,
order, or prime factor makes the arithmetic leg nonzero; changing either frozen
source loop to the advertised bounds or removing the overbroad prose makes the
source-finding assertion nonzero. The normal run ends
`LOT_A_RESULT=refuted-as-stated`.

## Lot A — verdicts

- **Strengthened transport lemma, exact drift/asymmetric loss,
  reconciliation, redundancy, guarded anti-telescope, cap-32 beta census,
  structural degeneracies, and seven certificates:** refutation-failed in the
  attacks recorded here.
- **Denominator-rigidity whole-family ceiling, advertised reproduction scope,
  and exact-exponent consequence:** refuted-as-stated.
- **Lot A / TRANSPORT package as filed:** **refuted-as-stated**.

## Lot B claim BARRIER — (a)–(e)

### (a) Restatement

The package does not identify nine targets.  It claims that nine separately
typed no-go entries instantiate one universal-test refuter mechanism at their
own live scopes; that the semantic bridge
\[
 A\cup\{\mathrm{COL}\}\models Q
 \quad\Longleftrightarrow\quad
 \forall M\,(M\models A\land\neg Q\Rightarrow M\models\neg\mathrm{COL})
\]
requires **every**, not one selected, \(Q\)-falsifying companion; that only L34
and L16 receive the free full-reach upgrade; and that the five unavailable
Type-C method shapes must not be confused with the inhabited, component-relative
L5/L118 Type-R domains.  At the next Type-M interface it claims balanced
branching under (Nd), loss of Ax3 when (Nd) is dropped in the displayed system,
and survival of an explicit divergent ghost under every one fixed affine
modulus.  The all-moduli limit is claimed to collapse only with a single fixed
Ax2 constant.  Its final read-exemption boundary is expressly a classification
against prose fences, not a theorem.

### (b) Audit-checklist verdicts

**Canonical modes.**

1. **“almost all” quietly upgraded to “all”: not found.** The finite
   \(T_{-1}\) census is expressly called a finite-range corroboration.  The
   all-depth Level-M statement is imported from L33, not extrapolated from that
   census.
2. **induction that presupposes termination: not found.** The finite-modulus
   ray induction is forward, constructive, and deliberately nonterminating.
   The parity-control coefficient at depth \(k\) is odd, so the induction
   step does not assume its conclusion.
3. **probabilistic or averaging heuristics presented as proofs: not found.**
   The truth table, residue cardinality, and ray recurrence are exact.
4. **circular use of a statement equivalent to Collatz: not found.** The page
   stops the (Nd) branch at “a divergence problem of the same species” and does
   not use its solution.  The direction law is pointwise contraposition, not a
   hidden completeness or Collatz premise.
5. **exceptional sets dropped from density arguments: not found.** The
   L62 density prong retains its L31 conditionality, and the \(T_{-1}\) range
   is partitioned rather than sampled after exclusions.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not found.** The page explicitly leaves open whether
   the (Nd) 2-adic condition is realized by a positive integer.  It draws no
   integer-orbit conclusion from the symbolic condition.
7. **finite verification cited as more than base-case coverage: not found.**
   The offset enumeration is labeled corroboration.  Balanced branching has a
   cardinality proof, and the all-\(k\) ray has a symbolic construction; the
   checked prefixes are not offered as those proofs.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not found.** The false companions are used only to classify their
   stated interfaces.  No companion orbit is substituted for a positive
   Collatz orbit.

**Named patterns.**

1. **Model-class transport instead of entailment: passed under attack.** The
   package tests entailment explicitly.  It grants full reach only where the
   barred target is a consequence of the corresponding COL sentence (L34 and
   L16), retains L5/L118 as component-relative, and fences five Type-C rows at
   their exact method shapes.
2. **Uniformity over an infinite family asserted from finitely many instances:
   not found.** The finite-modulus construction gives \(C_1=2^k+1\), visibly
   \(k\)-dependent.  The collapse corollary separately quantifies over all
   \(k\) with one **fixed** \(C_1\).  This is the required distinction.
3. **Consequence sentences are claim surfaces: survived attack.** I attacked
   “no congruence certificate” and “no intermediate interface” as possible
   unqualified upgrades.  In context the first concerns a finite congruence
   forcing the all-odd trajectory, while the latter is explicitly restricted
   to the partial-affine-exactness axis; the next paragraph names two other
   axes.  No stronger global certificate impossibility is claimed.
4. **Sequence quantifiers carry inventory bounds in the claim text: passed.**
   The nine-entry inventory, each row's inherited scope, fixed \(k\), fixed
   \(C_1\), (Nd), and the two remaining axes are stated at their quantifiers.
5. **Reproducibility notes are claims: passed.** From the archived code, with a
   scratch copy of `git show main.collatz.research:math/lemmas.md`, the bounded
   author run printed 25/25 live rows, the two exact companion legs, 416/416
   balanced sampled systems, four finite-modulus rays, and its advertised final
   PASS line.  Its documentation correctly calls its two enumerations finite.
6. **Verdict words spelled in full: passed.** The repaired fold and this report
   spell `refuted-as-stated` and `refutation-failed`.
7. **Certified-bracket functions fail loudly: not applicable.** The package
   uses no capped enclosure or bracket routine.
8. **A harness leg with no failing input is decoration: passed.** A missing or
   moved live row, inequivalent truth-table valuation, (Nd) image imbalance,
   nonmultiple affine perturbation, even ray value, or fixed-bound nonzero
   all-moduli error makes a corresponding independent leg fail.  The author
   enumeration is correctly only corroborative, not the proof of its universal
   lemma.

**Pointed-elsewhere disciplines.**

- **Merged-orbit deduplication:** the only orbit ensemble is an exact basin
  partition with memoized unique integer starts; it is not used for a
  significance claim.
- **Evidence tests every statement clause:** statement-first ledger predicates,
  Boolean semantics, complete small residue tables, and closed-form ray
  equations cover the mathematical claims.  The exemption boundary cannot be
  promoted by an executable check and is filed only at its stated
  classification grade.

### (c) Weakest steps re-derived

1. For each structure, \(\mathrm{COL}\Rightarrow Q\) and
   \(\neg Q\Rightarrow\neg\mathrm{COL}\) are contrapositives.  Universal
   quantification therefore gives the displayed equivalence.  It fails if
   “every” is replaced by “the recorded companion”: with
   \(M=(\mathrm{COL},Q)=(0,0)\) and \(N=(1,0)\), \(M\) falsifies COL while
   \(N\) disproves consequencehood.  The repair is exact.
2. Under (Nd), the \(2^j\) odd residues modulo \(2^{j+1}\) inject into a
   codomain of size \(2^j\), hence biject.  Exactly \(2^{j-1}\) codomain
   residues are odd.  Conversely, at \(j=2,\ b(1)=3,b(3)=1\), the image list is
   \([3,1,1,3]\), so (Nd) fails; both odd source classes map to larger odd
   values and the \(1^k\) count is the odd count for every \(k\), contradicting
   Ax3 by order \(N\).  Both sides of the stated ceiling survive.
3. Unrolling
   \(d_{i+1}=(3d_i+1)/2+2^k\varepsilon_i\) gives
   \[
   2^n d_n=3^nd_0+\sum_{i<n}3^{n-1-i}2^i+
     2^k\sum_{i<n}\varepsilon_i3^{n-1-i}2^{i+1}.
   \]
   At \(n=m+k+1\), the coefficient of \(\varepsilon_m\) has 2-adic valuation
   exactly \(n\), later coefficients have larger valuation, and earlier bits
   are fixed.  Thus exactly one choice makes \(d_n\) odd.  This global
   triangular derivation independently constructs an increasing all-odd ray
   for every \(k\).  If the same bounded step error is divisible by \(2^k\) for
   all \(k\), it is zero, proving the fixed-\(C_1\) collapse.

### (d) Strongest attack

The strongest attack tried to break the repaired direction quantifier and then
to force a uniformity slip between “each finite modulus” and “all moduli.”
The explicit two-model counterexample does kill the old selected-companion
converse, but it is now included by the page and does not touch the universal
law.  A second, algebraically disjoint closed-form construction produced odd,
strictly increasing rays for \(k=1,2,3,4,6,9\), including \(k=1\), which the
author transcript did not sample; the \(k\)-dependent Ax2 constant is stated
honestly.  Finally, statement-first inspection found the L5/L118 domains
inhabited and the five Type-C codomains fenced exactly as claimed.  These
attacks found no real error in the repaired package.

### (e) Dependency check

The live parent ledger at filing preparation has L315 and L175 at tier 2; L5,
L16, L19, L26, L27, L31, L33, L34, L35, L38, L62, L118, L146, and L167 at
tier 1.  The further cited backward-package rows L49 and L96–L101 and L328
are proved at tier 1.  Those statements supply exactly the typed companions,
the L31-conditional prong, Level-M definition, and already-charted boundary
facts used here.  L568 and L580 are proved at tier 0, but the page explicitly
uses them only as condition-setting/read-boundary examples.  Under the
alternative reading that makes L580's instrument a premise for the direction
law, Type-C census, or Type-M construction, (e) fails; under the page's stated
reading it is not consumed.  No same-batch claim is used, so there is no cycle
or ordering issue for Lot B.

## Lot B — disjoint reproduction leg

Run from the repository root:

`python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_b_barrier.py`

The author checker reads a preselected tier table, simulates companions forward,
enumerates a bounded integer-offset box, and chooses each ghost perturbation by
an \(F^k\) forward-parity probe.  The independent leg instead parses live
statements for their logical domain/codomain markers, exhausts complete
residue-table functions for \(j=2,3\), and solves the globally unrolled
numerator equations as a triangular system over parity.  A local \(F^k\)-probe
bug or a sampled-offset-representative bug therefore cannot be shared.

The leg uses Python integers and Booleans only.  It reported 16 live
carrying/context tier checks, ten quoted-row status checks, all four Boolean
valuations, complete (Nd) censuses \(8/8\) and \(384/384\), and six independent
rays through 180 steps.  Its explicit failing inputs are the old
some-companion law, the noninjective image list \([3,1,1,3]\), and a perturbation
not divisible by \(2^k\); any of them crossing the asserted boundary exits
nonzero.  The normal run ends `LOT_B_RESULT=refutation-failed`.

## Lot B — verdicts

- **Typed portfolio, universal direction law, five-row Type-C classification,
  and L5/L118 Type-R correction:** refutation-failed.
- **Balanced-branching Type-M ceiling, (Nd)-drop control, finite-modulus
  surviving ray, and fixed-\(C_1\) discontinuous collapse:** refutation-failed.
- **Read-exemption boundary at its explicitly stated classification grade:**
  refutation-failed.
- **Lot B / BARRIER package as filed:** **refutation-failed**.

## Lot C claim STEPCL — (a)–(e)

### (a) Restatement

For consecutive exponent pairs the package identifies the exact bilinear
conductor step and its gcd riders.  For a unimodular fan with determinant mode
straight or turn, it claims a closed formula for
\[
 x=E(u)E(r)^{-1}\pmod {|E(v)|},\qquad E(a,c)=2^a-3^c,
\]
and hence an exact signed-\(\langle2\rangle\) closure criterion in the quotient
by \(\langle2\rangle\).  Seven named deep conductors have quotient order
greater than two by small-divisor projection, and the explicit
\((233,147),(317,200),(84,53)\) turn fails signed closure.  Nevertheless every
fan twist is in \(\pm\langle2,3\rangle\), so the transported beta index absorbs
that failure; orientation, beta, and phase then have the displayed closed forms
at every fan rung.  The accompanying finite package claims the seven
conductor/order/phase certificates, the bounded PRUNE census, and a stride
formula only under \(\gcd(K,\varphi(D))=1\).  Its C1/C2 facts are exact; its C3
spine continuation is expressly computational evidence plus inference, with
the denial that the corpus records a continuation beyond \((149,94)\).

### (b) Audit-checklist verdicts

**Canonical modes.**

1. **“almost all” quietly upgraded to “all”: not applicable.** No
   density-one claim is used.
2. **induction that presupposes termination: not applicable.** The step and fan
   results are algebraic identities; the finite spine generator has an
   explicit depth.
3. **probabilistic or averaging heuristics presented as proofs: not found.**
   Every claim uses determinant, subgroup, divisibility, or exact residue
   arithmetic.
4. **circular use of a statement equivalent to Collatz: not found.** The
   windowed coset minimum remains missing and no orbit inventory or Collatz
   conclusion is assumed.
5. **exceptional sets dropped from density arguments: not applicable.** No
   density argument occurs.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not applicable.** These are finite unit-group and
   fan identities, not a shift-to-integer realization.
7. **finite verification cited as more than base-case coverage: not found.**
   C1 names exactly seven conductors.  The depth-46 PRUNE census and its divisor
   bounds are stated.  C3 is labeled evidence/inference and explicitly denied
   theorem status.  The every-fan-step assertions have symbolic proofs rather
   than finite extrapolations.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** No convergence is claimed.

**Named patterns.**

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   passed.** The conductor and fan identities are proved from determinant
   normal forms for arbitrary positive unimodular data.  The finite q/order and
   PRUNE claims remain attached to their named conductors and command-line
   bounds.
3. **Consequence sentences are claim surfaces: survived attack.** I attacked
   “the closure obligation dissolves” and “sign/beta/phase transport is
   available at every rung.”  BETA-CL supplies an explicit beta shift in both
   determinant modes; the page then separately retains DL-POSITION,
   orientation attachment, and the consumer-window weld.  Thus it dissolves
   only the \(\langle2,3\rangle\)-class obstruction and does not claim the
   route or missing lower bound solved.
4. **Sequence quantifiers carry inventory bounds in the claim text: passed.**
   Arbitrary-rung statements carry positivity, determinant-one, unit, and gcd
   hypotheses.  C1, C2, and C3 are separately scoped, and the PRUNE depth and
   divisor cutoffs are command-line data.
5. **Reproducibility notes are claims: passed.** The archived `main.py` printed
   its 19 `ok` lines and `all checks passed`; the prescribed depth-46 PRUNE
   rerun regenerated the committed JSON byte-for-byte and printed 38 reported
   pairs with 14 nontrivially pruning ones; `phase_orders.py` printed seven
   passing complete certificates.  The page now assigns the six additional C1
   rows and phase minimality to the scripts that actually carry them.
6. **Verdict words spelled in full: passed.** The repair fold and this report
   use the two full verdict words.
7. **Certified-bracket functions fail loudly: not applicable.** There is no
   capped numerical enclosure.  The bounded divisor census reports only
   divisors actually found and never returns its bound as a certificate.
8. **A harness leg with no failing input is decoration: passed.** A
   non-unimodular fan, wrong divisor, quotient order at most two, reducible
   proposed order, incorrect phase, incompatible PRUNE residue, or deletion of
   the stride gcd premise makes an independent check fail.  The explicit
   \((1,2,7)\) input does fail the unpremised stride claim.

**Pointed-elsewhere disciplines.**

- **Merged-orbit deduplication:** not applicable; there is no orbit ensemble.
- **Evidence tests every statement clause:** the step, both fan modes, C1/C2,
  beta transport, phase certificates, PRUNE lanes, and premised stride each
  have an exit-determining leg.  C3 is tested only as the finite reconstruction
  it claims and retains its explicit inference denial.

### (c) Weakest steps re-derived

1. In a straight fan, \(u=r+nv\), so modulo
   \(D=|2^A-3^K|\),
   \(E(u)\equiv2^{nA}E(r)\).  In a turn, \(u+r=nv\), and
   \(3^S E(u)\equiv-2^aE(r)\).  Hence
   \(xH=H\) in the straight case and \(xH=-3^{-S}H\) in the turn case.
   Since \(\gcd(S,K)=1\) and the quotient order \(q\mid K\),
   \(\gcd(S,q)=1\); therefore turn closure in \(\{H,-H\}\) occurs exactly for
   \(q=1\), or \(q=2\) with \(3H=-H\).  This proves the claimed criterion
   without a discrete logarithm.
2. Reduction modulo \(m\mid D\) maps units onto units and
   \(\langle2\rangle_D\) onto \(\langle2\rangle_m\); the induced quotient map
   makes \(q_m\mid q_D\).  Independently computing
   \(q_m=|\langle2,3\rangle_m|/|\langle2\rangle_m|\) gives the nine displayed
   small-divisor certificates over all seven C1 conductors.  At C2,
   \(x\equiv886\pmod{2593}\) and \(2979\pmod{6791}\), outside both signs of
   \(\langle2\rangle\), so signed closure genuinely fails.
3. The same two fan formulas put \(x\) in
   \(\langle2\rangle\) (straight) or
   \(-2^a3^{-S}\langle2\rangle\) (turn), proving BETA-CL.  Substitution into
   the exact transported-base equation gives respectively
   \[
   (\sigma',\beta',\mathrm{phase})=
   (-\sigma\varepsilon\eta,\beta,-(1+n)A)
   \]
   and
   \[
   (+\sigma\varepsilon\eta,\beta+S,-(A+a)).
   \]
   Direct determinant-generated checks in 12,480 cells confirm both signs.
   Separately, if \(\gcd(K,\varphi(D))=1\), the \(K\)-power map is a bijection
   on the unit group and on \(\langle2\rangle\); thus
   \(3^K=2^A\) forces \(3\in\langle2\rangle\) and
   \(s\equiv AK^{-1}\pmod{\operatorname{ord}_D(2)}\).  The page's premise is
   indispensable at \((1,2,7)\).

### (d) Strongest attack

The strongest attack replaced each finite algorithmic primitive.  Quotient
orders were recomputed as subgroup-cardinality ratios rather than by waiting
for a power of 3 to enter \(\langle2\rangle\); generic fans were generated from
determinant normal forms rather than the Stern--Brocot spine; all seven phase
factorizations were checked with deterministic Miller--Rabin and independent
order-cofactor tests rather than trial division; and every saved PRUNE lane was
reconstructed by exhaustive residue classes rather than iterative CRT merges.
This produced 4,796 fan cells, nine C1 divisor certificates, 79 distinct PRUNE
divisors, and the exact 21/14 lane split.  Attempts to break q-minimality,
orientation signs, beta nonnegativity, C3 scope, and the stride premise all
failed against the repaired text.

### (e) Dependency check

The live ledger has L337, L545, L568, and L580 at tier 0; historical L419 is
refuted at tier 0.  L568 is the coordinate/target setting, L337 is named as the
general-word home of an identity re-derived here, L545/L568 are only the
Fourier fence named for the still-open DL-POSITION obligation, and L580 is
expressly not consumed.  Under a reading that imports any of those tier-0 rows
as a proof premise, (e) fails.  Under the filed reading, all load-bearing
conductor, quotient, beta, phase, projection, and stride statements are
re-derived in the page and in the independent leg.  Although the archived
`main.py` also checks the sibling transport lemma, Lot C does not consume the
Lot A package; this matters because Lot A is refuted-as-stated on an unrelated
denominator/reproducibility fragment.  There is therefore no same-batch premise
or cycle in Lot C.

## Lot C — disjoint reproduction leg

Run from the repository root:

`python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_c_stepcl.py`

The author follows a Stern--Brocot spine, obtains \(q_m\) by advancing powers of
3 until they enter \(\langle2\rangle\), merges PRUNE constraints
incrementally, and proves factor primality by complete trial division.  The
independent leg generates determinant-one fans directly, computes
\(q_m=|\langle2,3\rangle|/|\langle2\rangle|\) by breadth-first group closure,
enumerates all lane residues modulo their lcm, and uses deterministic
Miller--Rabin plus local/global cofactor tests.  Those routes cannot share a
spine-generation, q-stopping, CRT-merge, or trial-division bug.

All computation is exact integer arithmetic.  The fresh run reported eight
step identities, 4,796 generic fan cells, nine small-divisor certificates over
seven C1 conductors, 12,480 transport cells, seven complete phase certificates,
38 PRUNE pairs over 79 unique divisors, and 95 bounded instances of the
premised stride collapse.  Concrete failing inputs are an altered determinant,
a false q value, a reducible order, an incompatible lane, and the unpremised
\((1,2,7)\) stride assertion.  The normal run ends
`LOT_C_RESULT=refutation-failed`.

## Lot C — verdicts

- **Conductor step identity/gcd riders, fan closed form, PROJ, and q-based
  signed-closure criterion:** refutation-failed.
- **Seven C1 conductors, explicit C2 turn, and C3 at its stated
  evidence/inference grade:** refutation-failed.
- **BETA-CL and all-rung sign/beta/phase transport:** refutation-failed.
- **Seven phase/order certificates, bounded PRUNE census, and premised stride
  collapse:** refutation-failed.
- **Lot C / STEPCL package as filed:** **refutation-failed**.

## Lot D claim DRIFT — (a)–(e)

### (a) Restatement

On the shared transport setting, this package claims that each guarded carry is
the predecessor's own signed hover element, but at a computable fan-dependent
offset: \(\Delta=(n+1)A_p\) on a straight and
\(\Delta=A_p+a\) at a turn, with the stated sign and beta shifts.  The drift
requires no step-closure certificate.  Given the actual drifted carry minimum
\(\mu\), the two displayed floors are conditional exact bookkeeping.
The conductor congruence is then claimed to rewrite the drift as a 3-power
twist on the same low 2-window, locating the sole quantitative gap at L568's
still-missing predecessor-conductor windowed coset minimum, with the
two-consumer caveat.  Finally, four exact workshop records kill pinned scalar
substitution, same-offset return, canonical two-step telescoping, and
class-uniform finite-width repulsion.

### (b) Audit-checklist verdicts

**Canonical modes.**

1. **“almost all” quietly upgraded to “all”: not applicable.** There is no
   density-one argument.
2. **induction that presupposes termination: not found.** Fan transport is
   finite algebra.  The prefix-surgery construction extends arbitrary finite
   words and assumes no terminating orbit.
3. **probabilistic or averaging heuristics presented as proofs: not found.**
   The cells, floors, and inverse cylinders are exact.
4. **circular use of a statement equivalent to Collatz: not found.** L568's
   windowed minimum is named as missing, never used.  The page denies that
   filling it would establish the second tape-band consumer.
5. **exceptional sets dropped from density arguments: not applicable.** No
   statistical inference occurs.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not found.** The finite-width kill is only a
   cylinder statement.  The text loudly says the constructed words need not
   satisfy DIV* and H1 and makes no integer counterexample from them.
7. **finite verification cited as more than base-case coverage: not found in
   the surviving clauses.** The 718/704 and workshop counts remain attached to
   seven pairs.  The all-prefix finite-width statement follows from the exact
   two-lift cylinder bijection, not from the sampled prefix lengths.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** No convergence is inferred.

**Named patterns.**

1. **Model-class transport instead of entailment: not applicable.** No model
   class is being promoted.
2. **Uniformity over an infinite family asserted from finitely many instances:
   not found.** The generic hover and 3-twist formulas are algebraic under
   stated fan hypotheses.  The workshop censuses are finite and labeled.
   Prefix surgery has a uniform one-step proof for arbitrary prefix and width.
3. **Consequence sentences are claim surfaces: found.** The page states at a
   turn
   \[
   2^{-\Delta}\equiv3^{\,S-(m+1)K_p}2^R\pmod {D_p}.
   \]
   This is false.  Since
   \(\Delta=(m+1)A_p-R\), the conductor congruence gives
   \[
   2^{-\Delta}\equiv3^{-(m+1)K_p}2^R\pmod {D_p},
   \]
   with no \(3^S\).  The factor \(3^S\) belongs to the already shifted beta
   term.  At the turns with \(v=(46,29)\) and \(v=(65,41)\), the frozen
   equality gives respectively
   \(389916709272\ne543930497421\pmod{1738366812781}\) and
   \(45506285996196942\ne94516367016779628
   \pmod{420491770248316829}\).
4. **Sequence quantifiers carry inventory bounds in the claim text: passed.**
   The seven fan pairs, guarded offsets, \(N\)-windows, actual-\(\mu\)
   conditional, representative-dependent K1 count, and DIV* \(\land\) H1
   exclusion are all stated.
5. **Reproducibility notes are claims: found.** Both archived scripts print
   their promised PASS sentinels, but `three_twist.py` checks the **combined**
   turn exponent \(S-(m+1)K_p\) after beta transport; it never checks the
   page's separate false identity for \(2^{-\Delta}\).  Thus its green N2(ii)
   line does not certify the displayed clause.  Also, the alternate
   435/704 convention and planted-mutation audits have no exit-determining
   committed leg, although the former was independently reproduced here.
6. **Verdict words spelled in full: passed.** This report uses
   `refuted-as-stated` and `refutation-failed` in full.
7. **Certified-bracket functions fail loudly: not applicable.** The only
   capped order helper feeds an exact expected-order assertion; cap exhaustion
   would make that assertion fail rather than certify the cap.
8. **A harness leg with no failing input is decoration: failed for the frozen
   turn equality.** The author twist leg remains green while that equality is
   false because it tests a different combined formula.  Other clauses have
   concrete failing inputs: a bad carry, floor, phase, canonical range, or
   inverse-cylinder lift makes their checks red.

**Pointed-elsewhere disciplines.**

- **Merged-orbit deduplication:** not applicable; no orbit ensemble statistic
  appears.
- **Evidence tests every statement clause:** failed precisely at the separate
  turn-drift equality (and at the unpreserved mutation-audit assertions).
  The correct combined twist, conditional floors, and four kills do have
  independent red-capable checks.

### (c) Weakest steps re-derived

1. The exact carry equation
   \(yD_p=\sigma2^t+sD\) and the fan formula from Lot C give
   \[
   s=[\sigma'3^{\beta'}D_{pp}^{-1}2^{t-\Delta}]_{D_p}.
   \]
   Straight and turn determinant normal forms yield respectively
   \((\sigma',\beta',\Delta)=
   (-\sigma\varepsilon\eta,\beta,(n+1)A_p)\) and
   \((+\sigma\varepsilon\eta,\beta+S,A_p+a)\).
   Extended-Euclidean reconstruction agrees in all 718 guarded cells.  From
   the same carry equation, minimizing over \(t<N\) gives the two conditional
   floors with \(+1\) and \(-2^{N-1}\); all 704 windows survive.
2. For a straight, the full carry has the unshifted low-window factor
   \(3^{\beta-(n+1)K_p}2^t\).  For a turn, it has
   \(3^{\beta+S-(m+1)K_p}2^{t+R}\).  These **combined** formulas are correct in
   all 718 cells.  The page reached the turn formula by placing \(3^S\) inside
   \(2^{-\Delta}\) and thereby double counts it if its preceding
   \(\beta'=\beta+S\) formula is substituted.  The earliest false implication
   is therefore the displayed turn equality, not the conclusion that a
   corrected 3-twist keeps the window low.
3. The workshop witnesses rederive exactly.  K1 gives 327/704 false retained
   cells and 435/704 under the unphased convention; at the intrinsic witness,
   \(M=319433\), pinned \(\mu=2201\), and the asserted floor is 1562383
   (opposite sheet \(\mu=2751\) only raises it).  K2 has carry \(4\notin
   \{5,8\}\).  K3 has exact order 1705, phase 1686, and a negative
   1674-bit composite outside \(1,\ldots,12\).  For K4, each length-\(N\)
   parity cylinder has one residue modulo \(2^N\); the lift matching its own
   next parity retains that residue and the opposite lift adds \(2^N\).
   Iteration writes \(0^W1\) after every finite prefix.

### (d) Strongest attack

The strongest attack separated the drift factor from the already shifted beta
factor instead of trusting the green combined-form checker.  It succeeded:
two of the three recorded turn rows refute the displayed equality exactly; the
first turn modulo 13 passes only accidentally because \(3^S=1\) there.
Replacing its exponent by \(-(m+1)K_p\) repairs both rows, and then the
combined correct carry formula survives all cells.  Independent
extended-Euclidean carries, reverse-offset floor enumeration, cofactor order
tests, both K1 sheet conventions, and brute inverse-cylinder generation failed
to find any further mathematical defect.  The package nevertheless falls as
filed because its central derivation contains a false equality and its cited
leg tests a different statement.

### (e) Dependency check

Lot D follows Lot A only for the common page's definitions.  It does not
consume Lot A's refuted denominator-ceiling clause or its package verdict.
The sign/beta/phase law is also the Lot C law; Lot C was verified earlier in
this report and returned refutation-failed, and the formula is independently
re-derived again here, so the batch order is acyclic.  In the live ledger,
L337, L568, L600, and L601 are proved at tier 0.  L337 and L600/tape-bit
pages are named homes for identities reconstructed here; L601/DIV* is only the
class explicitly excluded from K4.  L568's (MISSING) windowed minimum is an
open obligation, not a premise, and the floors are explicitly conditional on
the actual \(\mu\).  Under a reading that consumes any of those tier-0
statements rather than the displayed derivations, (e) fails; under the filed
reading, they are conditions/context.  Dependency standing does not repair
the intrinsic false turn equality.

## Lot D — disjoint reproduction leg

Run from the repository root:

`python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_d_drift.py`

The author uses `pow` inverses, reconstructs its fixed spine by a
Stern--Brocot walk, advances an order until return, and computes cylinder
residues from a carry recurrence.  The independent leg uses extended Euclid,
determinant-mode normal forms, prime-cofactor order tests, reverse-offset
minimum scans, and brute enumeration of all residues in each inverse cylinder.
It also parses the frozen prose and the checker source separately.  These
routes cannot share an inverse primitive, fan-classification, order-stopping,
or cylinder-recurrence bug.

Exact output covered 718 drift/twist cells, 704 conditional windows, both K1
censuses, K2/K3, and 1,016 brute prefix/width instances.  Failing inputs include
the two displayed false turn rows, an opposite pinned sheet, a noncanonical
second carry, and an incorrect cylinder lift.  The normal run ends
`LOT_D_RESULT=refuted-as-stated`.

## Lot D — verdicts

- **Drifted-family identification, no-certificate drift, and conditional
  actual-\(\mu\) floors:** refutation-failed.
- **Correct combined 3-power low-window form and identification of L568's
  missing quantitative input:** refutation-failed.
- **Displayed turn equality used to derive that form, and its claimed checker
  coverage:** refuted-as-stated.
- **Four workshop scalar/interface kills at their stated scopes:**
  refutation-failed.
- **Lot D / DRIFT package as filed:** **refuted-as-stated**.

## Lot E claim FLOOR — (a)–(e)

### (a) Restatement

For an infinite parity word with one-positions \(e_p\), the package identifies
the real FLOOR condition with convergence of the same Bernstein series
\[
 B_{\mathbb R}(w)=\sum_{p\ge0}\frac{2^{e_p}}{3^{p+1}}
\]
whose negative is the standard \(2\)-adic conjugacy value \(\nu(w)\).  It
claims that real convergence is bounded multiplicative distortion of the
parity-only orbit model and, using L683, gives an effective Abel--Dini bound.
The package constructs two explicit aperiodic words \(w_1,w_2\) in the
stated \(DIV^*\land H1\) class, with FLOOR false for \(w_1\) and true for
\(w_2\).  Finite changes to \(w_2\) then realize every parity prefix, so the
complete \((8,5)\) and \((19,12)\) conductor censuses remain exactly uniform.

Conditionally on the filed L601/L683 interfaces, the residual statement
(F-TIF) is claimed equivalent in truth value to L527 while being strictly
narrower than TIF* and invisible at every finite rung.  Finally, the package
proves that its natural real partial sums have exact denominator
\(3^{p+1}\) and very poor error relative to that denominator, and invokes the
Terras inverse-cylinder bijection at the \(2\)-adic place.  As filed, it draws
the stronger obituary conclusions that these facts close every
approximation-quality comparison at both places and close the FLOOR branch.
Those consequence sentences are part of the package audited here.

### (b) Audit-checklist verdicts

**Canonical modes.**

1. **“almost all” quietly upgraded to “all”: not found in the census
   theorem.**  The washout uses a literal extension for every finite word,
   rather than a density-one sample.  The broader “no comparison” conclusion
   has a different quantifier defect, filed below.
2. **induction that presupposes termination: not found.**  The inverse-cylinder
   induction is finite and word-first; it assumes neither termination nor the
   existence of a divergent integer orbit.  The critical words are defined
   directly for all block indices.
3. **probabilistic or averaging heuristics presented as proofs: not found.**
   The two census totals are exact uniform counts.  The failed closure step is
   unsupported method-class quantification, not a probabilistic heuristic.
4. **circular use of a statement equivalent to Collatz: not found in the
   surviving mathematics.**  The page explicitly calls (F-TIF) equivalent to
   L527, not a reduction or proof of L527.  Its declaration that the branch is
   closed is a program verdict, not a purported proof of Collatz.
5. **exceptional sets dropped from density arguments: not applicable.**  No
   density inference is used.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: found in the obituary consequence.**  The finite
   cylinder bijection itself is correct: every target residue has one word at
   every level.  It does not imply that compatibility with the *global*
   \(H1\), real-convergence, word-grammar, and nonnegative-integrality
   requirements can supply no cross-place inequality.  Indeed (F-TIF) is
   exactly such an infinite compatibility question.  The page acknowledges
   grammar may matter but nevertheless declares every size comparison closed
   without defining or proving that universal assertion.
7. **finite verification cited as more than base-case coverage: found in the
   evidence-coverage claim for (VII′).**  `new_work.py` checks only
   \(A\in\{8,12\}\) and \(1\le n<400\), yet its named check and the aggregator
   are presented as evidence for the every-\(A\), every-integer “other place”
   clause.  The general bijection is elementary and was independently proved
   below, but it is not established by that finite run.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not found.**  The real series is explicitly a word condition; the
   transition back to actual positive orbits is conditional on L683/L601 and
   is labeled that way.

**Named patterns.**

1. **Model-class transport instead of entailment: found at the two-place
   closure step.**  Treating all finite \(2\)-adic cylinders/targets alike
   classifies their finite models.  It does not entail that no coherent
   infinite word satisfying the additional real and anchor laws can obey a
   useful comparison.
2. **Uniformity over an infinite family asserted from finitely many instances:
   found in the frozen N5 leg.**  Its finite \(A,n\) loops are described as
   checking the universal clause.  A separate two-lift induction is required
   for all \(A\); even that induction quantifies over cylinders, not over all
   possible approximation arguments.
3. **Consequence sentences are claim surfaces: found, and load-bearing.**
   The exact denominator/tail display only prices the package's *natural
   partial sums*.  It does not prove that no auxiliary rational sequence,
   regrouping, functional relation, or word-structured comparison can use the
   real limit.  In fact, the explicit sparse-block word in part (c) has a
   Liouville real Bernstein value, witnessed by rational eventually-periodic
   tail completions, even though its natural partial sums obey (VII).
   Likewise the Terras bijection supplies no theorem quantifying over all
   comparisons.  Thus “zero Diophantine quality,” “no comparison,” “can only
   restrict,” and “this closes the FLOOR branch” are stronger than their
   proved antecedents.  The narrower final steer that a surviving argument
   must use word grammar is consistent with this counterexample; it does not
   rescue the broader preceding sentences.
4. **Sequence quantifiers carry inventory bounds in the claim text: passed for
   the exact clauses.**  The \(p\)-indexed partial sums, all block indices,
   finite prefix length \(A\), two named census rungs, and critical/AP-ramp
   families are stated.  The failed method-class conclusion has no inventory
   at all, which is part of why it is not a theorem.
5. **Reproducibility notes are claims: partly failed.**  A fresh archived run
   reproduced 218/285/38/11/6 PASS lines and `RESULT PASS`; regenerated census
   JSON and the toy table matched their committed bytes.  The supplied
   machine-local `WROTE` prefixes are cosmetic only.  But the N3/N5 arithmetic
   checks do not test the universal no-method consequence: the latter is
   emitted as `NOTE N5_pinch_is_empty_at_both_places`.
6. **Verdict words spelled in full: passed.**  This report uses
   `refuted-as-stated` and `refutation-failed` in full.
7. **Certified-bracket functions fail loudly: passed.**  The frozen schedule
   cross-checks its adjusted logarithmic floor with exact inequalities, and
   the independent integer floor-logarithm agrees.  No capped approximation is
   returned as a certificate.
8. **A harness leg with no failing input is decoration: failed for the
   obituary consequence.**  The exact antecedent legs have red inputs (wrong
   bracket, cylinder lift, denominator, sheet, or Abel--Dini constant), and the
   mutation leg demonstrates several.  There is no formal predicate whose
   failure would make the no-comparison/no-method assertion red.

**Pointed-elsewhere disciplines.**

- **Merged-orbit deduplication:** not applicable; the word and residue censuses
  are not orbit-ensemble statistics.
- **Evidence tests every statement clause:** failed at the universal
  approximation-method and branch-closure clauses.  The exact interface,
  schedules, censuses, denominator bound, and finite-cylinder facts do have
  red-capable evidence.

### (c) Weakest steps re-derived

1. Put \(d_i=20+i\), \(D_i=\sum_{h<i}d_h\), and define \(G_i\) by the filed
   exact floor.  Integer comparison with the two adjacent powers of two gives
   \[
   \left(\frac{i+2}{2}\right)^c\le
   R_i:=\frac{3^{D_i}}{2^{D_i+G_i}}
   <2\left(\frac{i+2}{2}\right)^c.
   \]
   The same comparisons give \(G_0=0\) and \(1\le g_i=G_{i+1}-G_i\le d_i\).
   For \(E_i=D_i+G_i\), the anchor score satisfies
   \(B_{i+1}-B_i=3-2(d_i+g_i)<0\), while the next clearance is at least
   \(3d_{i+1}-2d_i=d_i+3\).  A block contributes between
   \(1/R_i\) and \(3/R_i\) to \(\sum 1/R_p\).  Hence \(c=1\) dominates a
   harmonic series and \(c=2\) is dominated by a constant multiple of
   \(\sum(i+2)^{-2}\).  The exact construction and its FLOOR discrimination
   survive.
2. For a word \(u\) of length \(A\), direct composition gives
   \(2^AT^A(x)=3^{O_A}x+C_A\).  Thus exactly one residue
   \(R_A=-C_A3^{-O_A}\pmod {2^A}\) realizes \(u\).  Its two lifts differ at
   time \(A\) by the odd number \(3^{O_A}\), so they realize the two possible
   next parities.  This proves the cylinder bijection inductively for every
   \(A\), independently of the author's seed-first enumeration.  Counting
   residue classes in \([0,2^A)\) by quotient and remainder gives \(236\) at
   \((8,5)\).  At \((19,12)\),
   \(2^{19}=73\cdot7153+2119\), and the generated sheet
   \(\{\pm13^{-1}2^j\}\) has 3410 elements; weighting it gives \(249944\).
   Negation preserves that signed sheet.  The finite-rung washout arithmetic
   survives.
3. Writing the \(p\)-th natural partial sum over \(3^{p+1}\), every earlier
   numerator term is divisible by \(3\), while the last is
   \(2^{e_p}\not\equiv0\pmod3\); its reduced denominator is therefore exact.
   Positivity gives
   \(T_pq_p\ge2^{e_{p+1}}/3\ge2^{p+1}/3\).  This proves only that *these*
   approximants are poor.  As an exact logical control, the periodic word
   \(110\) has
   \[
   B_{\mathbb R}=(1/3+2/9)\sum_{j\ge0}(8/9)^j=5,
   \]
   a rational limit, while its natural partial sums satisfy the same
   \(T_pq_p\to\infty\) bound.  Thus the displayed antecedents do not
   characterize the Diophantine quality of the limit.

   There is also an exact counterexample to the literal “zero Diophantine
   quality, for any word” consequence.  Divide a word into three-letter
   blocks, use \(110\) except at block indices
   \(M_1=1,\ M_{j+1}=100(j+1)M_j\), and use \(101\) at each \(M_j\).  Both
   block types contain two ones.  Relative to the all-\(110\) value \(5\), a
   special block at \(M\) adds \((2/9)(8/9)^M\), so
   \[
   B=5+\frac29\sum_{j\ge1}(8/9)^{M_j}.
   \]
   Continuing with \(110\) after the \(j\)-th special block gives a rational
   \(r_j\) with reduced denominator exactly
   \(q_j=9^{M_j+1}\): over that common denominator, every older contribution
   is divisible by \(3\) and the newest numerator \(2\cdot8^{M_j}\) is not.
   The remaining tail is less than \(2(8/9)^{M_{j+1}}\).  Since
   \(2(8/9)^6<1\), \(9<2^4\), and
   \[
   1-\left\lfloor M_{j+1}/6\right\rfloor
     +4j(M_j+1)
   \le 1-16(j+1)M_j+4j(M_j+1)<0,
   \]
   one has \(0<B-r_j<q_j^{-j}\).  Since \(q_j\to\infty\), the usual rational
   separation argument also proves \(B\) irrational.  Thus \(B\) is
   Liouville.  Its *natural* partial sums still obey (VII), but
   eventually-periodic tail completions give arbitrarily high-quality
   approximants.  At the other place, one cylinder per target at each \(A\)
   likewise does not rule out restrictions on the coherent infinite prefix
   chain.

### (d) Strongest attack

The strongest attack first tried to break the mathematical obituary inputs
instead of its rhetoric.  Exact integer schedule generation, the two
conductor counts, word-first cylinder induction, Bernstein regrouping, the
Abel--Dini per-term identity, and the denominator/tail lower bound all
survived.  The conditional implication between F-TIF and L527 also has the
filed directions once its named hypotheses are granted.

The attack succeeded one step later.  Neither (VII) nor (VII′) defines a class
of admissible approximants or comparisons, and their proofs do not quantify
over such a class.  The rational period-\(110\) control demonstrates why poor
natural partial sums cannot be promoted to a property of the limit, and the
sparse \(110/101\) construction goes further: it is a valid parity word whose
Bernstein value is Liouville via explicit eventually-periodic-tail
approximants, while all of its natural partial sums still satisfy (VII).
Finite-cylinder equality across targets similarly cannot exclude constraints
on a compatible infinite word.  Source inspection confirmed that the author
checks only the antecedent facts and prints the claimed pinch as a NOTE.  The
page carefully labels a similar “non-existence of every possible race” as
mere prose at line 286, but makes the broader exclusions at lines 238--264
without that fence and uses them in its branch obituary.  This is a false or,
under its narrowest reading, unproved load-bearing consequence, so the package
falls even though its exact arithmetic core resisted refutation.

### (e) Dependency check

The live parent ledger at filing time records L683 at tier 1, with no stale
mark; it supports the actual-orbit reciprocal-sum input used in (III).  L527 is
the open target, not a premise.  L601, L577, L600, L568, and L580 are at tier
0, also without stale marks.

The required dual readings are as follows.

- The identity \(\nu(w)=-\sum2^{e_p}/3^{p+1}\) is named through a tier-0
  corpus lead, but it was re-derived term by term here and is also the
  correctly credited classical conjugacy formula in
  [Bernstein--Lagarias (1996), eq. (1.6)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6975BB4A8C46CF6842217043AAF9EC13/S0008414X0004606Xa.pdf/div-class-title-the-3-span-class-italic-x-span-1-conjugacy-map-div.pdf).
  Under the classical-import reading it is not a tier-0 premise; under a
  corpus-lead-only reading, (e) fails.
- The F-TIF equivalence is explicitly conditional on L601's tier-0
  positionality/TIF* equivalence and on L683.  As a conditional statement it
  was checked under that named condition and does not promote L601; if read as
  an unconditional conclusion consuming L601, (e) fails.
- The \(H1\) status and finite-change persistence of the critical/grafted
  words invoke L577 and the tape-weld results at tier 0.  The universal
  inverse-cylinder fact invoked through L600 was independently proved above,
  but the global \(H1\) assertions were not.  Under the page-wide
  conditionality fence these are named conditions; if consumed as established
  premises, (e) fails.
- L568's sheet is used only for the two finite census definitions, and its
  signed subgroup was reconstructed directly.  L580's anchor alternative is
  explicitly untouched.

There is no dependency on another claim in this five-lot batch.  Hence the
batch order remains A, B, C, D, E with no cycle.  These dual dependency
readings do not repair the intrinsic unsupported obituary consequence.

## Lot E — disjoint reproduction leg

Run from the repository root:

`python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_e_floor.py`

The author adjusts each schedule floor locally, enumerates all prefix/seed
residues forward and in reverse, and tests the two-place pinch on selected
\((A,n)\) loops.  The independent leg uses a generic exact integer
floor-logarithm, generates only \(\langle2\rangle\) and analytically weights
its residue classes, constructs cylinders word-first from affine
coefficients, and separately inspects the frozen AST/prose.  These routes
cannot share a local floor-adjustment, prefix-enumeration, seed-orbit, or
consequence-coverage bug.

The exact run checked 360 critical-schedule cells, both census totals, 8190
word-first cylinders through \(A=12\), 256 interface regroupings, 91
denominator/tail instances, the period-\(110\) rational control, and the
sparse-block Liouville construction (including direct exact checks of its
first two approximation bounds and an all-stage integer inequality).  A wrong
floor bracket, sheet residue, lift, last-term congruence, Liouville exponent,
or source coverage signature makes the leg fail.  It prints the missing
universal consequence predicate as an expected finding and ends
`LOT_E_RESULT=refuted-as-stated`.

## Lot E — verdicts

- **Classical Bernstein interface, Archimedean reading, bounded distortion,
  and L683-conditional Abel--Dini bound:** refutation-failed.
- **Aperiodic \(c=1/c=2\) critical pair and nonvacuity, under the named
  tier-0 \(H1\) interfaces:** refutation-failed.
- **Finite-change washout and exact \((8,5)\)/\((19,12)\) census arithmetic,
  under the named tier-0 persistence interface:** refutation-failed.
- **F-TIF equivalence to L527, with its stated L601/L683 conditionality:**
  refutation-failed.
- **Exact natural-partial-sum denominator/tail facts and the Terras
  inverse-cylinder bijection:** refutation-failed.
- **Universal “zero Diophantine quality,” no-comparison, and FLOOR-branch
  closure consequences:** refuted-as-stated.
- **Lot E / FLOOR package as filed:** **refuted-as-stated**.

## Attacks that failed

The Lot A signed exhaustive denominator search found no counterexample on the
entire finite guarded multiplier domain at the seven recorded pairs. Direct
transport algebra, phase certificates, and the cap-32 beta census also survived.
For Lot B, the repaired companion-law quantifier, typed codomains, residual
Type-M ceiling, and globally unrolled surviving rays resisted direct
countermodels.  For Lot C, determinant fans, subgroup-cardinality closure,
seven phase certificates, the PRUNE census, and the premised stride collapse
all rederived.  Lot D's hover identification, corrected combined 3-twist,
conditional floors, and four workshop kills survived after the displayed
extra-\(3^S\) error was isolated.  Lot E's interface, exact critical pair,
analytic censuses, conditional bridge, and both exact Diophantine antecedents
survived; only their stronger obituary inference fell.

## Verdict summary

- Lot A / TRANSPORT: **refuted-as-stated**.
- Lot B / BARRIER: **refutation-failed**.
- Lot C / STEPCL: **refutation-failed**.
- Lot D / DRIFT: **refuted-as-stated**.
- Lot E / FLOOR: **refuted-as-stated**.
