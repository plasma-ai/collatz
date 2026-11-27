---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors
desc: "Exact native long-donor words, ordinary source lifts, canonical clock bounds and complete finite donor-price panels."
tags: []
sources: []
created: 2026-10-28T23:15:00Z
updated: 2026-10-28T23:28:55Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors/main.py|main.py]]: ...

***

This is the executable evidence for
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|late native donors at the unchanged original price]] and
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/moving_cut_reserves|the complete moving-cut reserve argument]]. It also supplies the exact panels required by
[[theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_index|L11115's guarded merger]] and
[[theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_index|L11116's all-canonical short-clock restriction]].
All evidence is author-recorded; no independent verification is claimed.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors/main.py
```

The default runs thirteen panels and twenty-two driver checks. It
reconstructs native parity words and their full signed coefficients,
the ordinary exponent progression, whole binary guards and original
donor prices. The arbitrary-coefficient panel includes 44 canonical
cut cases, 11 full original entrances and 66 arbitrary cuts, of which
22 have noncanonical shifted cut rank. These finite cases accompany
the algebraic proof; they do not establish universal guard occurrence.
The clock panel checks 64 boundary inequalities and all 8191 words of
length at most 12. Finite-tail sources are regenerated from their whole
binary words and ternary CRT guards, including the height hypothesis.

The complete finite negative-five panels include 348 literal entrance
tests and the five stated original/clock banks. The negative-seventeen
panel checks 546 literal entrances and all 57372 specified canonical
prices. Each unresolved valuation or failed check exits nonzero, also
under Python optimization. The scope excludes other donor shapes,
unequal terminal clocks and all-time behavior of the fixed originals.

`assets/long_words.json` and `assets/power_words.json` contain the full
61- and 180-letter native certificates. `assets/source_cases.json`
contains two exact finite source parameters, each independently
reconstructed by the entry point. The helpers under `util/` use exact
integers and fractions and share the retained arithmetic helper at
`../source_selected/util/check_frontier.py`. There is no required
private or machine-local input. Outputs and logs under `output/` are
ignored and regenerated. Runtime is normally below a minute and memory
below 1 GiB; dependencies are the standard library and the repository's
`tools.Checker` and `evidence_parser`.

The `--part guards` and `--part rigidity` selections run the required
panels for the two individual claim entry points. The all-word and
unbounded conclusions require the written proofs; successful finite
replay does not resolve the complete source-selection gap.
