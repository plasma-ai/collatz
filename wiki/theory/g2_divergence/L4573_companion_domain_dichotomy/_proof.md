---
name: theory/g2_divergence/L4573_companion_domain_dichotomy/_proof
title: "Proof: Companion interiors, shifts and finite-state boundaries"
desc: "The simultaneous real and 2-adic carry identity classifies whole-cylinder maps; a killing-word argument on all reachable subsets controls the remaining boundary."
tags: []
sources: []
created: 2026-10-27T23:45:00Z
updated: 2026-10-27T23:45:00Z
---

# Proof: Companion interiors, shifts and finite-state boundaries

***

## The two-completion identity

For a bounded integral carry run, set
delta_n=c_n-aU(shift^n s)+bU(shift^n t) at either completion.
The recurrence gives delta_(n+1)=(P/Q)delta_n. At the real place
delta_n is bounded and P/Q>1, so delta_0=0. At the 2-adic place
all delta_n are integral, so delta_0 belongs to rho^n Z_2 for
every n and is again zero. Thus both seed identities hold. The
2-adic digit map is injective by its first differing digit, so the
infinite output tape is unique when it exists, despite possible
finite branching when Q divides b.

## Simultaneous affine self-maps

Let C and K be the 2-adic and real images of the full binary product.
Suppose one affine tape map chi(z)=alpha z+beta, with nonzero
rational slope, maps the whole C into C and satisfies the same
identity on the real tape values. Distances in C give
v_2(alpha)=vj, j>=0. Its image lies in one length-j cylinder.
After removing this prefix, psi(z)=Az+B is an isometric embedding
of C into itself and is onto by compactness: a point outside the
image would have infinitely many uniformly separated iterates.

The normalized tape map is therefore onto. The simultaneous real
identity gives psi(K)=K. Since the convex hull of K is [0,1],
the real affine map psi must be z or 1-z. Positive slope leaves
only z. Thus every positive simultaneous map is r_w+rho^j z.
This argument does not require K to be an interval or Q>=4.

If [u] is contained in A(c), apply this classification to

```text
z -> (a(r_u+rho^n z)-c)/b,        n=|u|.
```

It follows that the output is r_w+rho^j z and a/b=rho^(j-n).
For an ordinary pair with infinite legal futures, this is precisely
F^n(y)=F^j(y'). The map F(Qk+s)=Pk+s is injective on its two
residue classes. Cancelling the common iterate gives a finite
orbit shift. Since F(y)>y for every legal integer y>=2, a smaller
output is an actual predecessor.

Conversely suppose an accepted pair has F^n(y)=F^j(y'). Its real
shadow coefficients obey xi' = rho^(j-n) xi, with xi>0. The
two-completion carry identity also gives xi'=(a/b)xi, so these
ratios agree. The actual finite prefixes then determine the same
affine map as prefixing w after deleting u. This map accepts the
entire cylinder [u]: its carries are integers (the prefix formulas
clear the fixed denominators) and are the real differences
aU(s)-bU(t), hence lie in [-b,a]. Thus the tape is interior.

One can see the carry integrality explicitly for a single shift.
For F(y)=y' the reduced ratio is P/Q and the initial carry is Ds;
after choosing s, the next possible initial carries are 0 or D.
For the inverse shift the reduced ratio is Q/P and the carry is
-Dt for the prefixed digit t. Composing these identities handles
any finite prefixes; multiplying a reduced pair by an integer
preserves integral carries. No divisibility at an unrelated source
is assumed in this converse.

Acceptance is essential in that converse. For P=3,Q=2, the
ordinary pair y=2,y'=3=F(2) lies on one orbit. Choosing a=b=1,
c=-1 gives the correct initial equation but no bounded carry run:
the input prefix01 keeps the carry at-1 on its first digit and
has no allowed successor on its second. Thus an arbitrary initial
affine equation between two orbit points does not imply interior
membership. The statement concerns accepted pairs.

## The whole subset automaton

The graph has the finitely many integer states in [-b,a]. Retain
both output choices for each input digit. Determinize it: a state
is a subset of carry states, and an input digit sends it to the
union of their successors. Begin at {c}. The empty subset is the
failure state. An infinite input is accepted exactly when no finite
prefix reaches the empty subset. In the reverse direction this
uses the existence of an infinite branch in a finitely branching
tree of surviving finite runs.

A subset is full if no finite word takes it to the empty subset.
An accepted input is interior exactly when some prefix reaches a
full subset. Every other reachable subset has a killing word.
Choose K_0>=1 bounding the lengths of their shortest killing words.
An accepted boundary input never visits a full subset. From each
nonfull subset at least one of the 2^K_0 blocks leads to failure
(extend a shorter killing word arbitrarily). Hence there are at
most (2^K_0-1)^N boundary prefixes of length NK_0. The bound gives
Bernoulli measure zero and exponential binary prefix rate at most
log_2(2^K_0-1)/K_0<1. Every cylinder has a missing subcylinder, so
the boundary is nowhere dense. It is closed because A(c) is closed
and the complement of its interior is closed. If the boundary is
empty all conclusions hold trivially.

The full subset need not be a singleton. For (P,Q)=(243,128) and
a/b=243/128 the subset {0,115} is full, but neither singleton is
full. The interior-bearing singleton states are 0 and 115.
For the predecessor ratio128/243, the singletons -115 and 0 are
full. These exact examples prohibit replacing the subset argument
by a rule choosing one output online at each singleton.

## The original integer guard is separate

For the original ternary coordinate y=107 modulo115, a candidate
companion y'=(ay-c)/b lies in that class exactly when

```text
ay-c-107b = 0 mod(115b).
```

Its positivity, strict descent and actual accepted input are further
conditions. The weaker conductor congruence c=(a-b)107 modulo115
does not supply this full guard. Nor does nullness prove that a
boundary misses every integer tape: the ordinary seeds themselves
are countable. The theorem classifies possible domains and makes
no such coverage or exclusion inference.
