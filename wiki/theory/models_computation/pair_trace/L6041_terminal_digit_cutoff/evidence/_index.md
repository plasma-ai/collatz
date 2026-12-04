---
name: theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/evidence
desc: "A complete finite positive-source search verifies all heads in the digit-cutoff counterexample and replays their unreduced conductors."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/evidence

[[theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/_index|..]]

[[theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/evidence/main.py
```

Default and `--quick` run the same full finite checks, normally under
ten seconds and below 1 GiB. Dependencies are Python and the repository
`tools` package. Arithmetic is exact; every check remains active under
`-O`. No disposable output or private path is an input.

`main.py` reconstructs the actual endpoint of 1567 at time eleven
and the rigorous bound $m\leq1568$ for every gaining source.
It follows every one of those sources to its first hit or a repeated
state, checks the entire endpoint equation of each hit, and checks
the clock of each encountered cycle. The printed proof explains why
later hits cannot improve clocks or reduce odd counts. A trajectory
that exceeds the safety brake raises an error rather than being omitted.

The six gaining first-hit heads are reconstructed from their integer
sources, so no discovery output is required as an input. All 385
post-exposure cofactor states are replayed, including the least source
residue after the conductor exceeds the original integer. The adjacent
endpoints at times twelve and thirteen test the exact scope of the
refutation. The program also checks the forced-gain word $111100$
and head $11101$ used in L6042, including both actual positive sources
and the full five-map guard failure.

The evidence covers these exact instances and their complete incoming
heads. It does not prove any general source-entry or conductor bound.
