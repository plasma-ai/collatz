---
name: theory/g1_tower/L611_ess_uniform_count_import_row
desc: |
  L611 (the ESS/Evertse-Győry uniform-count import row): the
  coefficient-uniform bound for nondegenerate solutions of a linear
  equation in a finite-rank multiplicative group, with the exact
  exp((6n)^(3n)(r+1)) constant, carded library sources, a
  primary-source transcription, and the bridge-count specialization
  constants. Imported as published; no height or location bound.
  Map: none.
tags: []
sources:
  - "J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Annals of Mathematics 155 (2002), 807-836, Theorem 1.1; carded on the library card evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group"
  - "J.-H. Evertse, K. Gyory, On the numbers of solutions of weighted unit equations, Compositio Mathematica 66 (1988), 329-354, Theorem 1 for G^n with G a finitely generated subgroup of F^*; carded on the library card evertse_gyory_1988_weighted_unit_equations"
  - "J.-H. Evertse, Linear equations with unknowns from a multiplicative group whose solutions lie in a small number of subspaces, arXiv:math/0312235v1, p. 2; self-citation carrier carded on the library card evertse_2004_multiplicative_group_subspaces"
id: L611
statement: |
  THE ESS/E-G UNIFORM-COUNT IMPORT. Let `K` be an algebraically closed
  field of characteristic zero, let `n >= 1`, let
  `Gamma <= (K^*)^n` have finite rank `r`, and fix nonzero coefficients
  `a_1, ..., a_n in K^*`. A solution `x in Gamma` of

      a_1 x_1 + ... + a_n x_n = 1

  is nondegenerate when every nonempty left-hand subsum is nonzero.
  Evertse-Schlickewei-Schmidt (Annals 155 (2002), Theorem 1.1) gives,
  uniformly in the coefficients,

      # {nondegenerate solutions in Gamma}
        <= A(n,r) := exp((6n)^(3n) * (r+1)).

  Separately, let `F` be a finitely generated extension of `Q`, let
  `G <= F^*` be finitely generated, and take nonzero coefficients
  `alpha_1, ..., alpha_n in F^*`. Evertse-Gyory (Compositio 66 (1988),
  Theorem 1) bounds the nondegenerate solutions in `G^n` of the weighted
  unit equation by `C_1(n,G)`, uniformly in the coefficients; this
  qualitative precursor is not explicit for general `n > 2`. For the
  endpoint-only `W`-hop bridge consumer, the ESS parameters
  `n = r = 2W+1` therefore give

      B_W := exp((6(2W+1))^(3(2W+1)) * (2W+2));

  in particular `B_1 = exp(4*18^9)`. These are solution-count bounds
  only: neither theorem bounds coordinate heights, the last solution,
  an onset index, or the location of any exceptional solution.
  [map: none consumed -- pure Diophantine import row]
status: proved
tier: 1
depends_on: []
created: 2026-07-30T07:20:00Z
updated: 2026-12-06T04:25:41Z
---

# theory/g1_tower/L611_ess_uniform_count_import_row

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L611_ess_uniform_count_import_row/evidence/_index|evidence/]]: Runnable checks for the ESS/E-G import row: exact count-constant
instantiations, normalized real-hop instances, nondegeneracy scans,
and planted wrong-sign/rank controls.

***

## Primary transcription and seam audit

The copy read was the authors' preprint of the Annals paper, paginated 1–33
and carrying no journal pagination, carded with its provenance line on
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|its library card]]. On its page 2 (PDF page 2), Theorem 1.1 reads:

> “Suppose Γ has finite rank r. Then the number A(a₁,…,aₙ;Γ) of
> non-degenerate solutions x∈Γ of equation (1.1) satisfies the estimate”

\[
A(a_1,\ldots,a_n;\Gamma)
\le A(n,r)=\exp((6n)^{3n}(r+1)).
\]

