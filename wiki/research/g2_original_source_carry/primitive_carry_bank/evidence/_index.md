---
name: research/g2_original_source_carry/primitive_carry_bank/evidence
title: "Evidence for original banks and primitive carries"
desc: "Optimization-immune replay of original graph acquisitions, complete-depth counterfamilies, integer anchors, representation factors and three full-endpoint binary lifts."
tags: []
sources: []
created: 2026-10-28T18:25:55Z
updated: 2026-10-28T23:09:12Z
---

# Evidence for original banks and primitive carries

[[research/g2_original_source_carry/primitive_carry_bank/_index|..]]

[[research/g2_original_source_carry/primitive_carry_bank/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The default run uses Python integers and `Fraction`, a single thread, and
less than 4 GiB. Expected runtime is a few minutes. All obligations use
`tools.Checker`; optimization does not remove them. Floating logarithms
are printed only as diagnostics, and exact integer inequalities check the
retained numerical bounds. No private path, cached result or external data
is read. The formulas and deterministic word generators in `util/` are the
required inputs, so no discovery search or stored success log is needed.

The modules have the following finite coverage:

| Module | Checked obligations |
| --- | --- |
| `affine.py`, `tiles.py` | Entry/free-run/exit identities, depths 7 through 100, 80 mixed 119-language lifts, four complete-depth completions, 240 GE phase lifts, native cycles |
| `acquisition.py` | Complete original U residue, four 73-source pd completions, the 631 clock advances, disjoint smooth-slope rational cycles |
| `positive_centre.py` | Nine guarded positive-centre runs and nine actual following non-I excursions |
| `primitive.py` | Five original-preserving traces, exact affine updates, full primitive cancellation, completion identities and the specific power-bound failure |
| `bank.py` | Nineteen binary deep acquisitions, direct/jumping D agreement for 2 through 999, two large ordinary cycle-completion witnesses and all four full depths |
| `mixed_bank.py` | Five complete three-source histories, every selected full-D cut, formal joins, finite carry and power-constant witnesses |
| `binary_lifts.py` | Two-coordinate recurrence, source-refresh witness, precision loss, five periodic families, all eighteen-block cylinders and held-original continuations through block thirty |
| `controls.py` | Exact ternary/signed/quinary commutators and all six native signed/quinary cycles |
| `guarded_transport.py` | A fixed 54-step backward certificate, the full G acquisition cylinder, 64 original lifts and four exact actual-state histories |
| `deep_transport.py` | Six originally pd deep exits, the changed-clock tile, local cost bounds and five complete-depth spike witnesses |
| `ordinary_anchors.py` | Exact original-price inequalities, clearing masses for q=5 through 2048, seven guarded anchor landings and three-track parity followups |
| `anchor_depth.py` | Six fixed-anchor positive counterexamples with complete input D=6 and source landing D from 58 through 382 |
| `anchor_scope.py` | Six denominator-eleven comparisons and their actual ordinary shadow guards |
| `prime_gauge.py` | Permanent denominator factors, a depth-1008 literal pd shadow and four representation changes on one unchanged original pair |
| `three_block_lifts.py` | All three binary alphabets through sixteen levels, unchanged leaf continuations through forty, periodic guards and endpoint-precision loss |
| `count_guards.py` | Raw and normalized residue collisions; 22 formal depth-spike blocks; 200 displaced-zero tests; seven positive half-source shadows; four paired-return examples; 100 fully guarded 2187/2048 original acquisitions and native residuals |
| `even_alignment.py` | Nineteen whole-cycle paired histories; ten repaired-entry floor comparisons; four repaired deep paths; five insufficient fixed-buffer comparisons; five fully buffered original-floor counterexamples with both complete input depths |
| `even_controls.py` | Four Mersenne half-source pairs; general repaired-entry identities; fractional-moment certificates and the formal 82/81 negative-drift example; native controls and a closed block-language loop |
| `finite_atlas.py` | Exhaustive one-state same-count output/lattice enumeration on three alphabets; lookahead zero through four at a 15-second per-system limit; 26 admissible two-state count/clock-potential systems. A timeout remains unknown. |

The written proofs, not finite maxima, justify the all-parameter tile and
budget statements. The [whole sketch](../_index.md) explicitly retains the
unproved infinite-source, arbitrary-H2, carry-bound and full-D obligations.
A finite passing bank is not a proof of any of those inputs.

The claims use the following supporting domains. L4924 uses the guarded
acquisition and backward certificate; L4925 uses the deep tile and complete
exit family; L4926 uses the anchor price and clearing census; L4927 uses
the fixed-anchor depth family; L4928 and L4929 use the denominator and
representation-factor tests. L4930 is a finite-state algebraic proof,
not an exhaustive atlas search. L4931 uses the written finite-prefix
reciprocal theorem L6000 at its recorded tier; its local evidence is at
`wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py`.

L4932 uses the guarded 2187/2048 source and its native arithmetic controls.
L4933 uses the actual paired histories, completion comparison, Mersenne
pairs and negative-drift test, with L6000's counting estimate at its stated
standing. L4934 uses the formal depth-spike and ordered-zero fixtures.
L4935 uses the repaired entrance and buffered whole-floor family. No finite
solver scope supplies an ordinary infinite original or the complete minimum.

Native five is tested with odd branch `(5z-2)/2` in `z=x+1`.
The 73/81 state's commutator is 26/27 in that coordinate and 200/243
in `z=x+1/3`; `5z/2` would be a different native map. Neither the
generic affine identities nor the finite checks exclude a control cycle.
