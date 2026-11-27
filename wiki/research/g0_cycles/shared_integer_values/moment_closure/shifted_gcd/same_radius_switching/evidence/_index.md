---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence
title: "Exact same-radius evidence"
desc: "Replay inputs and explicit failure checks for adjacent sources, failed suppliers and complete rational control constructions."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T21:53:04Z
---

# Exact same-radius evidence

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py|main.py]]: ...

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The required checks use exact integer and rational arithmetic; the separately
labeled FFT output is numerical only. Expected runtime is a few minutes or
less; no reduced mode is needed. The run checks:

- Full actual-K contexts at radii one through three, the 844-bit A-to-AAA
  lift and changed-offset next carries 0, 1, 2, with complete future inputs.
- Adjacent wrap coprimality, the one-fifth source filter, the raw wrap
  coboundary, and native 3x−1 and 5x+1 cycles.
- Recursive exact primality certificates and the count congruences;
  the retained 3615-bit period count is checked using directed 7000-bit
  rational logarithm bounds, without constructing its huge powers.
- The compressed minimum-only counterexample, its all-phase square
  payment, the relaxed-coefficient two-cycle and the 60-letter deletion
  counterexample; finite small-offset searches are only hypothesis tests.
- The finite constants, modulo-seven distributions, probability sums and
  overlap/disjoint counting controls used by L11907.
- Every phase, valuation and closure of the complete 1020-letter rational
  control. It does not meet the large theorem's height hypothesis.
- The two complete difference-control recipes, including the exact
  H1=2^64 mechanical counts with directed 512-bit logarithm bounds.
- The offset-five to offset-seven least-source control, primitive versus
  imprimitive rotation counts, and the exact native coast embedding rows.
- All 210 unchanged-boundary pair responses of the retained 22-letter
  reference interchange, including both signs at full radius one.
- The endpoint valuations on 8,533 toy and 574 actual-slope pairs; all
  33 nontrivial free-block completions of three changed-offset ordinary
  controls at radii three, four and five, retaining both least sources
  and their complete futures; the exact factor-seven cancellation and
  minimum-coordinate comparisons.
- Sixteen complete padding references with both neighboring contexts,
  exact reduced denominators and real-error comparisons; the seven-adic
  valuations for thirteen repeat counts; the five-multiplier control.
- Exact integer residue distributions for (m,n)=(19,12) at primes
  20231 and 151903. The printed FFT triangle errors are explicitly
  numerical diagnostics without certified rounding bounds.
- All 48 recursive Lucas certificate nodes for the five prime factors
  of the actual C; the complete A^E B^E word modulo each p^3, retaining
  the exact joint exponent E and verifying v_p(D)=v_p(S)=2.
- The count-filter correction at p=6216499 and the two complete words
  of counts (2376,1557), including the actual offset's paid valuation.
- All 66,126 coprime-count binary profiles of lengths 2 through 16,
  all 933,614 declared interval profiles through length 60, 293
  positive-closing three-jump words through length 40 and 47 exact
  integer resultants through length 17.
- The unit-jump family at n=2,4,10,100,1000, the full-divisor failure
  of count reduction for 000011, and the balanced five-multiplier control.
- Three globally minimal reference witnesses at two explicitly changed
  offsets, including both least CRT sources, both integer coordinates,
  all prescribed future inputs and the first unprotected mismatch.
- The complete phase-three and phase-four reference candidates at
  changed c=d0(00101), including gain and loss of a factor nineteen
  and the exact coordinate-change ratio greater than 137.
- Thirty complete localized changes of tripled words with base lengths
  2,3,4,5,6,9,12,17,25,40, retaining full divisors and actual-C
  reduced denominators. The symbolic bound, not this finite sample,
  proves their universal restricted-class conclusion.
- All 396 declared adjacent-radius squares, full closing residual gcds and
  non-nested prefix comparisons; 56 native squares, including 46 zero squares.
- The exact escape constants and positive margin, the 3379-bit ordinary
  physical finite source, its additive-error counterexample and affine reset.
- The floor-sum helper against 34216 small enumerations, and primitive-ray
  reconstruction against 188213 separate direct enumerations.
- Every complete word at radii 0 through 3 with one, two or three appended
  future inputs: 2380 contexts, including all intermediate zero-carry tests
  and the full odd-offset intervals through C and through b-a.
- All 24 transient primitive one-edge rays below b-a in this domain, their
  exact sources, allowed odd scales, and the first failed future valuation.
- Four complete changed-offset cyclic controls, 14 adjacent primitive-source
  identities and 68 native reconstruction checks. No actual-C entry ray is
  present in the tested finite lattice domain.
- The all-edge reachability scope check at radii 0 through 5. No periodic
  radius-six/seven census is required by this entry point.

