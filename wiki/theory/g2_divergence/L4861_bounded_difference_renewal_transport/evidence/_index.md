---
name: theory/g2_divergence/L4861_bounded_difference_renewal_transport/evidence
title: A renewal envelope for actual bounded-difference returns — evidence
desc: Exact arithmetic checks and their finite mathematical scope.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# A renewal envelope for actual bounded-difference returns — evidence

[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/_index|..]]

[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4861_bounded_difference_renewal_transport/evidence/main.py
```

The entry point checks positive and signed-difference growth on exact
positive integer segments, tests the negative-integer countercontrol,
and checks the full renewal inequality on complete finite histories
with explicitly verified periodic tails. In the latter checks the infinite
envelopes are reduced to a finite prefix plus one periodic window,
not replaced by a truncated scan. These checks can refute incorrect
constants or boundary choices; the written proof establishes the universal
quantifiers. The run normally takes a few seconds.

Full and quick modes perform the same checks. Python integers and Fraction
are exact; the repository Checker records explicit failures, including under
optimization. All required words and inputs are encoded in the program.
It reads no private paths, external assets, cached results or discovery logs,
and writes no output file. This is author evidence, not independent review.
