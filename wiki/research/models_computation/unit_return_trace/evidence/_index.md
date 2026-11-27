---
name: research/models_computation/unit_return_trace/evidence
title: "Exact evidence for integer-height unit returns"
desc: "Complete finite construction clauses, rational certificates and explicit limits."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Exact evidence for integer-height unit returns

[[research/models_computation/unit_return_trace/_index|..]]

[[research/models_computation/unit_return_trace/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/unit_return_trace/evidence/main.py
uv run --no-sync python -O wiki/research/models_computation/unit_return_trace/evidence/main.py
~~~

The default invocation runs every declared clause. `--only` explicitly selects a proper subset and must not be reported as the full evidence. The implementation uses Python integers and `Fraction`, plus a C++17 compiler available as `c++`. No packages are installed and no external or private input is required. Runtime is ordinarily a few minutes, with less than 4 GiB memory; exhaustive finite graph construction uses one thread. Outputs and the compiled executable go only into ignored `output/`.

## Clauses and coverage

- `native_complex`: enumerate every stable and native state on the six positive fixtures, construct all weighted edges and their unit images, and check every polynomial boundary equation and lattice trace. Two reversed negative-cycle networks are also checked. At height cap one, enumerate all exponent vectors for dimensions at most three; in larger dimensions check zero, all-one, unit, and complementary-unit corners. The general height quotient is warranted by the written split-complex proof, not by an unreported exhaustive large-height matrix. Compute every nonempty face subset at the actual cleared-return maximum height.
- `binary_prefix` and `prefix_glue`: full cubical boundaries and maps on the five small positive fixtures, with both cleared rational returns. Replay all actual binary-level events of the threshold-10 return (1,698 firings); its whole cubical matrix is not materialized.
- `halving_counterexample`: replay the retained 26-site witness, its exact legal odometer and all balances. No search is needed.
- `cartier`: exact normal forms, composition and generator semilinearity on all stable basis states of the eight main fixtures; powers through eight. Check 34,064 adjunction pairs on the small positive fixtures. The negative fixtures use their reverse normal forms, as a control rather than an extension of the positive theorem's hypotheses.
- `binary_boundary`: raw anchored trajectories, the unanchored dyadic counterexample, and all reverse execution levels of both negative-cycle controls.
- `raw_core`: enumerate all 2,767,222 raw states over nine fixtures in C++, using only the displayed integer raw map. Then recompute rational coordinates of every periodic state in Python, test the lattice classification, the first twelve traces, and anchored hit times. The ninth fixture is the noncoprime counterexample \(Q=(6,2)\).
- `relative_pairs`: explicit relative boundary maps and mod-two Betti matrices on the five small positive fixtures; 7,148 chain-map checks. The integral homology assertion rests on the written long-exact-sequence argument. Replay all returned endpoint levels, including cleared rational inputs, threshold 10 and reverse sign controls.
- `window_rank`: rebuild the cyclic-window row vectors named by `assets/window_rows.json`, verify the stated prime and ranks \(1,2,\ldots,512\), and test the repeated-word reduction on three block lengths. The written asymptotic reduction and circulation-space upper bound connect these finite ranks to the quantified theorem.
- `height_certificate`: independently rebuild all 2,047 integer difference rows, clear the rational weights in `assets/height_weights.json`, check strict positivity and an exactly zero weighted sum, and certify rank 12 modulo 1,000,003. It also checks every control's feature balance. No floating-point optimization is part of verification.
- `dirichlet`: build the odd-state graphs at exactly heights 255, 1023, 4095 and 16383, separate terminal from upper-boundary exits, and construct the integer boundary correction when acyclic. Both production-five cycles, both minus-sign cycles and the threshold-10 closure remain internal cycles. No larger-height conclusion follows.

Every theorem check uses an explicit failure operation, so Python optimization cannot remove it. The shared `Checker` reports each complete clause and returns a failing process status if any obligation fails.

## Exact inputs and provenance

The fixtures are the displayed literal integer thresholds; their odometers are solved afresh. `assets/halving_counterexample.json` contains the complete exact witness discovered by closing a finite production-three trajectory with an even threshold. Its search history is immaterial: the verifier checks all hypotheses and the failed conclusion directly.

`assets/window_rows.json` lists the integer words giving independent cyclic-window differences for each width. The verifier reconstructs and reduces those rows, rather than trusting stored ranks. `assets/height_weights.json` contains a proposed positive rational dependence, obtained by finite linear feasibility and rational reconstruction. Its retained role is solely as an exact input to the pure-integer verifier. These are author-derived certificates, not independent reviews. No cached output is evidence.
