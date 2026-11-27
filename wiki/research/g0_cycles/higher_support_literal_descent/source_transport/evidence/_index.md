---
name: research/g0_cycles/higher_support_literal_descent/source_transport/evidence
desc: "Exact fold, swap, transport and auxiliary-graph replay with complete finite bounds and retained witnesses."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/evidence

[[research/g0_cycles/higher_support_literal_descent/source_transport/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/evidence/main.py|main.py]]: ...

***

From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/evidence/main.py`. The default is the complete
check, using the repository Python environment (including SymPy) and a C++17
compiler named `c++`. It uses exact rational and integer arithmetic. A full
run takes about a minute on a workstation; slower machines may take several.
The optional `--outdir PATH` changes disposable output storage. No cached
success is read as evidence, no private path is needed, and no network is used.

The entry point uses `tools.Checker`; helper checks explicitly raise on failure
and survive `python -O`. C++ checks use an explicit throwing guard, independent
of `NDEBUG`. Nonzero compiler, subprocess or mathematical failures propagate.
These are alternative author checks, not independent verification records.

`assets/expected_counts.json` records exact finite coverage and outcomes for
recomputation, not a success certificate. `assets/fold_witnesses.json` and
`assets/swap_witnesses.json` retain the source words, target data and selected
cuts needed to reconstruct the finite witnesses. The driver regenerates these
objects and checks the retained witnesses against exact rational returns.
All further controls and their forcing are literal inputs in the helpers.

The full check covers:

1. All positive compositions with K<=15, gcd(K,A)=3 and
   3^K<2^A<4^K: the four fold cells (9,15), (12,21), (15,24), (15,27).
   Rotations count separately. Primitive source normalization, odd masses,
   target exponents, coprime normalizers and changing height shapes are checked.
   Python separately enumerates (9,15) and reconstructs all retained witnesses.
2. Every positive (5,8) target for the retained fifteen-source: exact signed
   mass-one solutions, all target rows and seam. All six (3,5) targets for
   the conductor-2617 source retain five. The retained four-phase first test,
   fresh-prime offset-59 control and actual signed controls are replayed.
3. Every two proper kept arcs of the named coprime (7,13) and (17,32) sources
   with positive target determinant and 1<k<K: respectively 813 and 45,666
   choices, including duplicate presentations. The true source-lattice spacing,
   false rounding witness and product-estimate counterexample are checked.
4. All disjoint two- and three-single-bit swaps on the 8,947 primitive cyclic
   words in the 13 coprime positive-band cells K<=10. The complete 327,640
   and 707,816 operations retain full-D and native predicates separately.
   Python checks the five-actual-phase full-D witness and retained repairs.
5. The parity transport on those 8,947 sources, including its reverse-motion
   counterexample; all 4,630 primitive binary gap necklaces with K<=17 in
   the positive nontrivial band; and all eligible phase subsets on named controls.
6. The two-level cumulative path (47,213 changed steps) and full recursive
   block path (50,601 changed steps) on the same 8,947 sources. Every path
   checks rows, closure, counts, cut transport, whole return totals and rank.
   Both yield 198 native admission repairs and no full-D zero in this domain.
   The elementary balanced-conductor test also covers the 1,264 coprime cells
   K<=100; it is a consistency check of L2551, not a new universal result.
7. The complete auxiliary return graph h<=1,000,000, built by two different
   formulas: C++ cycle detection and Python indegree pruning. Both reconstruct
   250,000 vertices and 225,437 edges; only h=1 survives. Exact affine
   supersolution and seam checks cover 6,163 parameter/gap cases, including a<1.

The C++ integer scope is bounded: fold prefixes are below 2^54 and normalized
three-term masses below 2^30 for these cells; swap words have A<=19 and K<=10,
so carries, defects and recurrence numerators are below 2^40. In the auxiliary
graph, 3h+1<=3,000,001 and t<=21; even the final unused branch multiplication
is below 3,000,001*3^20<2^63. No machine overflow is used as arithmetic.

The universal fold and block statements have written proofs in
[[theory/g0_cycles/L2578_constant_odd_mass_fold/_proof|the fold argument]] and [[theory/g0_cycles/L2579_monotone_literal_block_path/_proof|the block argument]].
Finite checks do not imply an ordinary source exists, force interior admission,
bound a hypothetical auxiliary cycle by one million, or prove L526.
