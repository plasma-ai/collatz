---
name: verification_report
desc: Fresh-context adversarial report on the frozen WELD, PERTIF, and MINGAP packages.
tags: []
sources:
  - https://theses.hal.science/tel-01272318
  - https://doi.org/10.4153/CJM-1996-060-x
  - https://doi.org/10.1016/S0304-3975(96)00080-1
  - https://doi.org/10.1016/j.tcs.2007.10.020
  - https://doi.org/10.1007/3-540-55808-X_31
created: 2026-07-30T16:52:00Z
updated: 2026-07-30T16:55:14Z
---

# verification_report

## Header block

- **Verify vehicle:** `main.collatz.research.verify_weld_wave`, an isolated
  verify steward commissioned by `main.collatz.research`; the commissioning
  chain authored the docket, so candidate verdicts route to both
  `main.collatz.research` and countersigning grader `main.collatz`.

- **Frozen branch and commit:** `main.collatz.research` at
  `89da162e0e860cd1f33198fa0d9eb0bb927b322a`.

- **Lot A claim page:** `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index.md`;
  frozen page SHA-256
  `1478de03dea74fd1cb364189122e5ff045a84aac66c63f54450422dbe9c1f558`.
  The whole frozen evidence tree at
  `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/`
  was read after the independent leg.

- **Lot B claim page:** `math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/_index.md`;
  frozen page SHA-256
  `088e339c86dadfc1b0f6a5e5b73201e49eb3fb0b44c52f0e138366f7d62cf876`.
  The whole frozen evidence tree at
  `math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/`
  was read after the independent leg.

- **Lot C claim page:** `math/models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/_index.md`;
  frozen page SHA-256
  `9f665661232f5f2c34a6c9cbe62ccd7ce1e69b3113cf7f0cda74b974c2ba630d`.
  The whole frozen evidence tree at
  `math/models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/`
  was read after the independent leg.

- **Frozen context pages read, as definitions rather than docket claims:**
  `math/g1_tower/L600_post_tape_universality/_index.md`,
  `math/g1_tower/L601_tape_infinitude_form/_index.md`,
  `math/spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/_index.md`,
  `math/spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/_index.md`,
  `math/g2_divergence/L568_coset_minimum_reduction/_index.md`,
  `math/models_computation/L19_immortal_tag_configurations/_index.md`, and
  `math/models_computation/L19_immortal_tag_configurations/doors/minimal_programmable_extension/_index.md`.

- **Literature bytes checked:** the pin's
  `math/library/collatz/computation/de_mol_2008_tag_systems_collatz.pdf` and
  `math/library/collatz/surveys/lagarias_2003_annotated_bibliography_1.pdf`;
  downloaded primary PDFs by Bernstein--Lagarias, Korec, and Ivanov as
  identified under the relevant lot. Kaščák's primary chapter remained
  access-walled, exactly as the frozen claim discloses.

- **Maps and arithmetic:** Lots A and B use the shortcut map
  \(T(x)=x/2\) for even \(x\), \(T(x)=(3x+1)/2\) for odd \(x\), and the
  associated \(2\)-adic seed. Lot C uses deterministic elementary
  two-counter machines and the claim's total positive generalized Collatz
  functions. Every verifier computation uses Python integers or
  `fractions.Fraction`; no floating-point value carries a verdict. The
  accepted runtime was CPython 3.13.12.

The report gives candidate verdicts only. It asserts no tier and performs no
promotion.

## Independence

The following facts were read from command output, not inferred from the
claim pages.

1. **Committed-clean/no merge commit.** Before verification, `git status`
   showed no tracked modification, no `MERGE_HEAD`, and no conflict; the sole
   untracked entry was this node's own
   `.fractal/main.collatz.research.verify_weld_wave/` write surface.
   `git log --merges main.collatz.research..HEAD` printed no merge.
2. **Unmoved merge-base.** The first-iteration baseline and the filing-time
   value of `git merge-base HEAD main.collatz.research` were both exactly
   `89da162e0e860cd1f33198fa0d9eb0bb927b322a`.
3. **Pin resolves.** `git rev-parse` and `git cat-file -e` resolved that
   literal pin.
4. **Committed-byte artifact read.** All docket and context trees were
   extracted into node scratch with `git archive <pin> <paths> | tar -x`.
   No claim or author evidence was read from a working tree.

