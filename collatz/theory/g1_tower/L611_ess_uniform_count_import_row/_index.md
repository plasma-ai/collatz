---
name: theory/g1_tower/L611_ess_uniform_count_import_row
desc: |
  L611 (the ESS/Evertse-Győry uniform-count import row): the
  coefficient-uniform bound for nondegenerate solutions of a linear
  equation in a finite-rank multiplicative group, with the exact
  exp((6n)^(3n)(r+1)) constant, held library sources, a primary-source
  transcription, and the bridge-count specialization constants.
  Imported as published; no height or location bound. Map: none.
tags: []
sources:
  - "J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Annals of Mathematics 155 (2002), 807-836, Theorem 1.1; held on the library card evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group"
  - "J.-H. Evertse, K. Gyory, On the numbers of solutions of weighted unit equations, Compositio Mathematica 66 (1988), 329-354, Theorem 1 for G^n with G a finitely generated subgroup of F^*; held on the library card evertse_gyory_1988_weighted_unit_equations"
  - "J.-H. Evertse, Linear equations with unknowns from a multiplicative group whose solutions lie in a small number of subspaces, arXiv:math/0312235v1, p. 2; self-citation carrier held on the library card evertse_2004_multiplicative_group_subspaces"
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
tier: 0
depends_on: []
created: 2026-07-30T07:20:00Z
updated: 2026-09-17T00:52:45Z
---

# theory/g1_tower/L611_ess_uniform_count_import_row

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L611_ess_uniform_count_import_row/evidence/_index|evidence/]]: Runnable checks for the ESS/E-G import row: exact count-constant
instantiations, normalized real-hop instances, nondegeneracy scans,
and planted wrong-sign/rank controls.

***

## Primary transcription and seam audit

The frozen Annals PDF is
`library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf`,
held with its provenance line on
[[library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|its library card]].
On PDF page 2 (journal page 808), Theorem 1.1 reads:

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
Those three corpus-side obligations are discharged on L612 rather than
hidden in the import.

## Sources and provenance

All three sources are held on their library cards, each with its
provenance line:
[[library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse–Schlickewei–Schmidt 2002]],
[[library/evertse_gyory_1988_weighted_unit_equations/_index|Evertse–Győry 1988]],
and [[library/evertse_2004_multiplicative_group_subspaces/_index|Evertse 2004]]
(the self-citation carrier).  `evidence/main.py` does not read the PDFs.

L591 is a discipline model only, not a mathematical dependency.  Its
non-author audit adjudicated that row refuted as stated while preserving
the held-source and specialization-checking clauses copied here; none of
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
[[library/erdos_stewart_tijdeman_1988_many_solutions/theorem_4|Erdős–Stewart–Tijdeman, Theorem 4]]
(statement checked against the print, proof not verified); this row
records it through ESS page 3, not from the print.  (ii) The 2004 carrier,
pp. 2–3, records Győry–Stewart–Tijdeman–Evertse: for every sufficiently
large \(r\) there is a rank-\(r\) subgroup of \((\mathbb Q^\times)^n\) and
infinitely many \(\Gamma\)-equivalence classes of coefficient tuples with
at least \(\exp(2r^{1/2}(\log r)^{-1/2})\) nondegenerate solutions, so
for \(n\ge3\) there is no bound independent of \(\Gamma\) valid outside
finitely many coefficient classes.  The §5 example is carded at
[[library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|Evertse–Győry–Stewart–Tijdeman, §5]]
(statement checked against the print, construction not verified); the
print's constant is \(4 + o(1)\) with \(s = |S|\), and the 2004 carrier's
\(\exp(2r^{1/2}(\log r)^{-1/2})\) is weaker than the print's
\(\exp((4+o(1))(s/\log s)^{1/2})\) (implied, not contradicted).  Neither
contradicts coefficient-uniformity at fixed \((n,r)\), which is what this
row imports.  A later Amoroso–Viada sharpening is named in L580's source
lead but is not imported or used here because its primary source is not
pinned on this row.  The pinned carrier also records, on the same page,
Rémond's sharper special case (\(n\ge3\)): at most
\(2^{n^{4n^2}(r+1)}\) nondegenerate solutions, by a Vojta–Faltings
method rather than the quantitative Subspace Theorem.  It applies at
this row's consumer parameters \(n=r=2W+1\ge3\) and would replace
\(B_W\) by a smaller constant.  It is named, not imported: its primary
source (Rémond) is not pinned on this row, and the named-substitute pin
is owed before any consumer switches to it.