The definitions immediately preceding the theorem give exactly the field,
group, equation, and nondegeneracy convention in the statement above.
The paragraph immediately following it says that the bound depends only
on \(n\) and \(r\), so coefficient-uniformity is source-literal.  The
Evertse 2004 self-citation carrier gives the same count formula but NOT
verbatim the same nondegeneracy convention: on its page 2, equation
(1.3) prints the nonempty subsum index set as
\(I\subseteq\{1,\ldots,r\}\), where ESS and this row require
\(I\subseteq\{1,\ldots,n\}\).  The seam is an evident typographical slip
in the carrier — the intended \(\{1,\ldots,n\}\) is forced by the
\(n\)-term sum itself and is printed correctly in the Annals primary —
and it has no effect on the import, whose nondegeneracy convention this
row takes from the Annals primary alone; the seam is disclosed here
rather than silently repaired.  The carrier's field convention allows an
arbitrary characteristic-zero field whereas the Annals introduction
first replaces the field by an algebraically closed one.  This is
harmless: embed the field and group in an algebraic closure and apply
the same bound there.  The row states the primary's algebraically closed
normalization.

Evertse–Győry Theorem 1 on journal page 331 works in its own, narrower
notation: \(F\) is a finitely generated extension of \(\mathbb Q\),
\(G\le F^\times\) is finitely generated, and each unknown belongs to
\(G\).  It states that the number of nondegenerate solutions of the
weighted equation is at most \(C_1(n,G)\), depending only on \(n\) and
\(G\), not on the coefficients.  Its introduction and the paragraph
following the theorem say the general \(n>2\) bound is not explicit.  It
is recorded as the coefficient-uniform precursor, never conflated with
ESS's general subgroup \(\Gamma\le(K^\times)^n\) and never substituted
for the ESS constant.

## Specialization interface

For a \(W\)-hop endpoint-only bridge, the consumer must separately prove
that its normalized tuple lies in a fixed group of rank at most
\(2W+1\), is nondegenerate in ESS's exact sense, and is injected by its
word.  This row supplies only the numerical substitution
\[
n=r=2W+1,\qquad
\log B_W=(6(2W+1))^{3(2W+1)}(2W+2).
\]
Those three corpus-side obligations are taken up on L612, which cites
them from L580(b)'s bridge identity, rather than hidden in the import.

## Sources and provenance

All three sources are carded in the library, each with its provenance line:
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse–Schlickewei–Schmidt 2002]],
[[../library/evertse_gyory_1988_weighted_unit_equations/_index|Evertse–Győry 1988]],
and
[[../library/evertse_2004_multiplicative_group_subspaces/_index|Evertse 2004]]
(the self-citation carrier).  `evidence/main.py` does not read the PDFs.

L591 is a discipline model only, not a mathematical dependency.  Its
non-author audit adjudicated that row refuted as stated while preserving
the source and specialization-checking clauses copied here; none of
L591's mathematical assertions is consumed.

The imported theorems themselves are not proved or numerically tested by
the finite evidence.  The evidence checks source identity, transcription
constants, the consumer's algebraic instance shape, and negative controls.

## Significance and scope

The coefficient-uniformity is the load-bearing feature: endpoint
mantissas may ride in the coefficients without changing the solution
bound.  The estimate counts but does not locate.  In particular it
cannot yield an effective last exceptional hop or a pointwise onset rate.