`fractal radio subs` printed only its CSV header at both the initial and
filing checks: the subscription table was **EMPTY**, nothing was
auto-unsubscribed, and no subscription was created. The metadata-only sealed
inbox check printed `0 unread (0 total)` and `[]`. There were therefore **no
inbox-arrival UUIDs** to log; no message was opened, read, answered, or acted
on. No node was spawned. Each author evidence tree was opened only after that
lot's independently written harness had run. All writes stayed under this
node's `memory/` and `tmp/` surfaces.

## Lot A claim WELD — (a)–(e)

**(a) Restatement in the verifier's words.** At a ladder rung with odd
\(D=|3^K-2^A|<2^A\), multiplication by \(D\) is said to turn the classical
prefix/seed-residue bijection into a prefix/canonical-numerator bijection.
CRT then lets any canonical numerator be lifted to any prescribed nonempty
set \(F\subseteq\mathbb Z/D\), without changing its first \(A\) \(2\)-adic
digits. The canonical representative is exactly equidistributed modulo \(D\)
up to the endpoint discrepancy, and the seed-1 prefix makes it nonunit.
Clauses (e)--(f) promote those facts to an exhaustive claim about *every*
prefix-determined lift rule, clause (g) transfers the kill conditionally into
the `DIV* ∧ H1` class, and the coherence identity says the full numerator
family is merely an invertible coordinate system for the tape. The page also
claims the exact \((19,12)\) census and a family-uniform band obstruction.

**(b) Audit checklist, item by item.**

1. **"almost all" quietly upgraded to "all": refuted-as-stated at the
   lift-rule consequence, not at the census.** The density statement is exact.
   The universal “any weld” in (e), however, is not entailed by the two
   special forms considered in (a)--(d).
2. **induction that presupposes termination: not applicable.** No
   load-bearing induction over an orbit occurs.
3. **probabilistic or averaging heuristics presented as proofs:
   refuted-as-stated in the lane conclusion.** Clause (c)'s census is a
   theorem, but uniform marginal distribution does not prove that no
   word-specific functional of the bijective coordinate can be useful.
   “Coin flip” and “zero yield” are interpretations, not consequences of
   equidistribution.
4. **circular use of a statement equivalent to Collatz: not applicable to
   the arithmetic clauses.** Clause (g) is explicitly conditional rather
   than a proof of L527.
5. **exceptional sets dropped from density arguments: no defect found.**
   The endpoint discrepancy is retained as \(O(|F|)\), and the exact count
   retains every prefix.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   no defect in (b).** Equality modulo \(2^A\) really does preserve the
   first \(A\) digits. The later impossibility rhetoric fails for a different
   reason: an invertible coordinate change can still expose a useful theorem.
7. **finite verification (~2^71) cited as more than base-case coverage:
   no defect in the identities; wording defect in the route closure.**
   The bijection and twist have analytic proofs, so \(A=19\) is illustration.
   It cannot certify the meta-claim that no functional can ever help.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.**
9. **Model-class transport instead of entailment: no separate model-class
   issue.** The analogous entailment failure is the syntactic
   classification of all lift rules into “existential” or “canonical”; the
   explicit third rule below is omitted.
10. **Uniformity over an infinite family asserted from finitely many
    instances: no defect in Lemmas 0--1 or (a)--(d).** Their proofs are
    uniform. The seven computed bands are expressly separated from the
    conditional asymptotic extension.
11. **Consequence sentences are claim surfaces: refuted-as-stated.**
    Clauses (e)--(f), “the bridge supplies no word-specific handle,” and
    “re-encoding ... is proved to be work with zero yield” do not follow
    from the displayed bijections.
12. **Sequence quantifiers carry inventory bounds in the claim text:
    refuted-as-filed in clause (g)'s proof.** It uses the false dichotomy
    “\(P_N\to\infty\); otherwise \(P_N\) is bounded.” A positive sequence
    can be unbounded without tending to infinity. The invariance statement
    is repairable, but the printed proof omits the needed subsequence
    argument.
13. **Reproducibility notes are claims: arithmetic note reproduced, coverage
    note is incomplete.** The author command printed checker counts
    \(8,6,4\), zero failures, and `PASS`; its mutation audit rejected all
    three mutations. It does not exercise an arbitrary fixed noncanonical
    lift rule or the invalid sequence dichotomy.
14. **Verdict words spelled in full: satisfied in this report.**
15. **Certified-bracket functions fail loudly: not applicable.** No capped
    enclosure carries this claim.
16. **A harness leg with no failing input is decoration: satisfied.** The
    verifier harness rejects a changed census, an overlapping-sheet
    mutation, and a flipped coherence sign; it also exhibits an actual
    omitted lift rule.

