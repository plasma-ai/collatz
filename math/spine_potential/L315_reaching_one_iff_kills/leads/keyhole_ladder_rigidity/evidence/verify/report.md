---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/evidence/verify/report
title: "Verification report: keyhole ladder rigidity"
desc: |
  The rigidity steward's report of record, adopted whole: docket
  components C1-C8 over this lead at the frozen pin -- C1, C2, C3, C5,
  C6, C8 refutation-failed; C4 and C7 refuted-as-stated (both
  adjudicated and repaired by the owning lane, with the repairs
  visible on the lead card). Component verdicts only; no tier
  assertion.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-08-05T21:00:58Z
---

# Verification report: keyhole ladder rigidity

Outcome: two docket components are **refuted-as-stated** and six are
**refutation-failed**.  C4's coordinate theorem survives, but its closing
claim that translation ambiguity is fatal because “Collatz-truth is not
invariant” has no proof or witness and does not follow from noninjectivity.
C7's mathematical optimum survives, but its frozen evidence coverage is false
as stated: the sharp driver's alleged whole-spine \(L^{**}\) omits five rungs
of the same package's pinned `SPINE`, and the advertised main entry point
does not invoke that driver.

## Header block

- **Verify vehicle:** `main.collatz.port.verify_rigidity`.
- **Branch:** `main.collatz.port.verify_rigidity`.
- **Commissioning parent:** `main.collatz.port`.
- **Frozen branch and pin:** `main.collatz.port`,
  `a765a146c9ce460af63d4f3568339b40999d2188`.
- **Map convention:** \(T(x)=(3x+1)/2\) for odd \(x\), and \(T(x)=x/2\)
  for even \(x\).
- **Frozen claim page read in full:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/_index.md`.
- **Frozen code tree read and run:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/evidence/`,
  specifically `_index.md`, `main.py`, `question3_impossibility.py`,
  `question3_sharp.py`, and `mutation_audit.py`.
- **Frozen sibling surface read:** sections “Candidate theorem: the corrected
  information hierarchy” through “Twin clause, corrected by reading type and
  gcd stratum”, plus “Classical-contact and dependencies” and “How to verify”,
  in
  `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_information_ledger/_index.md`.
