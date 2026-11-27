---
name: theory/spine_potential/L8954_even_resolvent_domination
desc: "No constant multiple of the complete even resolvent dominates the incoming half-descent measure."
tags: []
sources: []
id: L8954
statement: |
  For v and b of L8953, there exists a finite C such that b(y)<=C W_E(y) for every y>=1, where W_E(y)=sum_(r>=0)2^(-r/4)v(2^r y).
status: refuted
tier: 0
depends_on: [L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:26:00Z
---

# theory/spine_potential/L8954_even_resolvent_domination

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8954_even_resolvent_domination/_refutation|_refutation]]: No constant multiple of the complete even resolvent dominates the incoming half-descent measure. Complete argument and scope.

***

This statement is refuted by actual sources m_J=3^J-1, J=3 mod32.
Three completed half descents carry them to y_J=(3^(J+2)+13)/128
with total coefficient 9/128. The analytic upper bound
W_E(y_J)<70y_J^(-5/4) includes the entire infinite even tower.
The resulting ratio b(y_J)/W_E(y_J) tends to infinity.

The [[theory/spine_potential/L8953_half_descent_green_identity/_index|completed source measure]]
remains summable. The refutation is of this pointwise comparator,
not of the fixed-v Green norm.

## Roadmap

The comparison is false. A replacement must retain later affine centers
or aggregate source prices; adding only even towers is insufficient.

The [complete argument](_refutation.md) gives the stated scope.

## Verification

Author-recorded only. The analytic argument carries its universal
quantifiers; the
[[research/spine_potential/late_source_green/half_descent/evidence/_index|exact finite checks]]
reconstruct the specified witnesses and boundaries. They do not establish
any open global Green norm. No independent review or Lean warrant is asserted.