Per-part disposition: Lemma 0 survived an independent direct-\(T\) check and
classical audit; Lemma 1 and clauses (a)--(d) survived. Clauses (e)--(f) fell
as universal claims. Clause (g)'s stated finite-change conclusion appears
true under its named condition, but its filed proof has the sequence gap
above. The coherence congruence and bijective re-encoding survived, while the
claim that coordinate equivalence proves mathematical uselessness did not.
The \((19,12)\) factorization, order, sheet cardinality, and
\(249\,944/524\,288\) measurement all survived. The principal-coset
family-uniform band obstruction survived within its stated conditional
asymptotic fence; the stronger claim that this exhausts word-specific uses
did not.

**(c) Weakest steps re-derived.**

1. Since \(D\) is odd, multiplication by \(D\) permutes
   \(\mathbb Z/2^A\). Thus the prefix-residue bijection gives the
   canonical-numerator bijection. Counting the integers in
   \([0,2^A)\) over each residue of \(F\) gives either
   \(\lfloor2^A/D\rfloor\) or \(\lceil2^A/D\rceil\) per residue, hence
   error strictly below \(|F|\). At \((19,12)\), two independent
   enumeration directions both gave \(249\,944\).
2. Prefix compatibility gives
   \(\widehat X_jD_j^{-1}\equiv
   \widehat X_{j+1}D_{j+1}^{-1}\pmod{2^{A_j}}\). Alternating convergent
   signs give
   \(D_jD_{j+1}^{-1}\equiv
   -3^{K_j-K_{j+1}}\pmod{2^{A_j}}\), proving the twist. This is indeed an
   invertible reparameterization; no impossibility theorem follows from
   invertibility alone.
3. For clause (g), after a finite prefix change one has
   \(P'_N=3^cP_N\) and
   \(S'_N=E'+3^{-c}(S_N-E)\), where \(S_N-E\ge0\) is the unchanged tail.
   Hence \(P'_N(1+S'_N)\) separately lower-bounds a positive constant
   times \(P_N\) and \(P_N(S_N-E)\). If the new product were bounded
   along a subsequence, both terms would be bounded there, forcing
   \(P_N(1+S_N)\) bounded there, a contradiction. This repairs the
   result but is not the proof printed at the pin.

The explicit counterexample to (e)--(f) is at \((A,K)=(8,5)\), \(D=13\).
For each prefix let \(x=\widehat X(w)\), and choose the unique
\(m(w)\pmod{13}\) such that
\[
   \Lambda(w)=x+2^8m(w)\equiv w_0\pmod{13}.
\]
This is a fixed prefix-determined lift rule. It lands in
\(F=\{0,1\}\) for every word, and its selected residue recovers \(w_0\).
For the unit subfamily \(F=\{1\}\), membership itself is the nonconstant
predicate \(w_0=1\). It is neither the existential statement in (a) nor the
canonical rule in (d), and reads no tail. It is intentionally engineered and
does not solve L568; its force is logical: the quantifier in (e)--(f) needs an
admissibility definition that excludes it.

**(d) Strongest failed attack.** I attempted to falsify the arithmetic core
by enumerating all \(2^{19}\) words through the carry recurrence, independently
enumerating all residues without words, simulating \(T\) for every seed through
\(A=12\), and checking all \(2^{19}\) coherence cells. The attack failed:
both census routes returned \(249\,944\), every tested map was bijective, the
seed-1 witness held, and every twist cell agreed. What did not fail was the
separate quantifier attack on (e)--(f) and the proof audit of (g).

**(e) Dependency check.** At filing, the live parent ledger was read via
`git show main.collatz.research:math/lemmas.md` at parent commit
`84404add41d6e05ae261a65ae2db6d8741db8acd`; the saved bytes had SHA-256
`c22b22d431c4c5b945d5a9d388b63a43794cf300e44b2b4f1a90ec7712f66046`.
L600 and L601 were both tier 0. Dual reading:

- if Lemma 0 consumes L600 as a tiered corpus premise, (e) fails;
- if it consumes the independently re-derived classical
  Terras--Everett--Lagarias prefix-residue bijection, Lemma 0 has no
  tier-0 load-bearing premise and (e) passes;
- clause (g) is a theorem conditional on L601's named positionality
  inventory. Under that named condition its dependency reading passes;
  it must not be promoted to an unconditional claim or treated as consuming
  a tier-at-least-1 L601.

No claim from Lot B or C is a premise of Lot A.

## Lot A — disjoint reproduction leg

