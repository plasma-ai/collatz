---
name: theory/models_computation/L7714_regular_invariant_partial_comparison/_proof
title: "Proof of a regular invariant and its partial well-founded comparison"
desc: "Exact arguments and the scope of the finite certificates."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# Proof of a regular invariant and its partial well-founded comparison

***

The complete product check visits 35 states. States are 0..6, start zero:

    delta = [(0,2),(1,4),(5,6),(1,1),(1,4),(6,2),(3,4)]
    accepting = {0,1,2,3,5,6}.

On canonical words this language is

    0* 1 (01)* (epsilon | 1 | 101 | 0001).

Equivalently its odd members are

    (c*4^t-1)/3,  c in {4,10,34,52}, t>=0,

and U contains all powers-of-two multiples of those members. Equivalently,
U={n>=1:oddpart(3*oddpart(n)+1) lies in {1,5,13,17}}. The accelerated odd
successor of any such member is in S={1,5,13,17}. This finite set is
forward closed under the halted accelerated map:

    17 -> 13 -> 5 -> 1.

Consequently U is forward invariant and U subset L_4. The word for 11
shows that four is attained. The regular expression follows directly
by reading the displayed transition table, so the arithmetic description
is not inferred from sampling. The exact level-product check separately verifies
U subset L_4 by complete DFA-product inclusion and finds 11 outside L_3.
The literal replay checks the description on inputs through 100000.

Let g(n)=0 on U and 1 outside U. It is a weakly decreasing Boolean
coordinate on every actual edge. A concrete strict comparison is the
lexicographic order of

    K(n) = (0, sigma_odd(n), n), n in U;
           (1, 0, n),             n outside U.

It is automatic: the bounded odd-count tests inside U are regular,
and numerical order is automatic. It is irreflexive, transitive and
well founded by its natural tuple. Every edge within U is paid: odd
steps lower the second coordinate, even steps lower n. Entries into U
are paid by g, and even edges outside U lower n. The exact first
remaining failure is

    9 -> 14,  K(9)=(1,0,9), K(14)=(1,0,14).

Thus this is a concrete comparison with a failed inclusion obligation,
not just a proposed rank.

Bounded odd-count tests are regular: start from the powers of two and
iterate the inverse affine odd step with any number of even steps.
Multiplication and addition by fixed integers have finite carry automata.
The finite-valued second coordinate therefore makes the displayed
comparison synchronous. Its natural tuple directly proves well-foundedness;
no execution of a separate comb algorithm is needed.

For a finite union of invariant sets contained in bounded levels, let H
bound all those levels. The explicit x_k family in L7713, with k>=H+2,
has exactly k odd steps left, and T(x_k) has k-1. Both are outside the
union, but T(x_k)>x_k. Consequently any comparison leaving numerical
order on that complement fails this literal edge.

The formula for U is specific to the ternary chain 17->13->5->1.
The signed cycle 5->7->10->5 and quinary cycle
13->33->83->208->104->52->26->13 obstruct analogous all-edge orders.
Positivity of an affine block offset alone does not distinguish these
controls; the quinary cycle has 13*(2^7-5^3)=39>0.
