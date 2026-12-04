---
name: research/models_computation/unit_return_trace/word_boundaries/evidence
title: "Word-boundary evidence"
desc: "Exact formula inputs and rerunnable phase, strip, radix and rotation checks."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Word-boundary evidence

[[research/models_computation/unit_return_trace/word_boundaries/_index|..]]

[[research/models_computation/unit_return_trace/word_boundaries/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/unit_return_trace/word_boundaries/evidence/main.py
```

The default runs every stage in under two minutes on one thread and below
2 GiB. The optional `--only` reduces coverage. Python integers and Fraction
certify the phase equations, congruences, heights and inequalities; SymPy
performs exact cyclotomic reductions. Decimal rates and spreads are labelled
diagnostics and decide no exact comparison. No external service is required.
All products are written to ignored `output/`. Every failed obligation raises
an error through a shared Checker; checks remain active under `python -O`.

The checked clauses are:

- `phase_separation`: every pair of phases in the eight small dyadic
  terminal, rational and signed controls; exact common-prefix identities,
  first-different-letter valuations and integer spacings. The 5/7 profile
  explicitly fails the ordinary integer spacing step. Threshold ten is
  excluded from this dyadic factor test and retained in the radix tests.
- `signed_tests`: the explicit three- and four-phase reduced-constraint
  counterexamples; ternary carry identities and original-unit zero/negative
  boundaries for terminal, rational, both production-five, all three
  minus-sign, threshold-ten and balanced 306-phase fixtures.
- `signed_trace`: independent exact character traces for the five required
  fixtures and threshold ten, followed by comparison with translation;
  the two abstract residue measures with identical first four moments.
- `strip_certificate`: all seven grid-count rows at length 512 and small
  brute comparisons. `assets` requires the six strict rate inequalities.
  The width-two upper row is not a successful exponent certificate.
- `width_two`: exact fixed-strip counts through 1024 against the two-state
  matrix formula. The all-length lower bound uses the written proof.
- `phase_cover`: exact mantissa ordering, the n=52 rational spread bound,
  and the dyadic controls with their own multiplier and intercept drift.
  Threshold ten is explicitly outside this dyadic assertion.
- `joint_radix`: box preservation, commutation, degree-two boundary equation,
  independently derived mixed trace, original-unit anchor and height
  staircase. The whole raw box is checked when its size is at most 2000:
  terminal, both small rational fixtures, both production-five and the
  two small minus-sign fixtures. For the large minus-sign and threshold-ten
  controls the whole recurrent cores of sizes 140 and 798 and actual
  anchored trajectories are checked. No census of their large raw boxes
  is claimed. The general transient assertions have algebraic proofs.
- `rotation_defect`: 2388 mechanical parameter cases, with 2<=r<=25,
  coprime 0<b<r, t=1, d in {1,2,3,4,5,7}, m in {3,5}; all small
  controls; the (306,485) profile and its prescribed eight edits; local
  swap identities and the 17-term signed certificate; the small failures
  of coprimality. These are finite tests, not an infinite-family proof.
- `high_one_edit`: the retained r=12401 formula, exactly one specified
  swap, all phase equations, closure, exact height intervals and gcd 23.
  It reconstructs this witness directly, with no large search.
- `assets`: agreement with the retained formula inputs and every displayed
  finite certificate used by the associated claims.

`assets/inputs.json` contains exact word formulas, edit positions, signed
monomials, pseudo-phases and grid parameters. These are mathematical
inputs rather than cached successes. The deterministic programs reconstruct
their derived integers and check all stated obligations. In particular
the high witness does not require a stored 12401-coordinate rational vector.
The small witness searches are bounded and are checked against the retained
specified words; a changed result fails the full suite.

These checks establish neither a uniform proper-divisor estimate nor the
finite remainder of the conditional strip argument, a literal relative
unit map with a signed height boundary, or exclusion of arbitrary cycles.
The five calibrated unit traces are 1,0,0,3,3. The threshold-ten trace 797
and minus-sign traces 1,1,139 are retained, not treated as dyadic-three
counterexamples to be discarded.