**Author route.** The author's \(A=19\) census uses quotient/remainder
counting; its word checker exhausts a smaller rung and its lane checker
exhausts the named pair. **Verifier route.** `memory/harness/lot_a/main.py`
builds every length-19 parity word by the carry recurrence, separately scans
the residue ring without constructing words, and separately simulates \(T\)
on residue representatives. These routes cannot share a quotient-counting or
word-generation bug. The full exact rerun is:

```sh
NODE_ROOT="$PWD/.fractal/main.collatz.research.verify_weld_wave"
python3 "$NODE_ROOT/memory/harness/lot_a/main.py"
```

It prints the exact count, 524,288 coherence cells, the explicit omitted rule,
and three rejected mutations. The author reference run from freshly archived
bytes also printed all checks green, but is corroboration rather than the
disjoint leg.

## Lot A — verdicts

- **Claim WELD package:** **refuted-as-stated**.
- **Surviving fragments:** Lemma 0 on the classical-import reading; Lemma 1;
  (a)--(d); the exact census; the coherence identity and bare bijective
  re-encoding; the scoped principal-coset band obstruction.
- **Fallen or unproved fragments:** the exhaustive lift-rule dichotomy
  (e)--(f); clause (g)'s filed proof; and every “no possible handle/zero yield”
  consequence inferred solely from bijection or equidistribution.

## Lot B claim PERTIF — (a)–(e)

**(a) Restatement in the verifier's words.** An eventually periodic parity
word, after a prefix of length \(L\), repeats a length-\(p\) block with \(k\)
ones. The package claims `DIV*` exactly when \(3^k>2^p\), computes the
associated \(2\)-adic seed as a negative rational in that regime, and invokes
the finite-binary-support criterion to conclude infinitely many nonzero tape
bits. Thus no eventually periodic word is a TIF* counterexample. It then
claims a stronger exact-rational/L568 disjointness.

**(b) Audit checklist, item by item.**

1. **"almost all" quietly upgraded to "all": no defect in parts
   (1)--(3).** Their geometric argument is uniform over eventual periods.
2. **induction that presupposes termination: not applicable.**
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** The proof uses exact geometric growth and a rational identity.
4. **circular use of a statement equivalent to Collatz:
   refuted-as-stated in the structured-numerator consequence.** The claim
   “rational tape exactly when word eventually periodic” uses the open
   rational-seed \(\Rightarrow\) eventually-periodic-parity half of the
   Bernstein--Lagarias Periodicity Conjecture. Parts (1)--(3) prove only the
   other direction for the class at hand.
5. **exceptional sets dropped from density arguments: not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   refuted-as-stated in the consequence.** Eventual periodicity of a binary
   expansion characterizes rational \(2\)-adics, but the tape is the parity
   image under the nontrivial conjugacy. Rationality preservation by the
   inverse conjugacy is the conjectural step, not a formal shift fact.
7. **finite verification (~2^71) cited as more than base-case coverage: no
   defect in parts (1)--(3).** Their proof is analytic; finite evidence is
   illustrative. The author evidence cannot certify the untested consequence.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.**
9. **Model-class transport instead of entailment: not applicable beyond the
   conjugacy entailment failure already recorded.**
10. **Uniformity over an infinite family asserted from finitely many
    instances: no defect in parts (1)--(3).** Constants and period parameters
    are explicit.
11. **Consequence sentences are claim surfaces: refuted-as-stated.** The
    “exactly when,” “disjoint,” and “no TIF* word's tape” sentences were
    attacked separately and do not follow.
12. **Sequence quantifiers carry inventory bounds in the claim text: no
    defect.** The prefix length and periodic block are explicitly quantified.
13. **Reproducibility notes are claims: partial coverage reproduced.** The
    author command printed five checks, zero failures, and `PASS`, and its
    mutation was rejected. It has no check for the structured-numerator
    consequence.
14. **Verdict words spelled in full: satisfied in this report.**
15. **Certified-bracket functions fail loudly: not applicable.**
16. **A harness leg with no failing input is decoration: satisfied.** Three
    arithmetic mutations fail; a truth-table countermodel and an exact
    periodic rational expose the consequence defect.

Parts (1)--(3) survived. “Every TIF* counterexample word is aperiodic” also
survived: an eventual-periodic word in the expanding regime has a negative
rational seed and hence infinite binary support. The subsequent
structured-numerator consequence did not.

**(c) Weakest steps re-derived.**

1. At period-block endpoints, \(P_N\) is multiplied by
   \(q=3^k/2^p\). If \(q>1\), `DIV*` follows already from \(P_N\to\infty\).
   If \(q<1\), the carry contribution is a geometric sum of ratio \(q^{-1}\);
   multiplication by \(P_N\) leaves a bounded quantity. Equality is impossible
   because \(3^k\) is odd and \(2^p\) is even.
