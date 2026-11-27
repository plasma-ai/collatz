---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence
desc: "Exact binary minima, original banks, complementary inverses, canonical remainders and native affine controls."
tags: []
sources: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence/main.py
```

The declared dependencies are the repository's locked Python environment,
SymPy and python-flint. Integer and rational arithmetic determine every
obligation. All runtime checks remain active under `python -O`; the shared
Checker returns nonzero if any leg fails. No Lean or external service is used.

The default checks the complete finite domain: all binary residue words
through length 20 at 9/8, at 243/128 with and without its native coset, and
at 2187/2048 in its native coset; 60 complete ordinary-source parity banks;
18 nonlinear quotient examples; four single and complementary inverse
constructions and their primitive module remainders; and ten native rows
including 27, 837799, a long Mersenne source, three primitive short chains
and four actual 3x-1 or 5x+1 cycle controls. The involution grid has 1536
exact cases, and the two-scale substitution grid has 18.

The `--quick` mode recomputes minima only through length 12 and replays all
80 retained paths. All other checks are unchanged. Therefore quick mode
alone does not certify minimality for horizons 13 through 20. Allow several minutes for the full run.
The complete filed driver has been executed successfully at its full scope. The full enumeration uses depth-first
recursion and stores only minima, not the exponential word list.

The JSON files in `assets/` are exact mathematical inputs: minimizing
sources and their words, entire affine banks, rational polynomial
coefficients, all-prime denominator clearings, complete primitive contents,
Bezout coefficients and exact conductor bills. The driver reconstructs and
compares those objects; no stored success banner or approximate logarithm
is used as evidence. The algorithms in `util/` are author implementations,
not independent verification legs.

The general identities are carried by the proofs of L11597–L11599. These
checks have only the displayed finite scope. Changing-source minima cannot
exclude an infinite path of one source, and a finite 5x+1 trace does not
establish divergence. The cycle tests retain their actual affine carries.
No cofinal upper bound, BQ, GE exclusion or other infinite target is proved.