- **Frozen sibling code tree read and run:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_information_ledger/evidence/`,
  specifically `_index.md`, `main.py`, `tif_witness.py`,
  `mutation_audit.py`, and `tif_witness_mutations.py`.
- **Live dependency surface:** `math/lemmas.md` from committed parent branch
  `main.collatz.port`, read by
  `git show main.collatz.port:math/lemmas.md` at verdict filing.
- **Method surfaces read:** `README.md`, `wiki/anatomy.md`,
  `helm/orders.md`, `wiki/nodes/verify.md`,
  `wiki/approach_vetting.md`, and the verifier/evidence rules in
  `wiki/nodes/node_authoring.md`.
- **Independent runnable evidence:** adopted whole beside this report --
  `main.py` is the vehicle's `run_all.py` byte-unchanged apart from its
  filename, with the eight legs and `common.py` beside it; the vehicle's
  original home and transcripts remain with its committed seed tree in
  branch history.  Exact rerun, from this directory:

  ```sh
  python3 main.py
  ```

  The final run printed eight passing ordinary legs, including both killing
  exhibits, and eight nonzero negative controls.  All mathematical decisions
  use Python integers or `fractions.Fraction`; each subprocess is bounded at
  300 seconds.

The structurally disjoint reproduction leg is
`leg_fiber_interval.py`.  The author's route enumerated seeds at fixed
moduli and bucketed residue tuples.  The independent route solves
\(h=\lfloor DR/2^A\rfloor\) from
\(r\equiv-2^Ah\pmod D\), then obtains the whole fiber from two ceiling
divisions.  It inventories \(A=11\), absent from the author's fixed exhaustive
moduli, and probes 149-bit endpoints.  Seed-scan truncation, bucketing,
wraparound, and enumeration-range errors cannot be shared with this
interval/lattice derivation.

## Independence

1. **Committed-clean / no merge:** PREPARE's command output showed no modified
   tracked file or conflict, no `MERGE_HEAD`, and no result from
   `git log --merges main.collatz.port..HEAD`; the only untracked surface was
   this verifier's seed directory.
2. **Merge-base:** both `git rev-parse HEAD` and
   `git merge-base HEAD main.collatz.port` printed
   `a765a146c9ce460af63d4f3568339b40999d2188`, the first-iteration base.
3. **Pin resolution:** `git cat-file -t
   a765a146c9ce460af63d4f3568339b40999d2188` printed `commit`.
4. **Archive-only artifact read:** the two named lead directories were
   extracted with `git archive <pin> <paths> | tar -xf ...`; no author working
   tree, author plan, author memory, or motivating narrative was read.
5. **Subscriptions:** two auto-wired parent subscriptions (`public` and
   `outbox`) were removed before any consumption.  The first-plan check and
   the execute recheck both printed only the subscription-table header.
6. **Inbox arrivals:** none.  `fractal radio messages --all --json` printed
   `[]`; no inbox body was opened and there are no arrival UUIDs to list.
7. **Exclusion ruling:** `helm/chart.md` and `helm/ledger.md` were deliberately
   not read because the verify charter's more specific exclusion forbids route
   narrative beyond the frozen artifact.  No sibling lead beyond the one
   expressly docketed was read.
8. **Live ledger:** the only live corpus content read was the parent branch's
   committed `math/lemmas.md`.  Its captured SHA-256 was
   `569b604859227ee8a521e170ee6a5bfe0ae956d81b4e96f4dc6c30e572f79969`.

## C1 (a) restatement

For each admissible rung, \(D=|2^A-3^K|\) is an odd integer with
\(1<D<2^A\).  Multiplication by \(D\) permutes
\(\mathbb Z/2^A\), so a seed residue \(R\) corresponds bijectively to the
canonical numerator \(\widehat X=[DR]_{2^A}\).  If
\(2^A=QD+S\), \(0\le S<D\), then
\(\widehat X=r+iD\) uniquely with \(r=\widehat X\bmod D\) and
\(0\le i<Q+[r<S]\).  The all-threshold state at one offset recovers the
integer \([-\widehat X2^{-t}]_D\), hence exactly \(r\), while the lift index
\(i\) is the missing coordinate.

## C1 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found; all quantifiers here
  follow from finite division and unit multiplication.
- **induction that presupposes termination:** not-applicable.
- **probabilistic or averaging heuristics presented as proofs:** not found;
  fixed-seed random cases are corroboration only.
- **circular use of a statement equivalent to Collatz:** not-applicable.
- **exceptional sets dropped from density arguments:** not-applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found; the claim is explicitly on \(\mathbb Z_2\).
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found; the universal dictionary is algebraic.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found; uniformity comes from Euclidean division.
- **Consequence sentences are claim surfaces:** passed for the “exact
  information content” sentence after independently inverting the state.
- **Sequence quantifiers carry inventory bounds in the claim text:**
  not-applicable.
- **Reproducibility notes are claims:** the dictionary portion of the author
  rerun reproduced.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable; no certified
  numerical bracket is used.
- **A harness leg with no failing input is decoration:** passed;
  `leg_dictionary.py --negative-control` changes the \(r<S\) boundary and
  exits nonzero.

## C1 (c) weakest steps

1. The lift count is \(Q+1\) precisely for \(r<S\): the largest allowed index
   is \(Q\) exactly when \(r+QD< QD+S=2^A\).
2. Because \(D\) is odd, \(D^{-1}\pmod{2^A}\) exists, making
   \(R\leftrightarrow\widehat X\) a bijection.
3. A complete threshold vector determines an integer \(y\in[0,D)\) by its
   first true comparison; multiplication by \(-2^t\) then recovers \(r\).

## C1 (d) strongest attack

I attacked both strict boundaries \(r=S\) and \(\widehat X=2^A-1\), and used
160 deterministic seeds with 64–1024-bit moduli.  The deliberately non-strict
lift-count mutation fails at \(r=S\).  No dictionary counterexample survived.

## C1 (e) dependency check

No claim theorem is consumed.  The map convention is definitional; L315 is
only the ladder home.  C1 passes the live-ledger dependency check.

## C2 (a) restatement

At one rung, fixing residue \(r\) fixes the canonical numerators to
\(r+iD\), \(0\le i<\ell\).  Applying \(D^{-1}\pmod{2^A}\) turns adjacent
lifts into adjacent seed residues.  Relative to a seed with lift index \(i\),
its fiber is therefore the consecutive translate interval
\(-i\le\delta\le\ell-1-i\).

## C2 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found; endpoint inequalities
  are exact.
- **induction that presupposes termination:** not-applicable.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** not-applicable.
- **exceptional sets dropped from density arguments:** not-applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found; the lemma remains a residue-class statement.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found; the interval is symbolically solved.
- **Consequence sentences are claim surfaces:** the “run of translates”
  consequence was attacked independently and survived.
- **Sequence quantifiers carry inventory bounds in the claim text:**
  not-applicable.
- **Reproducibility notes are claims:** the advertised single-rung and ladder
  fiber checks reproduced.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable.
- **A harness leg with no failing input is decoration:** passed;
  `leg_fiber_interval.py --negative-control` adds one to an upper endpoint and
  breaks the exact interval partition.

## C2 (c) weakest steps

1. The canonical lift list has neither omission nor duplication because
   \(0\le r<D\) and the upper fence is \(r+iD<2^A\).
2. If \(\widehat X'= \widehat X+\delta D\) as ordinary representatives, then
   \(R'=R+\delta\pmod{2^A}\).
3. The independent reconstruction uses
   \(h=\lfloor DR/2^A\rfloor\) and
   \(r\equiv-2^Ah\pmod D\); this produces the same endpoints without using
   the author's lift enumeration.

## C2 (d) strongest attack

The disjoint interval/lattice leg reconstructed complete fiber inventories,
including all \(2045\) fibers at the unused modulus \(2^{11}\), and checked
endpoint exclusion and total partition size.  A 149-bit endpoint probe
exercised the same derivation without scanning.  No wraparound or off-by-one
counterexample survived.

## C2 (e) dependency check

This is elementary modular arithmetic and consumes no ledger theorem.  C2
passes.

## C3 (a) restatement

Suppose each consecutive pair satisfies
\(\ell_j+\ell_{j+1}-2<2^{A_j}\).  Equal readings give per-rung translation
representatives \(m_j\).  Consecutive representatives are congruent modulo
\(2^{A_j}\), while their difference has absolute value strictly smaller than
that modulus, so all \(m_j\) equal one integer \(\Delta\).  Intersecting the
per-rung intervals gives the displayed bounds.  If \(A_j\to\infty\), divisibility
of \(\nu'-\nu-\Delta\) by every \(2^{A_j}\) makes it zero in \(\mathbb Z_2\).
The intersection contains at most the smallest lift count, hence at most
\(\min_j\lceil2^{A_j}/D_j\rceil\) seeds.

## C3 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found in Theorem 2.
- **induction that presupposes termination:** not-applicable; chaining is
  equality propagation on an ordered ladder.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** not-applicable.
- **exceptional sets dropped from density arguments:** not-applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found; equality is asserted in \(\mathbb Z_2\), not transported to
  positive integers.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found in the theorem proof.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found in the conditional theorem.  The separate prose assertion that
  (LC) is asymptotically automatic from a “classical convergent inequality”
  needs a denominator-growth citation; it is not used by the docket theorem
  or this verdict.
- **Consequence sentences are claim surfaces:** the exact-\(\Delta\) and size
  consequences survived; the asymptotic aside is not relied on.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed;
  finite \(J\) and the infinite \(A_j\to\infty\) case are separated.
- **Reproducibility notes are claims:** the pinned finite-spine LC and deep
  probe reproduced.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable.
- **A harness leg with no failing input is decoration:** passed;
  `leg_chaining.py --negative-control` replaces a maximum by a minimum and
  admits a false translate.

## C3 (c) weakest steps

1. The strict inequality is essential: a nonzero multiple of \(2^{A_j}\)
   cannot have absolute value below \(2^{A_j}\).
2. A strictly increasing integer sequence \(A_j\) is unbounded, so the
   infinite upgrade has the required cofinal powers of two.
3. If the intersection is \([-a,b]\), its size \(a+b+1\) is at most
   \(\ell_{j_0}\) for every selected rung \(j_0\), by evaluating both minima
   at that rung.

## C3 (d) strongest attack

I attacked slow growth of \(A_j\), extreme lift-count mixes, both interval
boundaries, and the deep list through \((149,94)\).  Slow growth is harmless:
unboundedness, not a rate, is all the exact 2-adic step uses.  The independent
leg verified 240 deterministic deep cases and one step outside each interval.
The main theorem survived.

The card's optional asymptotic sentence is less secure: continued-fraction
error bounds express \(2^A/D\) using a later denominator but do not by
themselves bound that denominator relative to \(2^A\).  A linear-forms or
irrationality-measure citation would repair that explanatory sentence.  It is
not a premise of Theorem 2 or of the pinned finite application.

## C3 (e) dependency check

Theorem 2 consumes no external claim.  L261 supplies contextual rung names, but
every conductor and every finite LC inequality used here is recomputed exactly;
L315 is context only.  C3 passes.

## C4 (a) restatement

Under an infinite (LC) ladder, the residue family leaves only the common
integer translate \(\Delta\).  At any rung, equal residue gives
\(\Delta=i'_{j_0}-i_{j_0}\), so supplying one canonical lift index forces
\(\Delta=0\) and recovers the seed.  The card then goes further: it says the
remaining translation ambiguity on the bare pinned transport spine is fatal to
a bare `Collatz ⟺ keyhole` iff because “Collatz-truth is not invariant” under
that translation, while correctly limiting the claimed defect to that ladder.

## C4 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found in the one-index
  corollary.
- **induction that presupposes termination:** not-applicable.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** **triggered in the
  closing paragraph**: asserting noninvariance of reach-one truth would require
  a differing-truth seed pair and is not supplied by coordinate noninjectivity.
- **exceptional sets dropped from density arguments:** not-applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  **triggered in the closing inference**: a \(\mathbb Z_2\) coordinate defect
  is promoted to a conclusion about Collatz truth on positive integers without
  an entailment.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found.
- **Consequence sentences are claim surfaces:** **failed** at “Collatz-truth is
  not invariant”; this sentence is independently auditable and unsupported.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed in
  the coordinate corollary.
- **Reproducibility notes are claims:** the coordinate and one-index tests
  reproduced, but they do not test the closing Collatz sentence.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable.
- **A harness leg with no failing input is decoration:** passed;
  `leg_chaining.py` has an interval mutation and a separate exact logical
  countermodel to the closing inference.

## C4 (c) weakest steps

1. The one-index step is sound: within a fixed residue fiber the lift-index
   difference equals the common translate.
2. Noninjectivity of a coordinate says only that distinct seeds share a
   reading.  A predicate can still be constant on every fiber.
3. To conclude ill-posedness for reach-one truth, the card must exhibit or
   prove a same-reading pair with different truth values.  It does neither.

## C4 (d) strongest attack

`leg_chaining.py` first confirms the coordinate theorem on 240 deep cases and
then gives an exact countermodel to the load-bearing inference: a noninjective
map \(f(1)=f(2)\) and a constant predicate \(P(1)=P(2)=\mathrm{true}\).
More concretely, the pinned zero fiber is exactly
\(\{0,1,\ldots,6\}\), and every member in the positive Collatz domain,
\(1,\ldots,6\), reaches \(1\).  This does not prove truth is invariant on
every fiber; it proves that the card's displayed ambiguity is not a witness and
that noninjectivity alone cannot establish the asserted noninvariance.

If “Collatz-truth” means the reach-one predicate, proving the missing sentence
would require information at least as strong as a Collatz counterexample.  If
it instead means exact tape identity, the card must say that; tape identity and
reach-one truth are different predicates.  The sentence therefore fails as
written even though the ladder-specific repair paragraph and one-index
faithfulness are correct.

## C4 (e) dependency check

The coordinate corollary has no dependency failure.  L315 does not supply the
missing noninvariance premise; it states the global equivalence to three kills.
Thus the failure is internal, not repaired by any live tiered row.

## C5 (a) restatement

For a fixed residue, the seed representatives form \(\ell\) consecutive
integers.  If \(2^s\ge\ell\), such a run meets at most two blocks of length
\(2^s\), so the high-bit window \([s,A)\) has at most two values.  It has one
value exactly when the starting low \(s\) bits plus \(\ell-1\) remain strictly
below \(2^s\); equality is the one-carry boundary.

## C5 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found; every residue is
  covered.
- **induction that presupposes termination:** not-applicable.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** not-applicable.
- **exceptional sets dropped from density arguments:** not found; exceptional
  residue counts are explicit.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not-applicable.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found; the two-value theorem is an interval proof.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found in Proposition 4.
- **Consequence sentences are claim surfaces:** the stated threshold counts
  and “one carry” consequence reproduced exactly.
- **Sequence quantifiers carry inventory bounds in the claim text:**
  not-applicable.
- **Reproducibility notes are claims:** all six listed counts reproduced.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable; exact integers
  are used.
- **A harness leg with no failing input is decoration:** passed;
  `leg_carry_defect.py --negative-control` changes `<` to `<=` and dies at the
  equality boundary.

## C5 (c) weakest steps

1. The run may wrap modulo \(2^A\), but \(2^A\) itself is a block boundary, so
   the same low-bit carry test detects that wrap.
2. A run of length at most \(2^s\) cannot cross two distinct block boundaries.
3. Taking \(s=\lceil\log_2(2^A/D)\rceil\) is legal because the integer
   \(2^s\) is at least \(\lceil2^A/D\rceil\), hence at least every \(\ell_r\).

## C5 (d) strongest attack

The independent endpoint solver checked every residue at \((8,5)\) and
\((19,12)\), both sides of the exact equality boundary, all six published
counts \(7,3,1,4040,2020,1010\), and 105 149-bit residues.  No third window
value or threshold error survived.

## C5 (e) dependency check

Proposition 4 depends only on C2's rederived interval structure, verified
earlier in this batch, with no citation cycle and no outside theorem.  C5
passes after C2.

## C6 (a) restatement

At every admissible rung,
\(\widehat X(0)=0\) and \(\widehat X(1)=D\), so both residues modulo \(D\)
are zero.  Thus \(0\) and \(1\) collide on every finite or infinite ladder.
Because \(D<2^A\), \(\lceil2^A/D\rceil\ge2\).  Conversely, for every
\(A\ge3\), choosing the largest \(K\) with \(3^K<2^{A-1}\) gives
\(2^{A-1}<2^A-3^K<2^A\), a tight admissible rung attaining the floor two.

## C6 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found; the \(0,1\)
  identities are rungwise universal.
- **induction that presupposes termination:** not-applicable.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** not-applicable.
- **exceptional sets dropped from density arguments:** not-applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found; finite sweeps are labelled corroboration.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found; the every-scale construction is symbolic.
- **Consequence sentences are claim surfaces:** the injectivity impossibility
  and lower-bound consequences follow directly.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed;
  every admissible ladder is explicitly quantified.
- **Reproducibility notes are claims:** the 189-rung check and small zero fiber
  reproduced.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable.
- **A harness leg with no failing input is decoration:** passed;
  `leg_impossibility.py --negative-control` corrupts
  \(\widehat X(1)=D\) and exits nonzero.

## C6 (c) weakest steps

1. The strict upper admissibility fence makes \(D\), rather than \(D-2^A\),
   the canonical representative of \(D\).
2. \(D\) is odd and \(D>1\), so it never divides \(2^A\); the ceiling ratio is
   strictly above one.
3. The every-height tight construction uses \(A\ge3\) exactly to ensure an
   available power \(3^1<2^{A-1}\).

## C6 (d) strongest attack

I attacked the admissibility fences and the ceiling boundary at 131 heights
through \(A=2048\), using the exact largest-power construction.  The symbolic
identities leave no ladder choice capable of separating \(0\) and \(1\).  No
counterexample survived.

## C6 (e) dependency check

No ledger theorem is consumed.  C6 passes.

## C7 (a) restatement

For a tight rung, adjacent seeds collide exactly when
\(\widehat X(\nu)<2^A-D\).  Infinitely many \((A,1)\) rungs reduce any
adjacent collision to
\(\nu\in\{0,-1/3,-2/3\}\); the rung \((4,3)\) removes the two fractional
possibilities, leaving only \(\{0,1\}\).  Hence \(L^*\) is injective after
removing \(0\), and an \(L^{**}\) containing the pinned transport rungs plus
the same decisive tight rungs has the same sole collision.  The frozen
evidence additionally claims its finite \(L^{**}\) contains the whole pinned
transport spine and that the advertised main rerun covers the sharp optimum.

## C7 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found in the symbolic
  candidate elimination.
- **induction that presupposes termination:** not-applicable.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** not-applicable.
- **exceptional sets dropped from density arguments:** not found; all three
  exceptional candidates are named and two are explicitly removed.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found in the injectivity conclusion, whose positive-domain restriction is
  explicit.
- **finite verification (~2^71) cited as more than base-case coverage:**
  **triggered in the evidence coverage prose**: a \(2^{21}\) object missing
  five pinned rungs is called a certificate for the whole-spine \(L^{**}\).
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not-applicable.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  the theorem proof survives, but the evidence description overstates what its
  finite object contains.
- **Consequence sentences are claim surfaces:** the mathematical sole-fiber
  consequence survived; the evidence consequence “contains the whole pinned
  transport spine” failed.
- **Sequence quantifiers carry inventory bounds in the claim text:** the
  infinite \(L^*\) proof is fenced; the finite evidence inventory is
  misidentified.
- **Reproducibility notes are claims:** **failed**.  The exact rerun lists only
  `python3 evidence/main.py`, which never calls `question3_sharp.py`, and the
  sharp driver's whole-spine claim is false against `main.py`'s `SPINE`.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable.
- **A harness leg with no failing input is decoration:** passed;
  `leg_evidence_coverage.py` re-archives and AST-parses the pin, and its
  negative control falsely demands full coverage and exits nonzero.

## C7 (c) weakest steps

1. At the wrap boundary \(\widehat X=2^A-D\), the residue changes by
   \(-2^A\equiv-S\not\equiv0\pmod D\), so the criterion is strictly `<`.
2. Compatibility of the tiny residues \(t_A\in\{0,1,2\}\) across unbounded
   \(A\) makes a single exact \(t\), giving the three fractional candidates.
3. The mathematical \(L^{**}\) existence can be made explicit by appending
   all \((A,1)\), \(A\ge150\), after the finite pinned spine.  The frozen
   driver's seven-rung sample is not that object.

## C7 (d) strongest attack

The symbolic exact-Fraction leg tested the translate boundary at five rungs,
415 boundary/random cases, and the three \(2\)-adic exceptional pairs through
modulus \(2^{257}\).  It confirmed that \((4,3)\) kills exactly the two
fractional pairs.  The mathematical optimum survived.

The killing exhibit is `leg_evidence_coverage.py`.  From archived
committed bytes it parses:

- `main.py`'s nondegenerate pinned spine:
  \((5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)\);
- `question3_sharp.py`'s alleged whole-spine `both` list, which contains only
  the first three of those.

The omitted rungs are exactly
\((27,17),(46,29),(65,41),(84,53),(149,94)\).
The same AST audit confirms `main.py` neither imports nor calls the sharp
driver, while both the lead card and evidence card advertise
`python3 evidence/main.py` as the exact rerun.  These are concrete,
reproducible statement failures, not a complaint about proof style.

## C7 (e) dependency check

The translate theorem is self-contained.  L261's certified data are not needed
for the sharp construction; the finite rung values are recomputed.  The C7
failure is internal evidence fidelity, not a dependency-tier failure.

## C8 (a) restatement

The corrected information hierarchy is:

1. parity prefixes and residues modulo \(2^A\) are bijective;
2. bare doubling labels have exact gcd-stratum counts, while positioned labels
   recover only \(\widehat X\bmod D\);
3. a lift index recovers the canonical numerator, and an unbounded coherent
   canonical family recovers the tape;
4. no finite-prefix reading can decide tape termination.

The last statement is sharpened inside TIF*'s hypothesis class.  Given any
prefix \(\pi\), append runs \(1^{j+2}\) separated by one or two zeros.  At
stage \(j\), choose the optional second zero to disagree with the parity word
of \(j-1\) if it has not already disagreed.  This computably excludes every
nonnegative integer.  The increasing runs with sparse separators make DIV*
hold and make all sufficiently late pd times deep, so H1 holds.  Thus every
cylinder contains a computable DIV*\(\wedge\)H1 word whose 2-adic seed is not a
nonnegative integer, alongside the ordinary integer realizing the prefix.

## C8 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** not found; every cylinder is
  handled by one construction.
- **induction that presupposes termination:** not found; the diagonal word is
  generated stage by stage, and no Collatz termination is assumed.
- **probabilistic or averaging heuristics presented as proofs:** not found.
- **circular use of a statement equivalent to Collatz:** not found; the
  construction proves one witness is outside \(\mathbb Z_{\ge0}\) directly and
  does not invoke TIF*.
- **exceptional sets dropped from density arguments:** not found; prefix
  positions are fenced as finite exceptions in H1 and DIV*.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found; diagonal exclusion is exactly what proves the 2-adic word is not
  an integer seed.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found; finite cylinder sweeps are labelled evidence, while universality is
  proved.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not found; DIV* is checked by an exact lower bound on \(P_N\), and
  H1 by exact suffix scores.
- **Model-class transport instead of entailment:** not-applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found; the proof supplies bounds uniform in the prescribed prefix after
  a prefix-dependent finite fence.
- **Consequence sentences are claim surfaces:** the every-finite-reading-fiber
  consequence follows by applying the every-cylinder witness to each nonempty
  prefix fiber.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed;
  stages target the explicit inventory \(\mathbb Z_{\ge0}\), one integer per
  stage.
- **Reproducibility notes are claims:** all 13 main checks, all 9 witness
  checks, and both mutation batteries reproduced.
- **Verdict words spelled in full:** compliant in this report.
- **Certified-bracket functions fail loudly:** not-applicable; no capped
  enclosure is returned.
- **A harness leg with no failing input is decoration:** passed;
  `leg_tif_witness.py --negative-control` changes the odd inverse branch and
  fails the exhaustive \(A=8\) bijection.

The neighbouring dedupe-before-testing discipline is not applicable: no orbit
ensemble significance test occurs.  The evidence-tests-its-own-clauses
discipline was separately applied: the witness and hierarchy mutations all
died, and the independent backward-prefix route supplies a non-author
derivation.

## C8 (c) weakest steps

1. The word excludes every \(n\ge0\): stage \(n+1\) either records an existing
   disagreement or controls the next separator letter to create one.
2. Run-start scores \(3(j+2)-2a_j\) strictly decrease by
   \(2(j+2)+2z_j-3>0\).  A pd tail position of depth \(d\) must dominate the
   next run start, giving \(5d\ge3j+9-2z_j\), hence late pd depths tend to
   infinity.
3. After the first block, each complete block multiplies
   \(P=3^O/2^N\) by at least \(81/64>1\), with later factors increasing.
   Thus \(P_N(1+S_N)\to\infty\), since \(S_N\ge0\).

## C8 (d) strongest attack

I reimplemented the cylinder inverse backwards through the even/odd branches,
rather than using the author's forward \(C_A\) recurrence.  The independent
leg exhaustively recovered all 256 length-eight prefixes, built four
prescribed-prefix witnesses for 90 stages, checked every diagonal certificate,
direct suffix maxima with a proved future bound, the H1 depth inequality, exact
Fraction DIV* growth, the lift collision, and the gcd-stratum twin boundary.
No counterexample survived.

The most dangerous point was the diagonal branch: an arbitrary finite sample
could pass by pre-existing disagreements without exercising the controlled
letter.  The author's witness mutation battery forces that branch and killed
the agree-instead-of-disagree mutation; the independent proof does not rely on
its frequency, only on the exhaustive two-case rule.

## C8 (e) dependency check

Live rows at filing time are: L261 proved/tier 2; L315 proved/tier 2; L568
proved/tier 0; L601 proved/tier 0; L527 open.

- L315 is north-star context only.
- L261's finite rung data are recomputed in exact integers.
- L568 supplies vocabulary only; its zero-run recurrence is rederived.
- L601 supplies the names DIV*, H1, and TIF*.  The witness does **not** consume
  L601's equivalence theorem: it proves DIV*, proves H1 from the displayed pd
  definition, and proves nonintegrality by diagonal exclusion.

Under this verified definitional reading, no tier-0 result is load-bearing and
C8 passes.  Under the conservative dual reading that merely calling the pair
“TIF*-class” consumes L601's theorem rather than its well-defined
definitions, L601's current tier 0 would fail part (e) and the commissioner
must withhold acceptance pending L601.  The argument itself establishes the
needed properties without that theorem, so the first reading is the one
supported by the frozen page.

## Verdicts

- **C1 — refutation-failed.**
- **C2 — refutation-failed.**
- **C3 — refutation-failed.**
- **C4 — refuted-as-stated.**  The one-index coordinate corollary survives;
  the closing Collatz-noninvariance/ill-posedness inference is unproved and
  does not follow from coordinate noninjectivity.
- **C5 — refutation-failed.**
- **C6 — refutation-failed.**
- **C7 — refuted-as-stated.**  The mathematical sharp optimum survives; the
  frozen whole-spine coverage and advertised main-entry reproducibility claims
  are false.
- **C8 — refutation-failed** under the verified definitional dependency
  reading; the explicit L601 dual reading is filed in C8(e).
