---
name: theory/g0_cycles/L2584_context_mismatch_supplier
desc: 'L2584: conservative-scale binary context rectangles need not include any valuation-mismatched rectangle.'
tags: []
sources: []
id: L2584
statement: >-
  For every primitive positive rational cycle 2^e_i y_(i+1)=3y_i+1
  with e_i in {1,2} and all y_i>1, write y_i=n_i/q in common reduced
  form and X=max y_i-min y_i. Suppose there are distinct positions
  (a,b,c,d) and h,f>=1 such that (a,b),(c,d) share their h incoming
  exponents, (a,c),(b,d) share their f outgoing exponents, the two
  incoming labels and the two outgoing labels are distinct, and
  3^(h+f)>2^abs(s-s') X for the outgoing sums s,s'. Then such a
  rectangle exists with v2(n_a-n_c)!=v2(n_b-n_d) or
  v3(n_a-n_b)!=v3(n_c-n_d).
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2584_context_mismatch_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2584_context_mismatch_supplier/_refutation|_refutation]]: Exact binary word with a single at-scale rectangle, equal paired valuations, and a positive-anchor affine repair.

***

The [refutation](_refutation.md) gives a seventeen-state word with
one qualifying rectangle and neither valuation mismatch. That rectangle
is nonetheless nonzero. Thus the result refutes the specified supplier,
not a nonzero-rectangle supplier or the integer-cycle target.

**Verification record.** Author-recorded exact counterexample, tier 0;
no independent review or formalization. From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
The checker reconstructs the cycle and enumerates the complete relevant
rectangle domain, including every choice of four distinct positions.

## Roadmap

The stated supplier is false. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles|positive-anchor
affine sign repair]] certifies this witness; uniform selection remains open.
