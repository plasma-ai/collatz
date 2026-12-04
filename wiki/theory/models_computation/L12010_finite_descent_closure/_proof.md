---
name: theory/models_computation/L12010_finite_descent_closure/_proof
title: "Finite descent closure and the scope of scalar comparison: proof"
desc: "A total finite descent recursion pays globally exactly under its glide-window hypothesis; conditional scalar comparisons are not construction barriers."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Finite descent closure and the scope of scalar comparison: proof

***

Write T for the shortcut 3x+1 map halted at 1, tau for first strict descent,
kappa for first coefficient ratio below one, and sigma for time to 1.

**PROVED, with its original scope.** For any total computable natural
window W, the strong-induction construction

```text
F^W(1)=0;
F^W(x)=tau(x)+F^W(T^tau(x)x) if tau(x)<=W(x), and 0 otherwise
```

is total and natural. The test needs only W(x) literal steps. Its recursive
argument is a smaller positive integer. F^W pays every nonterminal T-edge
if and only if GC_W, namely tau(x)<=W(x) for every x>=2. Under GC_W,
strong induction gives termination and F^W=sigma. Conversely a failed
window gives F^W(x)=0, so that source edge cannot pay.

**PROVED, conditional scalar comparison only.** If a natural S pays all
edges and S(x)<=B(x), telescoping first proves termination and then
tau(x)<=sigma(x)<=S(x)<=B(x). Therefore GC_B and payment of F^B follow.
This does not establish any antecedent. It does not exclude constructing
S by different inequalities, and it does not make the finite windows of
all candidates interchangeable.

**FALSE as a pointwise assertion:** “no reserve can pay where F^W does
not.” With W=1, F^W(3)=F^W(5)=0. The natural function 1_{x=3} pays
3->5. It does not pay globally; that is precisely the hypothesis missing
from a pointwise use of the comparison. The same-window comparison also
requires an upper envelope: an arbitrary paying scalar is not assumed
bounded by a previously chosen W.

**UNPROVED inference, not a mathematical barrier:** “the construction
axis is closed.” The implication applies to successful constructions; it
does not prevent a construction from supplying the required orbit bound.
The L12006 source-order construction uses a different concrete certificate
operation and does not require each source's own glide to fit its small
window.

**FALSE extension to arbitrary finite lexicographic ranks.** The chain
(1,0),(0,M),(0,M-1),...,(0,0) has arbitrary length with fixed first
tuple. No source-coordinatewise scalar path-length bound follows from
lexicographic decrease.
