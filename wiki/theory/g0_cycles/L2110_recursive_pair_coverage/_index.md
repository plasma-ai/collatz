---
name: theory/g0_cycles/L2110_recursive_pair_coverage
desc: "A primitive rational seed source with B-run lengths 12, 14 and 16 lies outside recursive pair coverage, even after block powers are allowed."
tags: []
sources: []
id: L2110
statement: |
  Use the literal paired realizations of A(Y)=(531441Y+607537)/131072
  and B(Y)=(59049Y+70025)/65536. Let a finite chronological macro
  word w have an odd number of macros and a positive fixed point,
  and suppose its reconstructed positive rational source is primitive
  with ordinary integer normalized half differences and nonconstant
  absolute half heights. Then a cyclic rotation of w is U^k V^l,
  k,l>=1, where (U,V) is obtained from (A,B) or (B,A) by the four
  pair concatenations of L2109 and by replacing either component by
  any positive power of itself.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T10:22:00Z
updated: 2026-10-26T10:22:00Z
---

# theory/g0_cycles/L2110_recursive_pair_coverage

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2110_recursive_pair_coverage/_refutation|_refutation]]: An explicit 912-step primitive rational source and a complete reverse-grammar parser refute the proposed pair coverage.

[[theory/g0_cycles/L2110_recursive_pair_coverage/evidence/_index|evidence/]]: Exact rational replay and a complete reverse-grammar enumeration certify the finite source outside both pair grammars.

***

The [refutation](_refutation.md) uses the word
$AB^{12}AB^{14}AB^{16}$. Its literal rational source has half totals
$(456,723)$, ordinary integer U and nonconstant absolute height at most
three. An exact exhaustive parser rejects every cyclic cut and every
two-run decomposition, including the permitted power operations.

**Standing.** Author-recorded refutation, tier 0. The missing ordinary
S-integrality is explicit: the source's initial light value and sum coordinate
have reduced denominator of 721 binary digits. This refutes rational
coverage with integer differences, not integer-source coverage or the
original selector. It does not refute the conditional exclusion in
[[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109]].

**Evidence.** Run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2110_recursive_pair_coverage/evidence/main.py`.
The [specification](evidence/_index.md) gives the finite input and complete
search domain; the parser is an exact finite certificate.

## Roadmap

Any application of the recursive-pair exclusion to arbitrary source cycles
needs ordinary integrality beyond U, or additional regrouping operations
with a proved bound on their cross-difference. Powers alone do not provide
coverage and do not preserve the constant of L2109.