`assets/arithmetic_witnesses.json` holds the prime certificates, exact
counts and error intervals, 60-letter deletion word and changed-offset
reference control. `assets/word_witnesses.json` holds the 1020-letter word
and the compressed large-height difference recipe. These inputs are
checked by their mathematical properties, not by hashes or cached success.
`assets/reference_witnesses.json` retains the complete reference words,
changed ordinary offsets, extra-cancellation residuals and finite counting
inputs for L11910–L11912 and the fixed-source scope analysis.
`assets/selection_witnesses.json` retains the recursively checked prime
certificates, the joint exponent, the three complete minimum-reference
words and all thirty localized-change words. Changed offsets are
reconstructed exactly as D/gcd(D,S) from their source words. SymPy is
used only for the finite exact resultant checks; the primality certificate
verifier uses integer modular arithmetic. The global reference minima
follow from the proved binary divisibility floor and its exact attainment,
not from a bounded search or cached success output.
The helpers in `util/` share explicit `Checker` failure guards, including
under Python optimization. NumPy is used for the finite integer histogram
and its separately labeled numerical FFT. No output files are required.

`assets/source_path_witnesses.json` holds the finite complete-path counts and
exact transient-source witnesses. The source-ray checker recomputes each
complete context, independently compares floor counts with convergents, and
checks every intermediate source. The lifetime checker reconstructs the rays
again and verifies the exact failed inputs and scale restrictions. The saved
counts are comparison data, not a cached success certificate. The helpers
`source_contexts.py`, `source_rays.py`, `source_lifetimes.py`,
`source_compatibility.py` and `source_native.py` implement these declared checks.
Each test case keeps its offset fixed along the entire path.

The logarithm enclosure uses
ln((d+1)/(d-1)) = 2*sum_(k>=0) 1/((2k+1)*d^(2k+1)).
Each scaled summand is rounded down; the upper endpoint adds one unit
for each rounding and a rigorously bounded tail. Exhausted continued
fraction precision is not treated as a zero closing error. The retained
counts are checked directly, so their discovery search need not repeat.

**Coverage.** The mathematical proofs of L11906–L11920 remain separate
from the finite tests. The enormous word in L11907 is defined by a proved
nonempty finite selection rule. The L11908 word is specified by complete
counts, a mechanical-word formula and repetitions. Neither is claimed to
be expanded here. Passing the checks asserts no universal ordinary-cycle
exclusion and grants no independent verification tier.
The escape estimate itself is not a tested theorem: L11920 is a conditional
consumer with explicit period, minimum-height and distinct-source lifetime
hypotheses. L11919's all-radius characterization does not turn its finite
exclusions into a uniform lifetime bound.

## Full source-payment checks

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/_index|full source-payment evidence]]
has its own complete entry point for L11928–L11933. It reuses the retained
context helpers here and checks the guarded landing lattice, paid block
rank, full numerical gcd and actual-source normalization witnesses.
Its additional source is retained here as `assets/paid_finite_source.json`.
The checks remain finite and grant no universal source-lifetime bound.

## Optional discovery probes

`produce.py --mode analog` retains the finite positive-three analogue
search: exponents (5,3), (8,5), (10,6), (13,8), (16,10), (21,13),
(24,15), odd offsets prime to three below the displayed coefficient
floor, with the explicit per-family caps in the program. The minimum
bound is 2^min(18*s0,300). It enumerates exact dyadic classes; exhaustion
of the continuation limit raises an error, never a certified exclusion.

`produce.py --mode structured --max-length 300` retains mechanical,
two-run and three seeded arrangements at each of the two largest
positive-closing counts. These are discovery probes for stronger
small-offset floors, not premises of the current proof sketch. Their
failure to find a counterexample would not prove a uniform floor.

For either command, use the same repository-root `uv run --no-sync python`
prefix and the path of `produce.py` beside `main.py`. The explicit
`--smoke` option reports reduced coverage. Output is written only under
ignored `output/`; it is not a retained success certificate. The required
`main.py` does not rerun these inconclusive searches.


The range and escape modules use exact integers, Fractions and an mpmath
interval enclosure of log2(3). source_census.py checks all least complete
sources through radius seven, separately replays radii zero through five,
and certifies the period exponent 3254 from 24000-bit interval endpoints.
It supplies a finite range premise, not uniform lifetime. lift_checks.py
checks the exact future digit, 4680 complete decoupling comparisons,
physical-source minima through length ten, the numerical interfaces and
the commissioned lift/carry and native controls. induced_returns.py checks
1737 positive-closing words through length ten, including 142 primitive
narrow cases, and recomputes the ordinary source retained in
assets/induced_return_source.json. That asset contains the complete past,
future, ordinary source and physical u; it is an exact witness, not a
cached success report. offset_probes.py checks the finite offset domains
specified in the escape-supplier argument. None proves the open uniform
small-offset or lifetime suppliers. All guards use the shared Checker
and remain active under Python optimization.