**Novelty embargo.** No novelty is claimed for the import, its
specialization, or the downstream assembly.  The fleet-wide
Steiner/Simons–de Weger prior-art sweep remains owed.  Two published
lower bounds fence what this uniformity can be strengthened to, and they
are distinct.  (i) ESS p. 3 records the Erdős–Stewart–Tijdeman
construction giving \(\tilde A(2,r)\ge\exp(c(r/\log r)^{1/2})\), extended
to \(\tilde A(n,r)\ge\exp(c(n)(r/\log r)^{(n-1)/n})\): the dependence on
the rank \(r\) cannot be removed.  The construction's print, Theorem 4 of
the 1988 paper, is carded at
[[../library/erdos_stewart_tijdeman_1988_many_solutions/theorem_4|Erdős–Stewart–Tijdeman, Theorem 4]]
(statement checked against the print, proof not verified); this row
records it through ESS page 3, not from the print.  (ii) The 2004 carrier,
p. 3, records Győry–Stewart–Tijdeman–Evertse: for every sufficiently
large \(r\) there is a rank-\(r\) subgroup of \((\mathbb Q^\times)^n\) and
infinitely many \(\Gamma\)-equivalence classes of coefficient tuples with
at least \(\exp(2r^{1/2}(\log r)^{-1/2})\) nondegenerate solutions, so
for \(n\ge3\) there is no bound independent of \(\Gamma\) valid outside
finitely many coefficient classes.  The §5 example is carded at
[[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|Evertse–Győry–Stewart–Tijdeman, §5]]
(statement checked against the print, construction not verified); the
print's constant is \(4 + o(1)\) with \(s = |S|\), and the 2004 carrier's
\(\exp(2r^{1/2}(\log r)^{-1/2})\) is weaker than the print's
\(\exp((4+o(1))(s/\log s)^{1/2})\) (implied, not contradicted).  Neither
contradicts coefficient-uniformity at fixed \((n,r)\), which is what this
row imports.  A later Amoroso–Viada sharpening is named in L580's source
lead but is not imported or used here because its primary source is not
pinned on this row.  The pinned carrier also records, on its page 2,
Rémond's special case (\(n\ge3\)): at most
\(2^{n^{4n^2}(r+1)}\) nondegenerate solutions, by a Vojta–Faltings
method rather than the quantitative Subspace Theorem.  It applies at
this row's consumer parameters \(n=r=2W+1\ge3\) but does not improve
\(B_W\): its exponent \(n^{4n^2}(r+1)\log 2\) exceeds the ESS exponent
\((6n)^{3n}(r+1)\) at every \(n\ge3\) (at \(W=1\), about
\(4.2\cdot10^{17}\) against \(4\cdot18^9\approx7.9\cdot10^{11}\)).  It is
named, not imported: its primary source (Rémond) is not pinned on this
row.

The walled
[[research/g0_cycles/real_relaxation_barrier_l5/doors/s_unit_subspace_recast/_index|L5
S-unit/subspace recast]] remains standing.  It concerns a cycle-side
emptiness argument whose unknown minimum is neither an S-unit nor a fixed
coefficient.  Here the deliverable is only a count in a fixed
multiplicative group, with the endpoint mantissas in coefficients; no
cycle emptiness or minimum bound is inferred, so that wall is not
reopened.

## A Lean statement of the count in an outside library

The Lean library `PaperLib`, read at its commit `642cfe6`, has a Lean
statement of the count of Theorem 1.1 with the same constant.
[[../library/paperlib_2026_formalized_papers_lean_library/_index|The library's card says what a scan of 2026-12-06 read there, and how it read standing: by a walk over names, with nothing built]].
Nothing of it is consumed here. The row imports the theorem as published,
and its standing below is as it was. Both declarations are in
`PaperLib/NumberTheory/DiophantineApproximation/EssUnitProof.lean`.

- **The public statement,**
  `TauCeti.evertseSchlickeweiSchmidt_unitEquation_bound_aux` (line 295).
  Let \(F\) be a field of characteristic zero, \(n\) and \(r\) natural
  numbers, \(G\) a subgroup of \((F^\times)^n\) such that some set of at
  most \(r\) tuples generates a subgroup that contains a positive power of
  every element of \(G\), and \(a_1,\ldots,a_n\in F\) any coefficients.
  Then the set of nondegenerate solutions \(x\in G\) of
  \(a_1x_1+\cdots+a_nx_n=1\) is finite and has at most
  \(\exp((6n)^{3n}(r+1))\) elements.
- **The private theorem under it,**
  `TauCeti.card_nondegenerate_finset_charZero_le` (line 279): the same
  bound for the cardinality of every finite set of nondegenerate
  solutions, each with a positive power in the subgroup that the \(r\)
  tuples generate. The proof term of the public statement calls it.
- **Against the statement of this row.** The constant is the same. The
  hypotheses differ in form only: any field of characteristic zero, where
  the row states the algebraically closed normalization of the Annals
  paper; any \(n\), where the row has \(n\ge1\); coefficients that are not
  assumed nonzero; the rank given as at most \(r\) generators up to
  powers; and finiteness as part of the conclusion. The definition
  `IsNondegenerateSolution` that both statements name was not unfolded.
- **Standing.** Each of the two is a Lean statement, with nothing assumed
  found under it by a walk over the names in its proof terms' text (1,284
  declarations walked for the public statement and 1,283 for the private
  theorem; no instance, simp set or tactic search is seen; nothing was
  built). No rebuild and no kernel replay was made, so neither is accepted
  here as an outside formal proof under `docs/anatomy.md` "Tiers", and
  the statement at the end of "Current standing" stands: the published
  theorem has not been independently proved in this corpus.

**The three ranges of height in its proof.** By the scan's reading, the
Lean proof covers the normalized solutions by proper subspaces in three
ranges of height, counts the subspaces of each range, and then counts
the solutions inside one subspace by induction on \(n\). The number of
terms enters every range.

1. *Small heights,* \(h_s\le R_0=2n^3\): at most
   \(D^2Q\,(1+2R_0/\delta)^{r+1}\) proper subspaces, with \(D=(n+1)!\)
   and \(Q=D!\).
2. *Medium heights,* up to \(2nR_1\) with
   \(R_1=1024\,n^64^n+2n^3+\sum_{p<n}L_p\): at most \((1+8n^2)^{r+1}\)
   proper subspaces for each dyadic shell of heights.
3. *Large heights:* at most \((1+32n^2)^{r+1}\,C(n,r+1)\) proper
   subspaces, at the exponent \(-7/(8n)\) of the twisted height.

Each subspace then holds at most
\(2^{n-1}\exp\bigl(2\,(6(n-1))^{3(n-1)}(r+1)\bigr)\) solutions. Each of
the three counts is at most \(\exp\bigl(\tfrac34(6n)^{3n}(r+1)\bigr)\),
and the factor for a subspace takes the remaining quarter of the
exponent. No constant takes a set of primes: for tuples of powers of 2
and 3 only the rank moves, and at one gap the logarithm of the bound is
\(4\cdot18^9\), as \(B_1\) above. Every range bounds a number of
subspaces, and none bounds a height or locates a solution, as the
statement of this row says of the theorem. This account was set against
the Lean statement of the count and against the four numerical
inequalities of `EssBounds.lean` in the same folder, which bear out
these shapes and the split of the exponent; the cover statements and the
definitions behind \(D\), \(Q\), \(\delta\) and \(R_1\) were read once.
[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|A table gives each statement of the proof with its file, its line, its constant and its standing]].

