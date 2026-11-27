---
name: theory/g2_divergence/L4859_half_source_paid_anchors/evidence
title: Paid rational anchors on actual half-source departures — evidence
desc: Exact arithmetic checks and their finite mathematical scope.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# Paid rational anchors on actual half-source departures — evidence

[[theory/g2_divergence/L4859_half_source_paid_anchors/_index|..]]

[[theory/g2_divergence/L4859_half_source_paid_anchors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4859_half_source_paid_anchors/evidence/main.py
```

The entry point checks every first half-source departure for odd n from
3 through 39999, the finite r=2,...,14 price table, rational centers up to
exponent 500, and all 2375 initial additional-anchor pairs in the stated
grid r=2,...,20 and odd u<1000 satisfying the guard. It also checks the
negative-center exits used in the research sketch on 20000 positive pairs
and 90 larger repetition cases. Complete histories of 10000 odd originals
test later anchor prices only as finite controls, not as a general price
theorem. The uniform large-r and floor-free prices are the written
inequalities; only the small-r table is a finite reduction in their proof.
The run normally takes tens of seconds.

Full and quick modes perform the same checks. Python integers and Fraction
are exact; the repository Checker records explicit failures, including under
optimization. All required words and inputs are encoded in the program.
It reads no private paths, external assets, cached results or discovery logs,
and writes no output file. This is author evidence, not independent review.
