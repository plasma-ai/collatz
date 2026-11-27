---
name: theory/models_computation/L7728_permutation_diagonal_obstruction/_proof
title: "Permutation diagonal actions cannot compare every edge: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Permutation diagonal actions cannot compare every edge: proof

***

This proves [[theory/models_computation/L7728_permutation_diagonal_obstruction/_index|the stated claim]] at author standing.


Let $s(w)$ be the recognizer state after the diagonal low word
$(w,w)$. If $w$ has width $m$ and value $W$, the canonical
convolution of $W+2^mA,W+2^mB$, for positive tops $A,B$, is this
diagonal prefix followed by the canonical right-padded convolution of
$A,B$. Equal diagonal states therefore give the same residual
comparison on every pair of positive tops, even for different low widths.

For every $m\ge2$, put $q=2^m$. The actual edge $2q\to q$
has low word $0^m$ and top pair $(2,1)$. The actual edge
$2q-1\to3q-1$ has low word $1^m$ and top pair $(1,2)$.
All endpoints exceed one. If $s(0^m)=s(1^m)$, residual transfer gives
both directions between the same two integers. Transitivity then
contradicts irreflexivity. Hence these two states differ for every such
$m$.

If the two diagonal letters are permutations, choose $m\ge2$ divisible
by both permutation orders. Each constant word returns the initial state
to itself, contrary to that necessary separation. The permutations need
not commute. No well-foundedness premise or transition-monoid
decomposition is used.

This excludes only the stated permutation actions. Noninvertible
components need not synchronize on a common suffix. A first-bit latch
has two absorbing states never merged by any suffix, although every
nonempty transformation is idempotent. It is not an all-edge comparison:
the retained literal opposed-return pair on `000` and `010` already
refutes that latch. A general component reduction still needs an
arithmetic lift preserving the actual top progressions and all guards.
