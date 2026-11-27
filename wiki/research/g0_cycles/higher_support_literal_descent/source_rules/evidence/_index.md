---
name: research/g0_cycles/higher_support_literal_descent/source_rules/evidence
desc: "Exact replay of modular transfer, four-boundary witnesses, complete finite controls, height rigidity and adaptive code windows."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# research/g0_cycles/higher_support_literal_descent/source_rules/evidence

[[research/g0_cycles/higher_support_literal_descent/source_rules/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_rules/evidence/main.py`.
The full check uses exact integers and rational arithmetic, writes no files,
and exits nonzero on a failed obligation. It uses the shared Checker and no
check is removed by optimization. All inputs and helpers are in this tree;
neither cached success output nor an external scratch directory is needed.
The checks are author evidence, not an independent review.

`assets/controls.json` fixes every source exponent word, map multiplier and
forcing, requested denominator, complete finite constructor count and code
cap. Counts are checked by reconstructing the entire declared finite class,
not accepted as evidence. The primitive source rank is computed from the
input word, and each accepted target has every literal row and the seam
checked before its rank is used.

The eight groups in `main.py` cover:

1. Full affine congruence for three coprime uniform expansions, two selective
   expansions, the $175=7\cdot5^2$ prime-power test with partial forcing
   cancellation, and the multiplier-five linear-only counterexample.
2. Four higher-moment transfer failures, three failures on ordinary sampling
   controls, and the symmetric four-actual-phase certificate with its coefficient seam.
3. The retained four-odd-phase splice and coupled offset-59 defect, the complete
   eight-source lower deletion box, all adjacent commutator identities for
   binary lengths 2 through 8 at $m=3,5$, and the exact coupled eight-source swap.
4. All one/two-arc deletions, all pairs of disjoint adjacent-block swaps with
   nonempty separating gaps, and all one-one-run/one-zero-run guarded
   removals on the fifteen declared source/grid controls.
5. The height identity and span bound for every canonical positive exponent
   word with $m=3,5$, $2\le K\le7$, $K+1\le A\le2K+1$, coprime totals,
   and modulus the determinant or a distinct prime factor. The high-order
   cases comprise 59 cells and 3441 word/modulus pairs. Separate examples
   retain the torsion factor at noncoprime totals and test two-level paths.
6. Complete carry matching and height fibres in the six declared cells,
   including the additive eight-source escape from residue permutations.
7. Exact minimum code widths for $n=1,2,3,5,6,7$ in the unbounded family,
   followed by exhaustive source-only code selection under the stated caps.
8. Every cyclic sampling stride and residue orbit, prefix circuits changing at
   most four internal prefixes by at most two positions, and every cyclic
   three/four-block permutation on the thirteen original controls. The exact
   bounds and expected finite outcomes are in `assets/experiment_bounds.json`;
   each is recomputed from the source. Prefix search stops at first successful
   support, and keeps strictly increasing prefixes and the full native modulus.

The code selector examines every assignment to the observed windows with
weight $K$, stopping at the first successful width. Its caps are 8 for the
two retained grids, the eight-source, and the two offset-59 six-sources;
3 for the signed five-source and its negative conjugate; 6 for the signed
seventeen-source and its negative conjugate; 7 for both specified multiplier-five
sources; 5 for the terminal multiplier-five source; 4 for the offset-59
eleven-source and offset-31 source; and 2 for the trivial unit source.

The helpers in `util/` contain the deterministic constructors and exact
literal-word routines. The universal claims have written proofs in
[[research/g0_cycles/higher_support_literal_descent/source_rules/modular_contraction|modular contraction]],
[[research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery|boundary surgery]] and
[[research/g0_cycles/higher_support_literal_descent/source_rules/height_codes|height and code analysis]]. Finite success does not prove
the [[research/g0_cycles/higher_support_literal_descent/source_rules/_index|ordinary-source supplier]] and no such inference is made.