2. For a pure period, the cylinder equation after one block is
   \(2^p\nu=3^k\nu+C_p\), so
   \(\nu=-C_p/(3^k-2^p)\). Prepending \(L\) letters and substituting this
   tail value into
   \(2^Lx_L=3^{O_L}\nu+C_L\) gives exactly the displayed formula. Its
   numerator and denominator are positive before the leading minus sign.
3. Let \(E\) mean “parity word eventually periodic” and \(R\) mean
   “seed rational.” The proved implication \(E\Rightarrow R\) has the
   propositional countermodel \(E=\mathrm{false},R=\mathrm{true}\) against
   \(R\Rightarrow E\). The missing implication is not logic. More concretely,
   the pure period `1110` has \(3^3>2^4\), \(C_p=19\),
   \(D=11\), and \(\nu=-19/11\). It is simultaneously exact rational and,
   by part (3), has infinitely many nonzero binary digits. Thus the bare
   sentence that exact-rational tapes and “TIF tapes” are disjoint is also
   false as written. This example is not asserted to satisfy H1; adding
   `¬TIF*` to define a counterexample class would repair that narrower
   disjointness but not the open rational-converse assertion.

The primary Bernstein--Lagarias paper states the Periodicity Conjecture as
\(\Phi(\mathbb Q\cap\mathbb Z_2)=\mathbb Q\cap\mathbb Z_2\); it is a
conjecture, not a theorem. The frozen `phi_conjugacy_dictionary` context
identifies the same missing half.

**(d) Strongest failed attack.** I exhaustively tested all 2,046 period words
through \(p=10\), including all 411 expanding ones, and 999 prefixed expanding
cases through \(p=12\), comparing a raw 512-bit carry route with a single exact
rational evaluation. I also doubled nonminimal periods. No counterexample to
parts (1)--(3) appeared; every exact identity agreed. The successful attack is
instead on the stronger consequence, which the author harness never tests.

**(e) Dependency check.** The same live ledger read gives L601 tier 0. Parts
(1)--(2) are self-contained. Part (3) is stated with L601's digit criterion as
a named condition; independently, finite binary support in \(\mathbb Z_2\)
is exactly a finite sum of powers of two and hence a nonnegative integer, so
the criterion needs no tier-0 claim as a proof premise. On the alternative
reading that the page consumes L601 as a corpus theorem, (e) fails. The fatal
converse is not licensed by L601 at any tier. The reference to Lot A in the
last route-pricing sentence is downstream commentary, not a premise of parts
(1)--(3); if treated as load-bearing, it additionally fails because WELD does
not pass this batch. Verification order was Lot A then Lot B; there is no
citation cycle. Lot C is independent.

## Lot B — disjoint reproduction leg

**Author route.** The author samples six periods and 24 prefixes using a
closed formula and raw residues. **Verifier route.**
`memory/harness/lot_b/main.py` exhausts every word through period 10, advances
the raw infinite-word cylinder modulo \(2^{512}\), evaluates the rational
formula once through `Fraction`, checks nonminimal-period invariance, and
separately audits the implication's truth table. Exhaustive word generation
and propositional entailment testing cannot share the author's small-sample
selection bug, and the author has no consequence leg at all.

```sh
NODE_ROOT="$PWD/.fractal/main.collatz.research.verify_weld_wave"
python3 "$NODE_ROOT/memory/harness/lot_b/main.py"
```

The accepted output reports 3,045 exact cases, the \(-19/11\) example, and
three rejected mutations.

## Lot B — verdicts

- **Claim PERTIF package:** **refuted-as-stated**.
- **Surviving fragments:** Statement parts (1)--(3), TIF* on the
  eventually-periodic expanding class, and aperiodicity of every genuine
  TIF* counterexample.
- **Fallen fragment:** the exact-rational/L568 disjointness consequence and
  its rational-if-and-only-if premise.

## Lot C claim MINGAP — (a)–(e)

**(a) Restatement in the verifier's words.** Under the page's separable
prime-exponent encoding, Fence 1 and its valuation criterion rule out
prime-power branch moduli for a step-exact machine testing both counters.
Fence 2 locates a claimed modulus-axis open band between a decidable
modulus-1 class and a universal/undecidable modulus-396 boundary. Fence 3
proves, at fixed encoding stride \(Q\), branch presentation \(6Q\), and
all-configuration step exactness, that label sharing modulo \(Q\) is exactly
instruction-labelled bisimulation; the DEC target relation is closed by a
mod-\(Q\) invariant, and the displayed coupled-parameter minimum is
\(6b(P)\). The package also claims sharp failure one grade down, the
\(b(P)\ge6\) lower floor, \(b(U_2)=270\) and hence the numerical price
\(1620>396\), and an explicit modulus-3 finite-orbit witness.

