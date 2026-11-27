---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting
title: "Carry-lifting evidence"
desc: "Exact ordinary admission, original-price tests, coordinated transfers, prescribed-depth counts and complete control cycles, with bounded search scope explicit."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:20:36Z
---

# Carry-lifting evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/main.py|main.py]]: ...

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/produce.py|produce.py]]: ...

***

## Mathematical owners and standing

The author-recorded results are
[[theory/models_computation/source_elimination/L12272_source_dependent_two_block_lift/_index|L12272, the full two-block native lift]],
[[theory/models_computation/source_elimination/L12273_coordinated_transfer_and_three_even_tails/_index|L12273, the coordinated native identity and complete three-E tail classification]],
and [[theory/models_computation/source_elimination/L12274_prescribed_depth_ternary_coverage_limit/_index|L12274, full-family noncoverage at every prescribed depth under fixed E credit]].
The complete research consumer and scoped repairs are
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|source-dependent carry lifting]]
and [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_recode_tests|exact recoding and seed-pumping tests]].
No independent verification tier or Collatz conclusion is awarded by this driver.

## Reproduction and inputs

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/main.py
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/main.py
```

The complete default needs only the standard library and the repository's
`tools.Checker` and `evidence_parser`. It reads the sibling exact inputs
`../late_boundary/assets/fixed_source.json` and
`../late_donors/assets/long_words.json` and `power_words.json`, resolved
relative to the evidence home. These are the previously retained source
and words; no scratch path or cached output is an input. Ordinary exponents
are retained as integers, with modular powers instead of materializing
2^N or 3^A. All guards are explicit and remain active under `-O`.

Runtime is a few seconds or less on an ordinary development machine, with
memory below 1 GiB. Generated JSON reports are disposable and written only
under ignored `output/`. The program exits through `checker.finish()`;
failed predicates and exceptions produce a failing exit status.

## Complete default coverage

- The exact fixed original is checked against the mathematical input in
  the owning text. `util/hensel.py` constructs six source-dependent native
  lifts, checks their full final valuations and failed original prices,
  and replays literal positive integer mergers at N=54.
- `util/interacting.py` checks 10394 disjoint exchanges, overlapping
  ordinary witnesses and the six small constant fibers. It exhausts the
  stated two-E-block classes: 3312 canonical endpoints for the fixed
  original through p=128,e=76, and 761 for j=25 through p=64,e=38.
  It also recovers the eleven-block paying calibration, all 27 early-guard
  residue cells, the binomial coefficient for the all-j guard formula,
  and the R=4 and R=32 actual-cut/normalization regressions.
- `util/seed_checks.py` recomputes both long-word constants, source guards,
  full inverse suffix biases and the distinct zero/nonzero seed carries.
  The guarded pump's exact price signs and all four cycles are replayed.
- `util/intercalation.py` recovers the j=25 positive certificate with
  four inserted O and two E, then completely exhausts the fixed-source
  class with at most 12 inserted O and six E. This is an insertion
  language preserving the original return as a subsequence, not all words.
- `util/press_checks.py` verifies the signed transfer formula and all
  338 single-pair redistributions; 44 coordinated coefficient identities,
  including 36 explicitly nonnative b<r cases and eight native b=r half
  endpoints; the complete capped four-trit position cases; ordinary
  classification witnesses R=28 and R=2572; the fixed-source EO spine and
  one-burst arithmetic; 440 ordinary valuation/price cases; the exact
  first counting shortfalls for C=0,10,25; and four full control cycles.

The capped four-trit check represents every position at least four by the
same zero contribution modulo 81. The unbounded tail classification also
needs the written short-tail bounds, exact maximal O valuation and price
argument. Likewise the counting theorem uses its proved growth estimate;
a finite shortfall alone would not prove the quantified statement.

## Optional discovery, with incomplete status preserved

`produce.py` accepts insertion caps and a maximum layer size. It writes
only to `output/` unless `--outdir` is supplied. For example:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/produce.py --odd=44 --even=22 --maxstates=150000
```

This particular larger test is incomplete: after length 32 its next layer
has 169512 states. Exit 2 and `complete: false` preserve that status. It
proves no exclusion. A positive certificate is replayed and returned with
its original source price and both clocks; a complete no-hit result applies
only to the entire specified bounded insertion language. The default claim
check does not rerun this interrupted enlargement or count it as a proof.
