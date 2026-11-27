---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/evidence
desc: Exact finite checks of weighted detectors, affine cut roots, closed antichains, transported intervals, coupled endpoints and literal controls.
tags: []
sources: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T16:42:13Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py
```

The default run checks both separated-detector words and all eight control inputs,
all proper-length record comparisons, every integer lift row, full ranks,
the finite residue correlations and real windows, exact return corrections,
transport failures, constructive semigroup representations, and the centre
denominator mask. It also checks the pair-history tables and failed
crossing-only suppliers on the small fixture, ordinary carry lifts, three six-run
examples, and every odd vertex at most 100001 for offsets at most 199
prime to six. All inequalities deciding a mathematical claim use integers
or rational arithmetic. Switch-quality logarithms are descriptive only.

The small cases and expected outcomes are retained in
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/assets/_index|the
input description]]. The larger word is read directly from the existing
adaptive-arity input; there is no cached success dependency. Runtime is
normally below four minutes and memory below 2 GiB. The checker depends on
the repository's Python evidence API and the standard library. It has no
reduced quick mode and retains its obligations under optimized Python.

The closure module additionally reconstructs the six words in
`assets/closure_words.json`. It checks the complete at-scale rectangle
domain of the mismatch counterexample, its affine repair and open lift,
the binary and complementary exact zeros, all possible repeated-pair
representations of the thirty-state word, and 25599 repeated-block
instances. It checks the finite power-gap range 1<=l<=127 and the
two exact tail-induction inequalities; it does not verify Rhin's input.

For the threshold constructions it checks every one of the 242630
phase/window intervals in the 1277-state counterexample, all 900 short
windows and all 46665 pair differences of the 306-state patch, the
claimed outside-class conditions, the ordinary endpoint patches, and
the exact coupled repairs. It also checks the 2380 quadratic products
on the small fixture, an affine sign-test failure at every anchor,
and the large tuple's matching-versus-collective valuation gap.

Two other existing inputs are read by path rather than copied:
`wiki/research/g0_cycles/integer_cycle_divisibility/evidence/assets/spacing_controls.json`
supplies the 46-state word through its `far_all_pairs` parity word;
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`
supplies the 306-state base word. To obtain Z, swap positions
(155,147), (149,145), (185,135), (154,183), (184,173), in that order.
Every input is reconstructed into literal shared-value rows.

The affine module reads `assets/affine_words.json` and reconstructs both
15601-state excursion words and the 63-state ordinary-prefix shadow.
It checks the three explicit six-value cuts, the mixed-sign rectangle,
collective residues, and the amplified residues from actual literal
windows. It checks 335130 balanced-simple root cases: spans 1 through
6, exponents in {1,2,3}, both endpoints supported, first sign +1,
for (m,d)=(3,1),(3,-1),(5,1),(3,5),(3,59). Both counterexamples
to dropping the coefficient hypotheses are also checked.

The complete 18-subset count for the 36 interior ordinary values is
recomputed by inclusion/exclusion dynamic programming. Each occupied
cardinality/sum state also carries its minimum and maximum integer-scaled
affine slope. This verifies the 3242308-point fibre at sum 10014 and
its whole real width; it does not sample the fibre or read a stored count.
The constant-block example, literal root continuation, offset-q clearing,
cross-boundary pair and reanchoring coefficient identity are checked too.

The continuation table uses a precisely limited selector. Sort the lowest
min(K,100) actual vertices by value, enumerate their distinct triples,
and group by the separate one-edge incoming and outgoing exponent
histograms. Within each group sort by the sum of the exact 24-bit
floors of its values, with the phase tuple breaking ties. Compare adjacent
triples. Their form has modulus M=2^(min outgoing exponent+1)*3.
A floor gap at least M*2^24+3 is discarded; otherwise use exact
common-denominator integers to require |F|<M. Cancel common positions
and remove duplicate forms up to overall sign. No selected inequality
uses floating arithmetic. This specifies the 10236 cuts on the nine
words in the table; it is not exhaustive over all cuts or all triples
outside the stated vertex window.

For every selected form the checker recomputes its affine coefficients
at the support following the longest cyclic gap (first gap on a tie),
then propagates its root through the literal word. All 1662 positive
integral roots also pass their amplified incoming and outgoing residue
corridors. Every anchor of all eight literal integer controls is accepted.
No search output or cached success report is an input to these checks.

The coupling module reads `assets/coupling_words.json`. It reconstructs
seven collective or unequal-weight certificates on the ordinary-prefix
words from seeds 573, 903, 3073 and 2043. It checks the exact all-anchor
slope and determinant recurrences on the four retained pairs and the
zero-value branch on literal integer controls.

For the ordinary-31 prefix it enumerates every subset of sizes one to
three among phases 1,...,36, grouped by separate incoming and outgoing
histograms and ordinary sum. Exact slope extrema test every neighboring
level pair, giving 7806 subsets, 5538 levels, 1308 collided levels,
2296 adjacent level pairs and no negative derivative. Common support
may cancel; the smaller simple cut is already included in the domain.

The two long rational sources are rebuilt from a 37-row ordinary prefix,
a tail length and a last exponent. Their affine tail formula proves
closure without materializing thousands of large rational vertices.
The checker verifies the strict one-sided bound, positivity, primitivity
by the unique last exponent, exact word dimensions, odd prefix
numerators, the valuation guaranteeing every exponent-one tail row,
the weighted slope repair and the unit-constant completion. The same
constant identity is tested on all eight literal controls; three offset
clearings lose strictness at the exact stated modulus. The zero-input
complement equals its boundary, as required. This leg normally takes
less than two seconds and adds no external dependency.

This is author-run finite evidence for the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|weighted
threshold argument]]. It does not prove the uniform supplier, and it does
not award independent verification to any of L2580 through L2595.