**(b) Audit checklist, item by item.**

1. **"almost all" quietly upgraded to "all": no defect found in Fences 1
   or 3.** Their collisions and phase table quantify all configurations
   under the stated discipline.
2. **induction that presupposes termination: no defect found.** The
   five-class halting proof gives a sound recurrence certificate and a
   complete infinite-run case split rather than assuming a run ends.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.**
4. **circular use of a statement equivalent to Collatz: no direct circular
   proof.** Fence 2 correctly says an even-modulus decider would decide the
   exact-map reachability problem; it does not pretend to supply that decider.
5. **exceptional sets dropped from density arguments: not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage: no
   defect in Fence 3 or the five-class floor.** The general statements have
   analytic proofs. The finite two/three-state compiler sweep and bounded
   orbit screens are described as evidence, not carriers. The \(U_2\)
   quotient is itself a finite 278-state claim and was completely checked.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.**
9. **Model-class transport instead of entailment: refuted-as-stated at
   Fence 2's upper endpoint.** The page defines a GCF as a *total* map
   \(\mathbb Z_{>0}\to\mathbb Z_{>0}\) whose rule is integral and positive
   on every member of a residue class. The accessible cited descriptions of
   Kaščák's 396 object are a one-state linear operator algorithm computing a
   *partial* function: a branch can be terminal, and an output can be
   undefined when it is not a nonnegative integer. Universality of that
   broader OLOA model does not entail undecidability of the page's narrower
   total-positive `GCF(396)` class. No totalization preserving modulus 396
   and reachability is supplied. The page itself acknowledges the
   partial-function and halting-convention mismatch later, which saves the
   value 396 as a qualified comparison currency but not the sentence
   “\(m=396\) undecidable” in Fence 2.
10. **Uniformity over an infinite family asserted from finitely many
    instances: no defect in the proved arithmetic.** Fence 1's criterion and
    Fence 3's elimination are symbolic in \(m,Q,A,B\); finite sweeps are
    corroboration. No universality claim is made for the finite orbit witness.
11. **Consequence sentences are claim surfaces: refuted-as-stated at
    Fence 2.** The established facts “modulus 1 decidable” and
    “the exact map embeds in every even modulus” do not by themselves prove
    the advertised upper endpoint in the page's GCF model, nor an ontological
    “no decidable floor.” Read epistemically as “no presently known
    threshold,” the text is a literature-status statement, not a theorem
    derived by the displayed proof. There is also a literal arithmetic error
    in its modulus-1 proof: for \(a\ge2\) it writes
    \(g(n)-n=(a-1)(n-1)\). The correct identity is
    \[
       g(n)-n=(a-1)(n-1)+(a+b-1),
    \]
    whose final term is nonnegative by positivity. For the admissible map
    \(g(n)=2n\), \(n=2\), the two sides of the filed equality are \(2\) and
    \(1\). The decidability conclusion is repairable, but the printed equality
    is false.
12. **Sequence quantifiers carry inventory bounds in the claim text: no
    defect found.** The single-completion fence says all configurations; both
    orbit witnesses name their finite reachable inventory; the five-state
    proof ranges over exactly \(5^6\) control shapes and all starts.
13. **Reproducibility notes are claims: mathematical output reproduced; one
    prose mismatch found.** The frozen full author command finished in about
    two minutes and printed every section `PASS`, including 75,005 compatible
    compilers, 3,897 grade witnesses, and all decision-battery legs. The
    evidence index nevertheless says “no input files,” while the run reads
    `data/u2_machine.json`; this is a reproducibility-description error, not
    a mathematical refutation.
14. **Verdict words spelled in full: satisfied in this report.**
15. **Certified-bracket functions fail loudly: satisfied/not otherwise
    applicable.** The verifier's bounded five-state attack asserts failure on
    cap exhaustion and is expressly not a certificate of the unbounded
    theorem.
16. **A harness leg with no failing input is decoration: satisfied.** Four
    mutations are rejected, including a changed U2 target; the grade witness
    also fails at its named off-orbit configuration.