## How to verify

From the repository root:

```sh
python3 \
  wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/main.py
```

The source theorems remain imported facts.  The independent fresh-context
review of the transcription and every hypothesis is on file under
`evidence/verify/refutation_review/`, whose page gives the rerun
lines of the reviewer's leg; see Current standing.

## Current standing

Proved, tier 1 — the repaired card above survived an independent
fresh-context adversarial verification charged to refute it, and the
record is retained under
[[theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
the batch dependency-ordered post-repair pass (L591, L610, L611, L612,
L613; L611 third, with no batch-internal premise), an isolated
fresh-context reviewer reading only bytes at the pin of
2026-07-30T23:11:06Z, adjudicated this row refutation-failed whole — "The
repaired carrier-seam disclosure matches the authenticated sources, the
ESS and Evertse--Győry transcriptions and specialization survived, all
reproducibility notes reran as stated, and no load-bearing dependency was
found" — and its report (`report.md`: Header, Independence, L611 (a)–(e)
and Verdict) and structurally disjoint leg `verify_l611_repair.py` with
its run sheet are filed there. The tier rests on the grade of that report
by a separately spawned fresh-context grader (Claude Fable 5.1;
`grade.md`), distinct from the author and the reviewer: PASS, asserting
tier 1 after re-deriving the transcription, the carrier seam and the
`B_W` substitution against the sources and rerunning every leg, in
force under five refiling conditions that this filing meets; the
reviewer's model is not disclosed.  The commission gave the reviewer the
whole card at the pin, so its Current standing, Roadmap and How-to-verify
prose (the pre-repair verdict with its quoted defect and survival
sentence, the tier-0 booking, the author's statement-fidelity
attestation, and the verification named as the next gate) and an L591 sibling
verdict were read with the statement; a separately spawned fresh-context
grader (Claude Fable 5.1) ruled that exposure immaterial to this
acceptance, every report fact that also appears in that text having an
allowed source in the pre-repair report the assignment named, in the
subject's own evidence pages or in the reviewer's own work, and the
record page states the ruling.  `depends_on` is empty, so no premise tier
gates the acceptance and no filing order was needed.  The card asserts no
tier of its own: the author's own earlier booking of tier 1 on the same
report is void, and the countersign of that booking by the parent node's
non-author grader (Claude Fable 5, `claude-fable-5`, the stamp on the
section the countersign was appended to, as its filing records; that
grader is the parent of the author's node; it did not author the claim,
did not commission the reviewer, and did not write the report) is
retained as the earlier non-author confirmation, filed as
`countersign.md`.  The reviewed text is the card as of
2026-07-30T23:11:06Z, then under `math/`; the `statement:` field is
byte-identical to it.  The card's prose and evidence outside the
statement differ from the reviewed text: the source pins became
library-card links; `evidence/main.py` was reduced when its digest checks
moved to the library cards' provenance lines (with
`evidence/assets/SHA256SUMS` and the cached `results.json` removed), and
its wrong-rank control runs the \(B_W\) instantiation code at
\(r=n-1\) where the reviewed driver compared two literals, a change to
evidence code only that touches neither the `statement:` field nor the
reviewed proof or inputs; the scope section states that Rémond's carried
bound does not improve \(B_W\), its exponent exceeding the ESS exponent
at every \(n\ge3\), where the reviewed text called it sharper; and this
section records the pass.  The reviewer's leg passes on the pinned card
and on this one.

