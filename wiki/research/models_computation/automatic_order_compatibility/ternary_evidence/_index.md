---
name: research/models_computation/automatic_order_compatibility/ternary_evidence
title: "Exact ternary witnesses and finite matrix construction inputs"
desc: "Literal block, core-colour and subword witnesses, canonical normalization checks, and failed matrix candidates are replayed without solver verdicts."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T09:02:13Z
---

# Exact ternary witnesses and finite matrix construction inputs

[[research/models_computation/automatic_order_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/ternary_evidence/assets/_index|assets/]]: Exact literal integers, words, core coordinates, matrix models, and finite instance inputs.

[[research/models_computation/automatic_order_compatibility/ternary_evidence/main.py|main.py]]: ...

[[research/models_computation/automatic_order_compatibility/ternary_evidence/produce.py|produce.py]]: ...

[[research/models_computation/automatic_order_compatibility/ternary_evidence/util/_index|util/]]: Integer replay helpers and explicitly bounded optional matrix and rank discovery programs.

***

The default entry point is:

~~~sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/ternary_evidence/main.py
~~~

The full and quick modes run the same finite suite, normally within
several seconds. Python integer arithmetic checks:

- 1530 literal block instances: every nonempty parity word of length
  at most eight, at three specified positive starts in its cylinder;
- 9998 weighted-core edges, all inputs from two through 9999;
- every one of the 2046 parity cylinders of lengths one through ten;
- lazy normalization for 4094 starts below 4096, and canonical
  handoff constructions for all 340 unit targets between two and 511;
- all 12282 native transducer inputs from two through 4095 for
  \(3x+1\), \(3x-1\), and \(5x+1\);
- both cross-payment paths, the modulo-eight core witness, 128
  consecutive blocks on one integer and its repeated whole-word
  colour, and all 960 scattered-subword coordinates of the long
  \(O/Q\) witness;
- seven literal calibration paths from the unequal-clock,
  equal-clock and precision-trap examples, and four native cycles;
- eight explicit matrix/copy-reset candidates, the finite edges
  each satisfies, and its exact first later counterexamples;
- the 26-edge inputs and sufficient arithmetic widths of both
  undecided copy/reset instances.

All obligations survive optimized Python execution; the entry point
uses the shared Checker and explicit exceptions. A deliberately
altered source is required to fail the literal-path checker.
No solver, discovery seed or cached success record is consumed.

The exact inputs are in assets/block_witnesses.json and
assets/finite_models.json. The first stores the literal integers,
words, affine coefficients, valuation tuples, colours and subword
margins. The second stores complete candidate matrices and their
counterexamples, plus the undecided finite instances. Their provenance
is bounded candidate construction followed by integer evaluation;
no independent review is asserted.

The general
[[theory/models_computation/L7704_affine_block_core_budget/_index|core identity]]
and
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|finite-colour obstruction]]
have separate written proofs. Finite replay illustrates those proofs
and checks the retained witnesses; it does not prove matrix
nonexistence outside the tested templates or certify the open
[[research/models_computation/automatic_order_compatibility/ternary_comparison|paired cones]].

## Bounded synthesis recipes

The optional discovery launcher requires the repository's Z3
dependency. For example:

~~~sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/ternary_evidence/produce.py reset --kind 0
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/ternary_evidence/produce.py matrix --kind 1
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/ternary_evidence/produce.py phase --kind 0 --toy
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/ternary_evidence/produce.py core --kind 1
~~~

Outputs go under ignored output/ unless an explicit output path is
supplied. Reset synthesis starts from the retained 26-edge instance;
--fresh starts from unit sources through 16. Each solver check is
bounded and unknown remains unknown. All returned models are
evaluated with Python integers before counterexamples are added.

The exact finite scopes are:

| Template | Bounds and arithmetic | Author observation |
| --- | --- | --- |
| Scalar output of two affine value coordinates | Matrices/seeds at most two; first-coordinate output; 17 bits, value at most 43690 on endpoints through 6144 | Both accumulated finite instances unsatisfiable |
| Weighted permutation | Three states; multipliers one/two; leading amplitudes one/two; terminal, length and constant weights at most four | Unit sources through 32 unsatisfiable for either strict kind |
| Core coordinates | 42 basis functions, including a halt flag and the 41 displayed core coordinates; nonnegative rational weights | Unit sources through 32 unsatisfiable for either strict kind |
| Copy/reset | Three coordinates; each selects an old coordinate, scales and shifts by zero through three; seeds and output weights at most three | Two failed candidates per kind; both 26-edge instances unknown |

For the weighted permutation template, at most eight trits occur on
the entire candidate-check domain through 4096 and its images:
amplitude is at most 256 and output at most 1060. Twelve bits are
sufficient. Multiplication by powers of two is encoded using an
exact exponent counter.

For copy/reset, a value coordinate obeys \(b_{j+1}=3b_j+3\),
starting at most three. The selected finite instances need 11 and
12 bits respectively; the launcher recomputes this bound from their
largest endpoints and rebuilds before a wider counterexample can
be admitted. The larger finite scan uses unbounded Python integers.
Sorting the two leading seed coordinates jointly removes only a
coordinate permutation; setting the constant to three only helps
the edge into the zero-valued halt.

These observations describe solver tests, not retained unsatisfiability
certificates. The main checker asserts no solver verdict.
A finite survivor still needs the all-input cone certificate.

## Optional exact enumerators

Four small C sources retain additional finite probes. Compile with
a C compiler into an explicit working directory; do not place
binaries beside these sources. They are single-threaded and are
not invoked by the default entry point.

- util/binary_semantic.c enumerates binary matrix/seed coefficients
  and tests their necessary semantic inequalities. With arguments
  3 1 2 2 4096 0 1, or the same with strict kind one, it tests all
  4782969 affine two-value-coordinate choices with coefficients
  at most two, and permits any nonnegative real terminal row.
  The two-dimensional feasible angular cone is intersected using
  integer cross-products. There are zero survivors, with latest
  first failures 17 and 12, respectively. The overflow branch is
  fatal; it is never treated as a rejected candidate.
- util/scalar_ternary.c enumerates scalar affine recursions. Its
  arguments are radix, coefficient bound, maximum source, strict
  kind, offset and toy flag. At radix three, bound five and source
  bound 4096 it enumerates 1679616 candidates; the scalar proof on
  the native comparison page makes this enumeration unnecessary
  as a premise.
- util/parity_peak.c takes a maximum input and extra horizon. The
  inputs 1048576 with horizons 0, 1, 2, 4 or 8 reproduce the
  boundary-rank table. In this declared domain an orbit value
  within the at most 30 examined steps is bounded by
  \(2^{21}(3/2)^{30}+2^{30}\), below the 64-bit limit.
- util/finite_state_probe.c enumerates lengths 4, 8, 12, 16 and 20.
  Its parity-cylinder weights are exact integers \(3^a\), summing
  to \(4^k\). Integer joint counts are printed alongside display
  approximations; no asymptotic conclusion is checked.

The binary enumeration excludes the particular dimension-two,
coefficient-two suffix-cone instance regardless of ray count,
because every such cone certificate would give the tested
semantic rank. It does not exclude larger or unrestricted
matrix representations.