Fence 1 and Fence 1′ survived. Fence 3's bisimulation theorem, DEC mod-\(Q\)
closure, and the displayed minimum over the discipline's *coupled values*
\(m=6Q\) survived. The grade-sharp modulus-6 witness and the modulus-3
finite-orbit witness survived. The U2 table, published 278-state/112-DEC/
165-INC specialization, 270-class quotient, and arithmetic \(1620>396\)
survived as a qualified cross-format price comparison. The \(b(P)\ge6\)
five-class theorem survived both analytic reconstruction and counterexample
search. Fence 2's modulus-1 classification survives after the one-term repair
above, but the filed equality is false. Its 396 endpoint also did not survive
as a theorem about the page's total-positive GCF class because it crosses
model definitions without a bridge.

**(c) Weakest steps re-derived.**

1. For Fence 1′, set
   \(M_x=m/\gcd(m,QA^x)\). The four-point collision exists exactly when
   both \(A\) and \(B\) are units modulo some stabilized \(M_x\). Primes
   dividing \(A\) eventually leave \(M_x\); a prime dividing \(B\) remains
   precisely when it does not divide \(A\) and its valuation in \(m\)
   exceeds its valuation in \(Q\). This yields the stated criterion and
   forces two distinct branch primes when both counters are zero-tested.
2. If \(\ell_t-\ell_s=Qh\), overlap of product phases modulo 6 forces the
   exact slope table. Cross-type pairs have no compatible phase.
   `DECJZ(0)` pairs only when \(2\mid h\), so its nonzero-target difference
   \(Qh/2\) remains a multiple of \(Q\); `DECJZ(1)` similarly forces
   \(3\mid h\). Zero-target differences remain \(Qh\). Thus congruence
   modulo \(Q\) propagates to corresponding targets and is a bisimulation.
   Consequently \(Q\ge b(P)\); quotient labels attain equality. This proves
   the displayed minimum only over branch presentations constrained to
   \(6Q\).
3. For the \(b(P)\ge6\) floor, a five-class quotient has exactly one state
   of each observation. On an infinite run, if neither zero branch recurs,
   the eventual functional control cycle has nonnegative counter deltas and
   pumps. If exactly one recurs, repeated events at its unique DEC state
   have that counter zero and the other counter cannot strictly decrease
   forever, so a pair pumps. If both recur and no pump certificate appears,
   both INC states recur. HALT can be neither their target nor a zero
   target. If it is, say, DEC0's nonzero target, counter 0 can never be
   decremented without halting; recurrent zero events then force it to stay
   zero, contradicting recurrence of INC0. Thus an infinite uncertified run
   requires a HALT-free shape, which halts nowhere. Every other run halts or
   eventually supplies the decidable pump certificate.

The strongest semantic-scope probe used the two-state program
`INC(0)->HALT`, with \(b(P)=2\), encoding
\(E(s,x,y)=2(1+2^x3^y)+s\), and parity GCF
\[
g(n)=\begin{cases}2n-1,&n\text{ even},\\n,&n\text{ odd}.\end{cases}
\]
It is step-exact on every configuration and has least semantic modulus 2,
not 12. This refutes an *unrestricted* reading of “least GCF modulus
\(6b(P)\).” It does **not** refute the actual displayed set at lines
410--415, which explicitly minimizes only the already-coupled branch
presentations \(6Q\). The scope qualifier is therefore load-bearing.

For the literature specializations, Ivanov's primary thesis
(`tel-01272318`) explicitly calls \(U_2\) weakly universal and states 112
decrement plus 165 increment instructions, 278 states including the final
state. A fresh parser matched every Appendix row to the asset. Korec's
Definition 2.3(v) uses total recursive encoding/decoding around equality of
partial functions; quotienting by instruction-labelled bisimulation preserves
the run and singleton HALT class. By contrast, the pinned De Mol paper and
Lagarias bibliography describe Kaščák's object in the partial
Collatz-like/OLOA convention. The primary Kaščák chapter could not be read,
so no stronger specialization was assumed.

**(d) Strongest failed attack.** The semantic-modulus-2 example above was the
strongest attempted attack on Fence 3. It failed against the frozen theorem
because the displayed minimum is explicitly restricted to branch modulus
\(6Q\), although it demonstrates that the surrounding word “least” cannot be
read globally. Independently, a bounded attack exhausted all 11,529
HALT-containing five-state shapes and 20,337,156 starts with counters in
\([0,20]\), requiring a halt or pump certificate within 500 steps. It found
zero unresolved shapes. Neither failed attack repairs Fence 2's separate
model-class gap.

