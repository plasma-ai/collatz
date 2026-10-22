---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse
desc: |
  Literal two-standard-block parse identity, its conditional exclusion cap,
  and exact limits of its proposed global use. The block count and cell
  factor are unbounded even in a narrow corridor; every such parse stays
  at m=A-K. Includes a shell-containment counterexample, the function-field
  comparison, and the fixed-K Levin specialization with an effective K=2
  base case. Author-recorded.
tags: []
sources: []
created: 2026-10-20T01:20:58Z
updated: 2026-10-20T01:20:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/evidence/_index|evidence/]]: Exact deterministic checks of 300 positive-conductor parses, two parse
bases at four named cells, the area-6 witness, the function-field domain
comparison, a bounded-height block schedule, and the K=2 gcd formulas.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/function_field|function_field]]: Formal-base transcription of the parse identity to F_2[t], including
the extra Wronskian factor 1+t, and exact domain checks against the
witnesses at (7,14) and (15,30). The Archimedean cap does not exclude them.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/identity_and_cap|identity_and_cap]]: Exact two-block telescoping identity with all operands exhibited, the
positive-conductor corridor cap, and deterministic named-cell checks.
The cap is conditional on the parse and uses instance-dependent M' and T.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/scope_and_uniformity|scope_and_uniformity]]: Quantified limits of the literal standard-block parser: unbounded count,
normalized sum and cell factor at a fixed basis, omitted words at every
fixed m, and an area-6 counterexample to small-shell containment.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison|source_comparison]]: Exact quantifier comparison with Levin's fixed-polynomial gcd theorem,
its fixed-K specialization, and a self-contained effective K=2 bound
off A=2b. A determinant-to-gcd bridge identifies the next arithmetic
input that the unbounded-run route would need.

***

The literal parse is a valid conditional exclusion tool. It does not supply
the global decomposition required by
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|link 7 of the S-unit ascent]].
For every fixed pair of consecutive standard blocks, its algebraic identity
holds on every admitted parse. The natural cap contains two quantities that
are unbounded across admitted cells, and the entire parse language, even with
arbitrary depth and rotation, consists of words with letters in \(\{1,2\}\).
In particular it cannot cover arbitrary cycle-shaped words. Its displayed
omitted family for \(m\ge2\) is a one-defect circuit word, already
excluded from integer realization by the source-qualified circuit argument.
It does not exhibit a surviving integer-cycle complement to that argument.

This conclusion concerns that literal parser and the displayed cap. It does
not rule out a different carry-merging representation, a structural theorem
using actual integer solutionhood, or a theorem controlling unbounded rank
directly. No cell-independent global identity/cap package is established.
The derivations and executable checks here are by Plasma AI and remain
author-recorded; no independent review or change to L526's open standing
is implied.

## The argument and its precise boundary

1. The [literal identity and cap](identity_and_cap.md) exhibit all six
   operands \(v,u,W,S_u,M',T\), derive the identity by telescoping, and prove
   nondivisibility when the displayed corridor and size condition hold.
   The first positive-conductor example is \((K,A)=(41,65)\).
2. The [scope and uniformity analysis](scope_and_uniformity.md) proves that
   at the fixed basis \(u=s_4,v=s_3\), both the literal term count and the
   normalized positive sum are unbounded within the full corridor, while
   \(T=3^K/(2^A-3^K)\) is unbounded along a subsequence. It also gives a
   cofinal family of omitted words at every fixed block count \(m\), with
   its overlap with the integral circuit exclusion stated explicitly, and
   an exact counterexample to containment of the cap's exclusions in the
   named small shells.
3. The [function-field test](function_field.md) transports the identity
   through formal base variables. The cap's Archimedean hypothesis does
   not transport to the committed witnesses at \((7,14)\) and \((15,30)\).
   Its restricted statement is consistent with those witnesses.
4. The [source comparison](source_comparison.md) supplies the fixed-\(K\)
   specialization of Levin's Theorem 1.1 at its claims-checked standing.
   An elementary, effective \(K=2\) bound classifies the exceptional line
   \(A=2b\). The higher-rank exceptional-locus and effective-threshold
   obligations remain open.

The exact checker is [evidence/main.py](evidence/main.py). It checks 300
deterministically specified positive-conductor parses, the named four-cell
table, the shell counterexample, both function-field witnesses, and the
\(K=2\) formulas. These are finite corroborations of the written proofs.

## What the attempted global use establishes

The attempted inference was that the two-block identity would turn arbitrary
remaining words into a bounded-complexity S-unit family. The identity removes
one block species, but leaves one monomial for each occurrence of the other.
The bounded-height construction shows that the positive normalized sum itself
can grow without bound, so replacing its literal term count by a constant in
the same size estimate is false. Separately, every standard-block parse has
\(m=A-K\), while the omitted family meets any fixed \(m\) at arbitrarily
large positive convergent cells. These are quantified failures of this
proposed global use.

The small-shell explanation must also be kept precise. The cap excludes
\(s_5^6s_4^5\) at \((306,485)\), whose minimum necklace height area is 6
and whose rational cycle spans more than a factor of 2. Thus its exclusions
are confined to the top \(m\)-band, but are not confined to the union of the
one-binade and metric area-at-most-2 classes. Theorem M supplies a one-way
shell-to-band implication; it cannot reverse that implication.

The identity has no exhibited counterexample. The function-field comparison
does not defeat this restricted cap. The historical unnamed 119/119 and
120/120 samples do not identify reproducible populations. The named census
retains a 120/120 missed-cap control and a fully specified replacement table;
it neither reproduces nor refutes the unspecified 119/119 sample.

## Disposition and next live link

The literal parser is retained as a conditional lemma and is insufficient as
the global link-7 decomposition. The small-shell-containment explanation is
refuted by its explicit word. The function-field fence continues to constrain
any future global gcd argument; it supplies no additional exclusion here.
The Levin source question is settled at statement level, and its proof is
not independently verified. The \(K=2\) subcase is closed by the elementary
argument; it supplies no bound on \(K\).

The next live link is the unbounded-run exceptional-locus problem after the
exact 1-run collapse on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/_index|the quotient route]].
That formula accepts letters above 2, so it reaches the omitted domain, but
its number of terms still grows with the number of runs. A useful next test
is the three-letter gcd system written in the source comparison: determine
whether its two congruences force a small multiplicative group away from
explicit exceptional exponent planes. This tests the new ingredient of the
effective \(K=2\) proof before attempting to extend it. A successful fixed
\(K=3\) result would still leave the unbounded-rank link open. The required
export is a second multiplicative relation modulo the whole word's gcd with
nonzero determinant \(O(A^{2-\delta})\), uniformly in the number of runs,
and classified exceptions; the source comparison states this interface
exactly. Such a relation would control the global gcd through the elementary
group bound. A theorem about three-letter subwords alone cannot supply it.

Reopening the literal-parser proposal as a global route requires an explicit
transformation that covers words with letters above 2 and controls the
resulting number of terms or exceptional families. Recounting standard-block
parses cannot supply either property. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_bounded_term_reduction/_index|existing bounded-term obstruction]]
leaves additive carry merging open, so it does not prohibit such a new
transformation.
