---
name: theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_proof
desc: "Author proof with exact hypotheses, integral comparisons, and stated limits."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_proof

***

## Conventions and integral spectral comparison

Let F,T have entries in R union {-infinity}, and let initial and terminal
weights have arbitrary nonempty support. All canonical values W(n) are
finite. Assume weakness and uniform properness for a contradiction.
Tensor the weighted graph with the binary remainder-modulo-3 automaton,
started at residue 1 and accepting residues 1 and 2. Trim inaccessible
and non-coaccessible vertices. It represents W on units and -infinity
on multiples of 3. Every retained vertex records its actual remainder.

Let Lambda be the maximum mean cycle weight in this graph with both
digit labels. There is a cycle because arbitrarily long unit words are
accepted. Removing cycles gives W(n)<=Lambda*|b(n)|+C on units, so
properness forces Lambda>0. Let lambda_B be the fair-Bernoulli rate of
the maximum entry of a product. Additive subadditivity gives the rate as
an infimum of finite-block expectations, hence upper semicontinuity in
the stationary digit measure. The cycle bound gives lambda_B<=Lambda.

A cycle attaining Lambda has an initial path p and an accepting suffix
s. Its labelled word v gives unit pumps n_k=value(1pv^ks) with
W(n_k)>=k*|v|*Lambda-C. [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|The integral inverse-period lemma]]
gives actual unit inverse segments to an even padding of those integers.
The long middle period of each inverse source has rate arbitrarily close
from above to lambda_B. Weakness and the pump lower bound therefore give
Lambda<=lambda_B. The initial and terminal products are fixed for each
inverse depth, so they do not affect this limit. Thus lambda_B=Lambda.

Subtract Lambda from each finite edge. With no positive cycle, a vertex
potential makes every finite edge nonpositive: the maximum weight of a
path starting at a vertex is finite after removing nonpositive cycles,
and these maxima furnish the potential. The normalized Bernoulli rate
is zero. If some word's maximum entry were -delta<0, its positive
Bernoulli probability and block subadditivity would give a negative
rate; an impossible word gives -infinity. Hence every word has a path
consisting entirely of zero edges somewhere in the graph.

## Zero-path cover


Consider a finite directed graph with edges labelled 0 or 1. Suppose every
finite word labels a path somewhere in the graph. Then some vertex i and
finite word p have the following property:

    every finite continuation w labels a path from i with label p w.  (ZC)

This is weaker than uniform access from a prescribed initial state for
every word, and is exactly what is needed below.

An elementary proof avoids a measure argument. Suppose (ZC) is false.
Starting with the empty word u, eliminate vertices one at a time. If vertex
i still reads u, the failure of (ZC) for (i,u) supplies a suffix v such that
i cannot read u v. If i already cannot read u, use v empty. Replacing u by
u v cannot restore a path from a previously eliminated vertex. After the
finite list of vertices, no vertex reads u, a contradiction.

Equivalently, in the subset automaton some subset reached from a singleton
has no path to the empty subset. This gives an exact finite first test.


## Acceptance and arithmetic return words

By (ZC) reach a subset P of zero-graph vertices from one vertex such that
every continuation has a nonempty subset of zero endpoints. The deterministic
subset automaton reachable from P never visits the empty set. Choose a bottom
strongly connected component in this finite automaton. Both digit transitions
remain inside it. Fix one subset state Q in it and an initial path reaching Q;
the actual weighted initial path followed by this zero path has bounded cost.
Every vertex of Q is reached at that same cost, since the part after the
chosen vertex uses only zero edges.

There are two distinct equal-length return words u,v at Q. To see this,
read all 2^N words from Q, then attach to each endpoint a fixed return path
of length at most h. For 2^N>h+1, two resulting return words have equal
length and different length-N prefixes. Write

    l=|u|=|v|, B=2^l, Delta=value(v)-value(u)!=0,
    a=v_3(Delta).

Choose a fixed suffix s which reaches a finite terminal from some vertex
of Q. Every word p {u,v}^k s is accepted, has normalized weight bounded
below by one constant independent of k and the choices, and represents a
unit. Here p includes the fixed canonical prefix reaching Q. Since Q's
vertices share one actual residue modulo 3, two return words have the same
value modulo 3, so a>=1.

The all-u baselines m_k=value(1 p u^k s) obey an invertible affine recurrence
modulo 3^a. Restrict k to a progression on which m_k=r0 modulo 3^a, with
r0 a unit. This progression is unbounded. Choose once and for all j>=0 with

    2^j r0=-1 modulo 3^a.

For any K+1>a, put q=3^(K+1-a) and h_K=ord_q(B). Choose k in the baseline
progression large enough that at least q-1 loop positions have their number
of following loops divisible by h_K. Replacing u by v at one of these
positions changes the actual integer by

    Delta 2^|s| B^(number of following loops)
      = Delta 2^|s| modulo 3^(K+1).

The q choices of how many such positions to replace cover every residue
congruent to r0 modulo 3^a, because Delta/3^a and 2^|s| are units. Therefore
one accepted high-weight m satisfies

    m=-2^(-j) modulo 3^(K+1).

The length k can be taken arbitrarily large; no uniform mixing time or
polynomial bound in K is needed. Define

    x=2^K(2^j m+1)/3^K-1.

This positive unit integer makes K odd steps and then j even steps to m.
The image has W(m)>=Lambda |b(m)|-C1, while the global cycle bound gives
W(x)<=Lambda |b(x)|+C2. Their length difference is at least
K log_2(3/2)-j-2. Since j is fixed and K is arbitrary, weakness contradicts
Lambda>0. This closes arbitrary terminal support as well.

**Conclusion:** no finite-dimensional real max-plus recognizable value on
canonical numerals is both finite everywhere, weak, and uniformly proper,
even with missing edges and restricted initial or terminal support. All
nonfinite entries mean -infinity; +infinity entries are not allowed. This
is an author theorem, with no independent examination or target promotion.


## Controls and limits

For 3x-1 replace the target congruence by m=2^(-j) modulo 3^(K+1)
and the inverse by x=2^K(2^j*m-1)/3^K+1. The same finite return words
and the same length gain give the format obstruction. Its bounded cycles
are allowed. This is not a divergence argument for 3x-1 or 5x+1.
Negation of a min-plus value reverses weakness and is not a reduction
to this theorem; the rational complete min-plus corollary uses an exact
deterministic representation instead.