**(e) Dependency check.** Lot C consumes no corpus row as a load-bearing
premise. L19 (tier 1 in the live ledger) supplies setting only; L315 (tier 2)
is context only. The compiler, fences, quotient proof, and five-class theorem
are self-contained apart from published literature imports. Ivanov and Korec
were checked at primary source. The 396 specialization was checked against
De Mol and Lagarias, and that check is exactly where the total-GCF/OLOA
entailment gap appears. Lot C is independent of Lots A and B, so the batch has
no cycle.

## Lot C — disjoint reproduction leg

**Author route.** The author verifies the U2 quotient by global signature
refinement and greatest-fixed-point deletion, checks Fence 1′ by its own
brute-force grid, and uses its compiler/profile machinery for the grade
boundary. **Verifier route.** `memory/harness/lot_c/main.py` decides each of
the 38,503 unordered U2 state pairs by an independent forward search in the
synchronized pair graph, derives collisions through the reduced modulus
\(m/\gcd(m,QA^x)\), enumerates phase compatibility locally with exact
fractions, and directly simulates both witnesses. A separate parser
`memory/harness/lot_c/validate_u2_primary.py` reads the current primary
Appendix rather than an author capsule. Pairwise forward reachability cannot
share the partition-refinement/deletion bug class.

Primary rerun:

```sh
NODE_ROOT="$PWD/.fractal/main.collatz.research.verify_weld_wave"
python3 "$NODE_ROOT/memory/harness/lot_c/main.py"
python3 "$NODE_ROOT/memory/harness/lot_c/five_state_bounded_screen.py" \
  --max-counter 20 --cap 500
```

The optional primary-source parser and fetch command are preserved in
`memory/harness/README.md`. The accepted U2 JSON SHA-256 is
`349bf830b9d27b89800f1f9b680c0078c6d2a5ccdddca7b1b0cd301f015dada2`;
the accepted Ivanov PDF SHA-256 is
`8acd4c88d77a3439fa377bdfcf66d0394e29f4d7b2b2d4ffd16b0d1ac3bd69c0`.

## Lot C — verdicts

- **Claim MINGAP package:** **refuted-as-stated**.
- **Surviving fragments:** Fence 1/Fence 1′; Fence 3 within the fixed
  \(m=6Q\), all-configuration discipline; its DEC invariant and
  bisimulation closure; both grade witnesses; \(b(P)\ge6\);
  \(b(U_2)=270\); and the qualified numerical comparison \(1620>396\).
- **Fallen or unproved fragment:** Fence 2's use of Kaščák's partial OLOA
  result as an undecidable endpoint for the page's total-positive
  `GCF(396)` class, and therefore the no-floor/open-band theorem in that
  exact model; its displayed modulus-1 equality is also false as written.
  Adding \(a+b-1\) repairs the latter. A model-preserving totalization at
  modulus 396 would repair the former.

## Attacks that failed

- No arithmetic counterexample was found to WELD Lemmas 0--1, clauses
  (a)--(d), the coherence identity, or the \((19,12)\) measurement.
- No counterexample was found to PERTIF parts (1)--(3), through all periods
  of length at most 10 and 999 independent prefixed cases at 512 bits.
- No error was found in MINGAP Fence 1′ on 92,340 verifier tuples, in the
  six-phase/DEC invariant, in either orbit witness, in the U2 transcription
  or quotient, or in the analytic five-class argument.
- The modulus-2 two-state compiler refutes only an unqualified semantic
  reading of \(6b(P)\), not the pinned display's coupled-\(6Q\) minimum.
- The bounded five-state search is evidence only; it was not promoted into
  an unbounded proof.
- The author reference commands for all three lots ran from freshly archived
  bytes and printed green. Their agreement did not override the unwatched
  consequence and model-class claim surfaces.

## Verdict summary

| Lot | Claim | Candidate verdict | Decisive finding |
|---|---|---|---|
| A | WELD | **refuted-as-stated** | Clauses (e)--(f) omit fixed noncanonical prefix rules; clause (g)'s proof uses a false sequence dichotomy; bijection/equidistribution do not prove “zero yield.” |
| B | PERTIF | **refuted-as-stated** | Parts (1)--(3) survive, but the structured-numerator consequence assumes the open rational-seed converse and literally overstates disjointness. |
| C | MINGAP | **refuted-as-stated** | Fence 2 has a false modulus-1 equality and imports the 396 endpoint from a partial OLOA model without a bridge to the page's total-positive GCF class; all other targeted fences and finite prices survived the attacks stated above. |

Batch order was WELD, then PERTIF, then MINGAP. All verdict words are written
in full. No tier assertion is made.
