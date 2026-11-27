---
name: research/g2_native_remainder/height_suppliers/evidence
title: Exact height-supplier evidence
desc: Replays ordinary and rational witnesses, finite clock and shadow-price banks, complete periodic certificates, and both conditional consumers with exact arithmetic.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# Exact height-supplier evidence

[[research/g2_native_remainder/height_suppliers/_index|..]]

[[research/g2_native_remainder/height_suppliers/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_native_remainder/height_suppliers/evidence/main.py
```

Allow a few minutes for the full default run. `--quick` reduces only the
exhaustive clock-price depth from eighteen to fourteen and the exhaustive
shadow-height depth from twelve to ten; all retained witnesses, consumer
tests, and periodic certificates are unchanged. The entry point uses
`tools.Checker` and `tools.evidence_parser`. Integer and rational comparisons
decide every obligation; no numerical optimizer or floating-point acceptance
test is used. Explicit checks remain active with Python `-O`. A failed
obligation or a required search that does not close exits nonzero.

The mathematical owners are the
[[research/g2_native_remainder/height_suppliers/_index|supplier argument]]
and its [[research/g2_native_remainder/height_suppliers/controls|controls]],
with the precise claims L9141 through L9146 linked there. All retained
proofs are author-recorded. This evidence is neither independent review
nor proof of an infinite ordinary-source supplier.

## Exact inputs and their roles

`assets/native_words.json` holds thirteen selected ordinary words, their
originals and exact minimum heights and denominators; twenty-four
300-block facet words; one further 300-block nonlinear-clock witness;
the positive 96-block rational control with its reduced numerator and
denominator; and the zero-lift word. The checker reconstructs the sources
and properties from the words and compares the retained values. A saved
success flag is never consumed.

The selected bank consists of both two-symbol switches, the fifteen-block
zero-lift word, a forty-block input selected by a width-256 search for many
output zeros, its 96-block continuation, and eight specified 300-block
words drawn from the facet bank. The rational control comes from an exact
two-dimensional lattice reduction of its residue class. The source words
and exact rational suffice to replay the counterexamples without repeating
their discovery. These selection procedures imply no exhaustive coverage
of the longer lengths.

The three-slope check also reads the existing 544 ordinary witnesses at
`wiki/research/g2_native_remainder/evidence/assets/targeted_hb_cases.json`,
resolved relative to this script. Their scope and construction are documented
in the [[research/g2_native_remainder/evidence/_index|original evidence owner]].
All required inputs and code are in the corpus; no private file, cached
run result, network input, or machine-local path is needed.

## Checked clauses

- **Literal sources and clocks.** `util/native.py` constructs the least
  positive source by exact parity lifting and replays each prescribed
  native letter. Remainders are positive smaller ordinary integers.
  All zero comparisons use the matched indices below $7(N-1)$.
- **Three finite clock prices.** The default enumerates every prefix
  at lengths two through eighteen, 524284 total, and all 544 retained
  longer inputs. At slopes $4/5$, $5/6$, and $6/7$ it checks
  $2^{2|bV-aU|}\le r^b$. A traversal count detects missing words.
  This supports finite CC instances, not an all-length theorem.
- **Exact concave facets.** `util/concave.py` computes the least budget
  using an exact hull with successively added facet inequalities, with
  an explicit failure on exhaustion. A separate cubic enumeration gives
  the same value on 180 deterministic arrays. The returned budget must
  pass the direct hull feasibility test, and a smaller budget must fail.
  The twenty-four ordinary facet words have twelve lower-endpoint and
  twelve lower-secant active constraints.
- **Nonlinear gain and the depth consumer.** Sixty deterministic
  300-block ordinary sources test the same original price; twenty
  improve strictly over every affine fit in the specified slope range.
  The retained strongest witness reconstructs its exact hull and both
  half-integral minima. Eighty arbitrary finite formal words and one
  growing-run word have explicit $(01)^\infty$ source continuations.
  An analytic bound covers their entire transformed output tails; 33179
  source pd anchors test L9141's envelope bound. No ordinary realization
  of these formal words is inferred.
- **Local failures and correlation.** The zero-lift witness recomputes
  the equal original and exact budgets 11 and $73/5$. Eleven paired
  fourteen-block sources check that first source difference $j$ gives
  source valuation $7j+2$ and first output parity difference $7j-5$.
  Sixty chunks of the two-sided clock control give 27630 matched zeros;
  its infinite conclusion rests on the analytic argument in the controls.
- **Positive rational price failures.** `util/prices.py` replays the
  positive bounded-real-height cases at lengths 40, 80, and 160 and
  their exact minimum errors. It also replays the retained 96-block
  rational and the precise failing zero pair. The candidate product-height
  repair is tested only on these inputs. The ordinary 28/14 control
  is followed into its exact cycle. Negative forcing and the five
  multiplier remainder sign are checked separately.
- **Periodic theorem certificate.** `util/periodic.py` tests 150
  repeated-word norms, then reconstructs both rational switch cycles,
  their transients, lengths, one counts, and zero-clock extrema.
  It replays every remaining boundary length in the proof of L9145:
  phase 01 at lengths two through eighteen and phase 10 at two through
  ten. The analytic norm and congruence argument is the bridge from this
  finite certificate to all alternating lengths and all positive lifts.
- **Illegal and repaired clocks.** The opposite-tail shadows are followed
  alongside their one actual ordinary output. The checker records exact
  disagreement times and clearing quotas on both switches and the long
  word; it fails if a required quota search is exhausted. The suffix
  selector replays the repaired clearing time 470 within precision 665.
- **Finite joint-height supplier.** `util/selector.py` enumerates all
  8188 prefixes at lengths two through twelve and all suffix periods
  for each, checking both the minimum denominator and minimum full height
  against the original. It independently replays the selected rational
  source and actual output words on the thirteen longer inputs. The
  forty-block square-root-price failure includes the factor 115.
  These tests leave L9143 open.
- **Conditional shadow consumer.** `util/audit.py` checks all four
  denominator-13 exceptions, every binary period of lengths one through
  eight (510 words), and 282 adjacent shadow pairs from three specified
  96-block ordinary sources. Their 110 actual shadow changes exercise
  the rational separation estimate. Four aligned all-one intervals are
  checked with both the local height and the larger original height,
  explicitly exercising both count-deficit branches. All thirteen
  selected sources also check the reduced integer determinant and the
  constant-tail carry identity. These finite implications do not assert
  the consumer's infinite bounded-height hypothesis.

The driver writes no persistent output. Its finite probes support the
scopes above; the claim proof pages carry the noncomputational arguments
and the two universal suppliers remain explicitly open.
