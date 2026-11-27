---
name: theory/models_computation/L7721_diagonal_return_separation/_proof
title: "Diagonal returns force eighteen comparison states: proof"
desc: "Author-recorded argument with its exact domain, guards and limitations."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Diagonal returns force eighteen comparison states: proof

***

This is the author-recorded proof of [[theory/models_computation/L7721_diagonal_return_separation/_index|L7721]].

Let a low word \(w=d_0\cdots d_{m-1}\) have value
\(W=\sum_i d_i2^i\), and put \(s(w)=\delta^*(q_0,(w,w))\).
The low word need not be canonical. For positive integers \(A,B\), the
canonical convolution of \(W+2^mA,W+2^mB\) is the diagonal prefix
\((w,w)\), followed by the right-padded canonical convolution of \(A,B\).
Therefore \(s(w)=s(v)\) implies

\[
R(W+2^mA,W+2^mB)\iff R(V+2^{|v|}A,V+2^{|v|}B).
\]

Let \(\operatorname{Ret}(w)\) consist of pairs \((A,B)\) realized by
a nonempty actual halted Collatz path between these two integers. All
intermediate sources exceed one. Edge inclusion and transitivity put every
such pair in the residual relation. If \((A,B)\in\operatorname{Ret}(w)\)
and \((B,A)\in\operatorname{Ret}(v)\), where \(A\ne B\), equality of
their diagonal states would yield two opposite comparison edges on the
same two positive integers. Transitivity would contradict irreflexivity.
If the opposed-return witnesses extend both words by the same high suffix,
equality before that suffix would persist after it. Thus their shorter
words also require distinct states.

The following eighteen low words form a complete must-separate family:

```text
000 010 0011 0110 01111 101 111 1000 1001
1100 1101 1110 11011 11100 11110 11111 111110 111111
```

The shared evidence asset `clique18_replayed.json` retains one opposed pair
of complete native paths and its common-suffix provenance for each of the
153 unordered pairs. The checker recomputes every native edge, the positive
distinct tops, word values and suffix equality, and checks exact coverage
of the displayed clique. The largest intermediate integer is 638468;
the longest individual path has 78 steps. This finite witness, together
with the preceding transfer proof, forces eighteen distinct states.
No solver infeasibility assertion is needed.

This is an LSB/right-padding lower bound, not a direction-invariant state
count. Positive tops do not cover every ending case: the pair \((1,3)\)
has common low prefix `1` followed by an empty first track. A full
constructor must also handle one-empty-track residuals. The theorem does
not assert that all its necessary constraints are sufficient, or that an
unbounded family of state separations exists.

All witnesses use ordinary positive integers; no path is obtained by
changing a realizer halfway through. The signed and quinary literal cycles
already prohibit an irreflexive transitive all-edge relation. The transfer
mechanism itself supplies no sign-specific proof of convergence.