The walled
[[research/g0_cycles/real_relaxation_barrier_l5/doors/s_unit_subspace_recast/_index|L5
S-unit/subspace recast]] remains standing.  It concerns a cycle-side
emptiness argument whose unknown minimum is neither an S-unit nor a fixed
coefficient.  Here the deliverable is only a count in a fixed
multiplicative group, with the endpoint mantissas in coefficients; no
cycle emptiness or minimum bound is inferred, so that wall is not
reopened.

## How to verify

From the repository root:

```sh
python3 \
  collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/main.py
```

The source theorems remain imported facts; an independent fresh-context
reviewer must audit the transcription and every hypothesis before this row
is consumed outside its authoring chain.

## Current standing

Proved as repaired, author-recorded (tier 0) — the card above is the
repaired card; the refuted verdict attaches to the pre-repair card only.
The batch dependency-ordered verification pass of record (freeze pin
837cce4d) adjudicated the pinned card refuted-as-stated, graded and
accepted in the commissioning chain, not by the author, on exactly one
defect, quoted: "On PDF page 2,
equation (1.3) literally quantifies nonempty I ⊆ {1,…,r}, whereas ESS
and L611 require I ⊆ {1,…,n}.  This is an evident source typo, not a
counterexample to ESS, but silently repairing it makes the card's
source-fidelity consequence false as written."  The repair executes
exactly that shape: the "same nondegeneracy convention … no discrepancy
remains" sentence is replaced by the exact convention-seam disclosure in
the seam audit above.  The pass's verdict keeps the rest standing,
quoted: "This verdict does not refute ESS Theorem 1.1, the
Evertse--Győry precursor, the displayed B_W specialization, or the row's
count-only scope; those survived the stated attacks."  The pass's keeper
harness is adopted under `evidence/verify/` (structurally disjoint:
prime-factor synthesis and a balanced product tree, fraction-free rank
elimination, closed-form anchor generation; three named failing inputs);
it is the only verification record retained on this card, and a
refuted-as-stated record of the pre-repair card warrants no tier for the
repaired row.  This card describes a batch post-repair re-verification
of the repaired row at subject revision 73184abac (an isolated blind
pass) that adjudicated the row REFUTATION-FAILED whole — the
carrier-seam disclosure matches the authenticated sources, the ESS and
Evertse–Győry transcriptions and specialization survived, all
reproducibility notes reran as stated, and no load-bearing dependency
was found.  No report, grade or acceptance record of that
re-verification is retained under `evidence/verify/`, so it confers
no tier: the row read tier 1 through a9fa24a6a on the strength of that
re-verification and is author-recorded at tier 0 for want of a retained
record.  The author's own statement-fidelity pass, recorded with the
repair, traced every quantifier, hypothesis, and constant in the
repaired statement to its source-transcription or evidence line, with no
orphan claims.  The statement field is unchanged since 73184abac.

The source bytes and finite specializations are checked; the published
theorem is consumed as published and has not been independently proved
in this corpus.

## Roadmap

- [x] Primary ESS transcription, carrier reconciliation, held sources,
  specialization constants, and runnable seam checks assembled.
- [x] Statement repair per the batch verification verdict (by the owner):
  the carrier's eq (1.3) index-set seam disclosed in place of the false
  "no discrepancy remains" note; the pass's keeper harness adopted
  under evidence/verify/.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review of the repaired row
  naming its subject revision, paths and verdict, graded by a separate
  grader (`depends_on` is empty, so no premise tier gates the filing).
  The post-repair re-verification described in Standing has none here;
  the retained harness is the pre-repair pass's leg, not a report.
- [ ] Place the Evertse–Győry and Evertse 2004 frozen bytes on the
  library shelf if the parent elects to carry them.

**Next:**

1. Consume the interface only through a separately proved fixed-group,
   nondegenerate, injective normalization.
