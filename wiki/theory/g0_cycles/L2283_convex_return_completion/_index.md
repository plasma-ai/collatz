---
name: theory/g0_cycles/L2283_convex_return_completion
desc: "Refuted completion of a convex combination of guarded rational first returns to a literal integer return with the same exponent totals."
tags: []
sources: []
id: L2283
statement: "Fix H and positive integers K,E. A rational convex combination of two positive rational first-return edges at scale H, each with odd denominator, exact 3x+1 valuations, first exponent 1, K odd steps and exponent sum E, is a literal integer first-return edge with those same totals whenever its projected endpoints are ordinary integer holes prime to three. Rational holes and first returns have the explicit definitions in the refutation."
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T16:17:53Z
---

# theory/g0_cycles/L2283_convex_return_completion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2283_convex_return_completion/_refutation|_refutation]]: A carry-77 false edge with guarded rational antecedents, and an integer-supported false moment-balanced self-loop.

[[theory/g0_cycles/L2283_convex_return_completion/evidence/_index|evidence/]]: Exact carry enumeration and complete path checks for the two failures of convex completion.

***

The [_refutation.md](_refutation.md) constructs the false edge
1411 to 1787 at H=10, K=4, E=6. Both component paths satisfy every
real and valuation guard, but their averaged carry is not the carry
of any allowed exponent word. The refutation is author-recorded;
no independent verification is claimed.

A separate moment-balance example uses only ordinary integer edges:
their weighted source and target means both equal 431, although the
literal trajectory from 431 exits. It refutes that weaker projection,
not a full-conductor or state-by-state conservation assertion.

The [[research/g0_cycles/dyadic_hole_lifting/_index|hole-lifting sketch]]
requires literal edges with a shared ordinary integer source. These
examples identify precisely what convex elimination loses.

## How to verify

From the repository root, run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2283_convex_return_completion/evidence/main.py`.
It checks the complete six-word carry list, both rational paths, the
convex endpoint equalities, the separate moment example and a true
three-step completion test. Runtime is under a second; arithmetic is exact.

## Roadmap

The statement is refuted. A replacement must retain the exact prefix
divisibilities and intermediate states, not only a carry interval,
endpoint congruences or averaged boundary values.
