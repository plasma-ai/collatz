---
name: theory/models_computation/L11213_newton_useful_selection
title: "Uniform coefficient selection in the Newton class"
desc: "The open useful coefficient bound with odd-count Newton pivots and fully retained specialization prices."
tags: []
sources: []
id: L11213
statement: |
  For the complete Thue source and polynomial module M_D of L11207,
  there exist constants C>=0, B>=0 and 0<=eta<9781/3280 such that
  for infinitely many n>=1 one can choose an integer J>=0 with
  abs(J-floor(9n/4))<=B, d=ceil(3n/2), D=ceil(21n^2/25), and
  P in M_D of coefficient supremum at most 2^(eta*n^2+C*n),
  with nonzero specialization, for which the minimum of
  v2(P_m(q0))+E_(J+m) over n<=m<=d is attained an odd number
  of times; zero evaluated components have valuation infinity.
status: open
depends_on: [L11207, L11212]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:15:37Z
---

# Uniform coefficient selection in the Newton class

[[theory/models_computation/_index|..]]

***

**Standing.** Open. No referee has classified this supplier as a
strictly weaker keystone than the uniform source-value target.

[[theory/models_computation/L11212_quadratic_newton_pivots/_index|The exact Newton valuation]]
makes every selected value nonzero. Substituting it in
[[theory/models_computation/L11209_polynomial_value_consumer/_index|the complete coefficient-price consumer]]
leaves margin at least
[1645/16-(6297/100)log2(3)-eta]n^2-O(n+log n).
Here the generic conductor is still at least nu plus the binary
integer-vector content. The Newton test makes that value finite and
nonzero, so the consumer's exact-conductor equation becomes a lower
bound and all subsequent price inequalities remain valid.
The bracket before eta exceeds 9781/3280, and bounded shifts affect
only the lower-order term. This would imply irrationality of the fixed
complete source, with every denominator, content and original cost paid.

[[theory/models_computation/L11210_useful_polynomial_selection/_index|The original primitive-odd-coordinate supplier]]
implies this statement. The converse has not been disproved as an
existential height assertion. An individual vector failing the old
predicate, or an LLL output containing no old-useful vector, is not a
separation theorem for the two suppliers.

## Roadmap

[[research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots|Integral degree, the actual character metric and complete-image refunds]]
are distinct continuations. A homogeneous short vector, balanced rational
degrees, or a small binary index does not yet select a useful short
representative. All unchanged-source native transfers remain open.