History, kept for the record and not the warrant for the current text.
The pre-repair card was adjudicated refuted-as-stated by the earlier
batch pass at the freeze of 2026-07-30T13:22:29Z, graded and accepted in
the commissioning chain, not by the author, on exactly one defect,
quoted: "On PDF page 2, equation (1.3) literally quantifies nonempty
I ⊆ {1,…,r}, whereas ESS and L611 require I ⊆ {1,…,n}.  This is an
evident source typo, not a counterexample to ESS, but silently repairing
it makes the card's source-fidelity consequence false as written."  The
repair executed exactly that shape: the "same nondegeneracy convention …
no discrepancy remains" sentence was replaced by the exact
convention-seam disclosure in the seam audit above.  That pass's verdict
kept the rest standing, quoted: "This verdict does not refute ESS
Theorem 1.1, the Evertse--Győry precursor, the displayed B_W
specialization, or the row's count-only scope; those survived the stated
attacks."  Its keeper harness is adopted as `evidence/verify/main.py`
(structurally disjoint: prime-factor synthesis and a balanced product
tree, fraction-free rank elimination, closed-form anchor generation;
three named failing inputs); a refuted-as-stated record of the
pre-repair card warrants no tier for the repaired row, and the keeper is
not this row's record.  The author's own statement-fidelity pass,
recorded with the repair, traced every quantifier, hypothesis, and
constant in the repaired statement to its source-transcription or
evidence line, with no orphan claims.

The source bytes and finite specializations are checked; the published
theorem is consumed as published and has not been independently proved
in this corpus.

## Roadmap

- [x] Primary ESS transcription, carrier reconciliation, carded sources,
  specialization constants, and runnable seam checks assembled.
- [x] Statement repair per the batch verification verdict (by the owner):
  the carrier's eq (1.3) index-set seam disclosed in place of the false
  "no discrepancy remains" note; the pass's keeper harness adopted
  under evidence/verify/.
- [x] Independent fresh-context verification of the repaired row:
  refutation-failed under the batch dependency-ordered post-repair pass
  at the pin of 2026-07-30T23:11:06Z, graded PASS with tier 1 asserted by
  a separately spawned grader (`depends_on` is empty, so no premise tier
  gated the filing); the report, the reviewer's leg with its run sheet,
  the grade, and a non-author grader's countersign of the earlier booking
  are retained under `evidence/verify/refutation_review/`. The leg's three
  text inputs left the tree with the papers they extract,
  so the leg is marked historical as of 2026-09-18; the grade's third
  refiling condition, a leg runnable from the repository, was met when the
  record was filed.
- [ ] A further review cycle itemizes the four checklist patterns added
  to `docs/verification.md` after the pin (extremal claims in the
  claim's own units, a composition inherits its unproved premises,
  verifier quotations are claims, a cache-reading gate is defective),
  which the grade checked itself and names as an observation, not a
  condition.
- [x] The Evertse–Győry and Evertse 2004 sources are carded on their
  library cards beside the ESS primary.

**Next:**

1. Consume the interface only through a separately proved fixed-group,
   nondegenerate, injective normalization.
