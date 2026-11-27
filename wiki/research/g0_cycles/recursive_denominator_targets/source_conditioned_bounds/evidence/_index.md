---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence
desc: "Exact replay of primitive sparse sources, full-gcd targets, conditional near-transition certificates and finite native controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T12:20:12Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/main.py|main.py]]: ...

***

This is finite author evidence for L12352–L12359 and the
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|source-conditioned sketch]].
The uniform statements require the written proofs. No ordinary-source
coverage, independent review or proof of L526 follows from a finite test.

## Reproduction

From the repository root in the prepared environment:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/main.py
```

The full replay takes several minutes. It uses exact Python integers and
`Fraction`, with `tools.Checker` and explicit exceptions that remain active
under optimization. A failure returns a nonzero exit status. The optional
`--section sparse`, `--section selection` and `--section survey` are partial,
disjoint sections; their union is the default full coverage. There is no
quick mode. Computed output goes only under ignored `output/`.

## Required inputs and provenance

- `assets/native_cycles.json` supplies 9449 found positive 3x+c cycle records,
  specifying $c$, minimum, word, $K$ and $A$. Their discovery bounds were
  odd $c\le3000$, $3\nmid c$, odd starts at most 20000, walk length 4000
  and height cutoff $10^{40}$. The replay verifies every record but does not
  infer census exhaustiveness from this discovery process.
- `assets/near_floor.json`, `near_long.json` and `near_stress.json` give
  actual-prefix witnesses with paid source charts and literal state lists.
- `assets/colored_retained_divided.json` and `colored_stress_divided.json`
  specify 211 opposite-residue certificates by exact source indices and
  paid dyadic heights.
- `assets/graph_long_rank.json` and `graph_long_dyadic_rank.json` specify
  every chart, state, actual exponent and error on the two found circuits.
- `assets/quotient_retained.json` and `quotient_stress.json` specify each
  one cut, complete run length, paid quotient and any actual near prefix.
- `wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json`
  is the canonical set of 206 retained denominator classes in 77 cells,
  including all 38 repeated presentations. The source list, not a success
  field in a fixture, defines the retained test domain.
- `wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json`
  defines the exact 306-letter stress source. Its native phases and all
  source parameters are recomputed from the word.

The other finite words and formulas are explicit in `main.py` and `util/`.
No scratch file, private path, stored success receipt or external service is
needed. Witness fields are checked by reconstruction and fresh searches;
JSON lists and tuple-valued search indices are compared after serialization.

## Coverage and independent arithmetic paths

The sparse section constructs both large words from their masks and also the
small primitive zero-norm word. It compares the rational geometric formula
with a literal whole-word numerator recurrence, replays every source and
target phase, verifies least periods by KMP, and computes the complete gcds
and original ranks. It checks the fixed constants and rational endpoint
bounds of the uniform contraction proof. It does not enumerate an infinite
family as a substitute for that proof.

The selection section reruns the retained and stress searches, then separately
reconstructs every saved colored, quotient and graph certificate in
`certificates.py`. It composes all graph errors to the complete seam and
separately tests actual target admission at the original forcing. Thus a
marker circuit with nonzero errors cannot be reported as an actual native
return. The full unscaled graph is exhausted for lower excess, and every
eligible unscaled pair seed is tested for the stated half-minimum prefix
failure. Found full-rank graph circuits are not claimed optimal.

The survey section replays all found native cycles. For each of the 22 binary
records it enumerates the complete fixed cell from an exact minimum bound,
without a walk height cutoff. A separate numerator-residue dynamic program
counts all admitted positive compositions and agrees with the sum of
primitive periods of the enumerated cycles. It also completes the specified
$c=355,(K,A)=(17,27)$ cell. The displayed minimum-bound diagnostics only
identify where a minimum search can be completed; they do not turn a prior
height-capped census into an exhaustive one.

All binary necklaces in the four declared norm cells are enumerated.
Their full-algebra multiplication determinants are computed by exact Bareiss
elimination. The coprime cells also use an independent Kummer-coordinate
matrix. The coprime-only routine has a runtime guard against noncoprime
counts, so optimized Python cannot silently overwrite coefficients. Zero
norms are retained as zero rather than fed to a factor-stripping loop.

The nine native controls, the excluded $22$ boundary, the $22$ versus $13$
admission counterexample, and the native near-base artifact are checked
explicitly. These checks do not establish any uniform ordinary selection
hypothesis.

The survey also exhausts all lower-block-count positive necklaces in the two
coprime cells $(13,21)$ and $(14,23)$. It first checks six-free norm
divisibility, solves the rational multiplication system for every surviving
pair, tests coefficient denominators for powers of two and three, and
multiplies every accepted quotient back. This is a complete finite
$\mathbb Z[1/6]$-multiple test, without a coefficient-height cutoff; it
provides no random-distribution premise.
