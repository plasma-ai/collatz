---
name: research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence
title: "Evidence for useful rows and finite source ceilings"
desc: "Exact primitive witnesses, interval-certified ceiling inequalities, full native refunds and explicitly bounded finite censuses."
tags: []
sources: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# Evidence for useful rows and finite source ceilings

[[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/_index|..]]

[[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py|main.py]]: ...

***

From the repository root, using the declared environment:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py

The default checks every domain below. It uses one subprocess at a time
and normally takes a few minutes. The --quick option omits the normal
recurrence census and finite GE guard search, retaining all filed exact
counterexamples, strict ceiling inequalities and other checks. The
script exits nonzero on failure even under Python-O, using tools.Checker.
The complete replay passes the stated clauses; this is an author check,
not independent review of their mathematical reductions.

## Arithmetic and inputs

Integer, rational and matrix calculations use Python integers, Fraction
and python-flint. The three strict ceiling inequalities per native
ratio use160-bit Arb enclosures and require strictly positive lower
margins. SciPy linear programming only proposes cone candidates:
each positive relation and each separator is reconstructed and verified
over the integers. No floating infeasibility flag is accepted as proof.
BLAS and LP threads are limited to one.

Required exact witnesses are retained as mathematical inputs:

- assets/periods.json holds the six binary periods and their primitive
  cofactor vectors. The complete minors and gcds are recomputed.
- assets/interleaved_word.json holds the six recurrence channels, the48
  channel choices, the full1293-digit word and primitive quotient vector.
  Exact rank, recurrence, normalization and reduction bounds are recomputed.
- assets/cones.json holds two separating words and their integer
  separators, plus the positive rows for extended horizons. These are
  explicit certificates, independent of LP's choice of a particular optimum.

The seeds used in supplementary finite samples are literal inputs in
the helper modules. The rational zero fixture, native charts, exact
cutoffs and endpoints are explicit there and on their claim pages.
No required input lives in disposable storage. All generated states,
full affine pairs, contents, prices, valuations and logs are written
only under ignored output/. Cached successful output is never an input
to a fresh invocation: the dependent modules are rerun in order.

## Declared finite coverage

| Helper | Checked domain and limitation |
| --- | --- |
| finite_bounds.py | Three strict ceiling certificates; guard/conductor fixture;240 constructed-boundary identities;84 HNF/LLL kernel bases at k=4,8,12,16,24,32,48 and R=3k/2,2k,4k on four word families; four zero rectangles;79 nonzero cofactor sets; signed and quinary cycles and the q=2 control |
| native_guard.py |400 determinant/cofactor identities;300 finite odd-prime rank tests;40 sampled linear-complexity profiles;200 windows on the minimum native representatives of all GE words of lengths6 through14,155 guarded. Only finite implications are computationally checked |
| periodic_quotients.py | Six exact cyclic sections at k=16,32,48,64,96,128, complete primitive gcds and norm-two useful repairs; the last two disprove the specified4^k spanning bound |
| perturbations.py |16 complete length-5k native GE realizations at k=96,128;34 horizons, each held at its original; exact kernel bases and selected useful rows with full affine refunds |
| structured_rows.py | All8148 bounded-edit cases d,k=1,...,4,h=0,1,2; two one-extra-window repairs; the complete28-endpoint rational zero fixture and ordinary changed-source calibration |
| monotone_cones.py | Exhaustive words for k=1,2,3;2000 samples at k=4; explicit k=5 separators; complementary-period rows; all three ratio-aware repairs; same-original horizons11,12,15,20 on each of two extensions |
| normal_recurrences.py | Every normal binary length-2h prefix for h=1,...,10, its unique rational recurrence, binary extension through3h and unique nonzero-slope zero boundary at four ratios; excludes defective leading Hankel matrices from the census |
| interleaved_quotient.py | Strict primitive quotient witness at m=48,k=431,863 monomial remainders and all three native repairs; m=8,16,24,32 are calibrations without a proper-span conclusion |

LLL gives exhibited independent integral bases and upper bounds, not
exact successive minima. Counting cheap rows of such a basis is only
a lower bound for the cheap span unless a separate quotient certificate
proves equality. Only the interleaved and periodic quotient arguments
supply the stated exact lower obstruction.

## Logical bridge and limits

[[theory/models_computation/fixed_source_rigidity/L11301_finite_source_ceiling/_proof|The finite-ceiling proof]]
uses concavity to extend the two endpoint checks to every intermediate
order and monotonicity in Y to cover all smaller positive sources.
Its sign argument makes the checked finite inequalities sufficient for
the stated endpoint exclusions. The two enormous endpoint bounds do
not require enumerating their binary words.

[[theory/models_computation/fixed_source_rigidity/L11303_proper_short_span_obstruction/_proof|The quotient proof]]
uses the primitive nullspace vector and the exact monomial reduction
norm to classify every cheap relation. Its monotonicity obstruction
then follows from an explicit real root. These reductions are written
arguments at author standing; the programs do not certify them as
independent proofs.

The normal-prefix census finds no positive ordinary nonzero-slope zero
boundary through order10, but proves no general ordinary-source exclusion.
Finite sources may grow with the tested word. No successful check
asserts the uniform fixed-source estimate, all-shift constants,
native generation or occurrence on every forbidden orbit.
