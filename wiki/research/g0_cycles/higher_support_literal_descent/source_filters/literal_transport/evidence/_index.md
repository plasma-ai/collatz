---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence
desc: "Exact literal transport, finite-lap repairs, matrix counterexamples, source-first decoder boxes, and complete bounded-carry native control cells."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:31:59Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence

[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py|main.py]]: ...

***

This evidence belongs to the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/_index|literal transport argument]]
and supports the finite examples and boundaries of L2541 through
L2548. Their general conclusions have written proofs. All standing
remains author-recorded, tier 0.

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py
```

The default runs every group below, normally within a few minutes.
It uses Python integers and `Fraction`, plus SymPy exact QQ polynomial
inversion from the repository environment. It writes no files and reads
only its local assets. No floating optimizer, discovery log, cached
success output, private artifact or external service is a premise.
Every obligation uses the shared Checker and explicit failure; the
same checks run under `python -O`.

| Group, selected with --only | Checked scope |
| --- | --- |
| filters | All cuts and eligible proper common divisors of the five explicit source words; all 43 retained nontrivial divisor returns; moving-cut equations and divisor periodicity; complete six-word (3,5) obstruction, including native offset 59. |
| blocks | Coprime 17-to-3 closed source relation; unbalanced exponent-range counterexample; all 2509 blocks with length at most six and total at most twelve; three paired-edit witnesses; complete nonwrapping, disjoint one/two-block full-D searches with block lengths two through six. |
| controls | Every positive word in the same-count cell of each declared native ordinary control, with all valuations, conductor, positivity, nontriviality and original primitive rank checked; negative controls fail positivity. |
| convolutions | Six exact word/carry certificates, including both failed and repaired 79 arithmetic tests and joint cancellation at seven; all convolution and affine rows; full state closure; finite crossing corrections at the two boundary cuts; target rank; entire-D denominator and congruence tests. |
| rounding | Four explicit dyadic rays, exact continuous margins, exact sufficient error thresholds, first literal rounding and the complete distinct common-scale states for each retained ray; no continuous-ray coverage claim. |
| lap-repair | One-atom finite-lap repairs on the unrepaired primitive-102 and primitive-174 certificates; every window and affine state; native self-return controls, compact 115-to133 dyadic projection, conductor failures at 3 and 7, and the retained period-fifteen return. |
| window-algebra | Exact self lines, distinguished left congruences, Smith factors and polynomial nullities on the declared native and rational controls; primitive singular ABBA example, extra modular mode, and native nullity two. |
| window-search | All 35 retained proper-period target words times 1366 carry permutations; all lower-rank positive same-count words on the six positive native controls; separate cone, full-D, other-prime and actual-conductor tests. |
| decoder | Full support-at-most-four integer coefficient boxes on the eight stated sources; the retained five-coefficient factor box; independent decoding of the positive eight-phase repair and an ordinary offset-101 height-increase counterexample. |
| carry-height | All 8! canonical label permutations at every rooting of the eight-phase target; its source-rotation control; every positive same-count target and all carries in {0,1,2} on the native controls, rational 223, and mixed eight-phase source. |
| source-algebra | Sixteen conductor certificates at all coefficient-local prime powers, six retained projections, the prime-only repetition counterexample, formal quadratic propagation, pointwise defects, and complete degree-two/three product-resonance counts on the fifteen-phase source. |
| source-windows | Complete declared one-coordinate and two-coordinate self-line subfamilies with ratios 2^h*m^c, -A<=h<=A and -9<=c<=9; exact positivity, smooth cores, label decoding, conductor and rank. |
| arithmetic-seeds | All declared quadratic product differences with and without one phase-gap correction; nearest conductor/dyadic CRT with h=0,...,24 on ten sources; all three explicit source-expression witnesses, transient edges, seams and original ranks. |
| seed-orbits | Formula/direct-CRT comparison on 6156 signed parameter triples; complete all-height native-control and eight-phase seed families; a marked partial fifteen-phase saturation with 4980 pairs excluded by its modulus cap; complete finite literal hulls of the original CRT seeds. |
| cubic-seeds | First genuine cubic resonance on all ten sources; the three-choice sequential correction with h=0,...,64; simultaneous correction representing every bounded odd numerator; full literal bounded graphs and exact accepted target witnesses. |

`--quick` omits the complete full-D block searches and the rounding
group, the decoder coefficient boxes, all but one eight-phase target
rooting, and the new full word/carry cells. It retains the paired
witnesses, filters, original native cells, six convolution certificates,
finite-lap repairs, matrix invariants, complete lower-rank window search,
and compact decoded and height counterexamples. It does not certify
omitted counts or the all-rooting minimal-span conclusion. The five source
arithmetic groups retain their full declared coverage even in quick mode.

## Inputs and limits

`assets/convolutions.json` supplies complete source and target words,
carries and asserted scopes. Coefficients are reconstructed by exact
polynomial inversion and every original equation is then checked.
`assets/paired_edits.json` supplies actual source words and two edits,
with expected target and maxima; the target is rebuilt from the source.
`assets/divisor_returns.json` supplies the five source words and
successful cut/correction/shift/target inputs. The checker replays
these choices rather than redoing discovery or claiming first-hit order.
`assets/rounding_rays.json` supplies exact dyadic rays, label assignments
and first-rounding carries. Its threshold and sign claims are recomputed.
The common-scale sweep uses exact row thresholds and checks every
resulting state, factoring out a common whole lap.

`assets/window_counts.json` declares the exact expected counts and source
domains of the coefficient and bounded-carry searches; the checker reruns
each search rather than reading a success record. `assets/algebra_expected.json`
pins exact matrix invariants on the source words stated there, reconstructed
from those words. `assets/lap_expected.json` pins the split positions,
support sizes, denominator factors and dyadic grid exponents of the
deterministic lap recipe. The large words and carries remain in
`assets/convolutions.json`; no duplicate private inputs are used. Compact
exact vectors and native counterexamples are stated directly in the local
helper modules and mathematical pages. The program writes no files.

`assets/seed_domains.json` declares exact finite search counts, complete
control seed sets, and canonical simultaneous-correction witnesses. Every
corresponding domain is regenerated before comparison. It is not a saved
success result. `assets/arithmetic_returns.json` supplies two quadratic and
one genuinely cubic source expressions, exact transients and literal target
cycles. The checker reconstructs the source from its word, evaluates each
expression, follows every edge and checks closure and primitive rank. The
source words and coefficient bounds are explicit in `util/seed_probes.py`,
`util/cubic_probes.py`, `util/seed_orbits.py` and `util/seed_hulls.py`.
`util/seed_checks.py` checks their declared coverage through the shared Checker.

Native control words and parameters are explicit in main.py: 3x-1
through 5 and 17; 5x+1 through 13 and 17 and its least cycle 14;
negative 3x+1 controls; and the ordinary offset-59 word 121213.
The legitimate 115-to133 native return is required. No coprime control
is treated as passing merely because no divisor filter applies.

Finite failures apply only to their declared domains. A rational
source with gcd G smaller than D does not satisfy the ordinary input.
The checker proves no existence theorem for a least hypothetical
ordinary source and no whole-pillar claim.
