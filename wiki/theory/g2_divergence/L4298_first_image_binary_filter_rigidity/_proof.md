---
name: theory/g2_divergence/L4298_first_image_binary_filter_rigidity/_proof
title: "All-degree linear rigidity of a contracting filter image \u2014 proof"
desc: "Exact argument, hypotheses, computational reduction and remaining scope."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# All-degree linear rigidity of a contracting filter image — proof

Let F(X)=-1-X^2+X^4+X^5+X^6+X^7-X^8. Form its binary-input de Bruijn graph
on eight-bit states, retaining an edge exactly when F on the nine-bit word
is 0 or 1. Restrict to the strongly connected subgraph

    42,74,82,84,85,86,90,106,149,165,169,170,171,173,181,213.

Let Y be the binary output language of all infinite paths in this component.
Every finite path extends in both directions. For a finite polynomial
G in R[X] with G(1)=1, suppose G(S) maps every tape in Y to a binary tape.
Then G=X^j for a nonnegative integer j.

Consequently every such filter has G(243/128)>=1. There is no second
contracting filter on the ENTIRE image language, even with arbitrary real
coefficients and arbitrarily large finite support. This does not exclude
operators selected on smaller orbit languages, time-dependent coefficients,
nonlinear operators, or operations changing the return profile.

## Endpoint-independence lemma

Trim the zero coefficients of G, writing G=X^a H with H's first and last
coefficients nonzero. Shift surjectivity of Y implies that H still maps Y
to binary tapes; H(1)=1. If H has span d>0 and Y contains all four words
0u0,0u1,1u0,1u1 for some middle word u of length d-1, the four corresponding
outputs are k, k+c_0, k+c_d, k+c_0+c_d. All four cannot be in {0,1} with
both c_0,c_d nonzero. Thus span d is impossible whenever such a u exists.

Here the possible middle lengths without that four-word property are exactly

    4,5,7,8,9,10,11,12,15,16,17,18,19,23,24,25,26,31,32,33,39,40,47.

In particular no span d>=49 is possible. This is an infinite-length conclusion
from a finite automaton, not an extrapolation from a word census.

## Exact automaton for all middle lengths

Let L_a be the set of graph states reached by an edge of output label a,
and R_b the set of states having an outgoing edge labelled b. After reading
a middle word u, keep the pair of reachable state subsets

    (P_0(u),P_1(u)),   P_a(empty)=L_a.

Appending a bit applies the labelled graph transition to each subset. A pair
is accepting precisely when each P_a meets each R_b. Acceptance is equivalent
to all four a u b occurring. Breadth-first enumeration gives 78 subset pairs,
of which 9 are accepting. The set of pairs reachable after a word of length
n stabilizes at n=49 (period one); n=48 is accepting as well. Testing the
finite transient and the stable set gives exactly the list above.

filter_bispecial.py reconstructs these states and reachability sets from
evidence/assets/filter_graph.json. Its freshly generated output retains the transitions, accepting states,
first-reaching words, finite transient, and period. The checker must be run;
the result file alone is no proof.

## Elimination of the remaining finite spans

For each remaining span d, enumerate the full length-(d+1) path language.
There is at least one left-special suffix u (both 0u and 1u occur) and at
least one right-special prefix v. If the endpoint coefficient c_0 is nonzero,
the two binary outputs differ by c_0, so c_0 is +1 or -1. Similarly
c_d is +1 or -1.

Fix signs a=c_0 and b=c_d. In addition to sum c_i=1 impose, for every
left-special u and right-special v,

    (0,u).c=(1-a)/2,       (v,0).c=(1-b)/2.

These are necessary exact linear equations. Choose an independent subset of
them and then add independent word rows until the coefficient vector is
uniquely determined. The extra word-row values must each be 0 or 1. Exact
rational inversion followed by enumeration of these extra binary values
therefore exhausts ALL real coefficient vectors in this sign case.

The largest number of extra binary variables is 11, at span 27; span 48
needs only two. Check every candidate against every word of that span.
All four sign cases at each of the 23 remaining spans have no candidate.
filter_endpoint_elimination.py performs these operations with exact integer
ranks and rational inverses, recording the selected rows, denominators,
dimensions, and results. It finishes in less than a second in the declared repository environment. No coefficient bound or probabilistic step is used.

Only span zero remains. Its coefficient is 1 because H(1)=1, proving the
statement.

## Independent elementary checks and interpretation

The first image admits arbitrary concatenations of the two equal-length
blocks A'B' and B'A', with A'=1000011 and B'=0111110010000011. Swapping
one block inside otherwise identical two-sided paths gives a nonzero finite
difference polynomial. If a finite real-coefficient filter maps both paths
to binary tapes, its convolution with that difference has integer
coefficients. The difference has an endpoint coefficient +1 or -1, so
coefficient division from that endpoint makes every filter coefficient an
integer. This explains why rational coefficients alone cannot repair this
image; it is not needed for the stronger endpoint proof.

The same homoclinic pair also proves that no nonzero fixed polynomial can
give a constant output on every tape of Y: subtracting the two evaluations
would give a zero product of two nonzero polynomials. Hence the missing
contraction does not produce a universal constant-window relation. This does
not refute window-dependent short-vector suppliers.

For comparison, G=(31+X^3+X^5-X^6)/32 has G(1)=1 and

    G(243/128)=68993090771143/140737488355328 in (0,1),

and sends every length-seven word of Y into [0,1]. Its output values are
0,1/32,1/16,15/16,31/32,1. Dropping the binary requirement therefore creates
a real contraction without a literal integer orbit. This is an exact
counterexample to using that convex relaxation as the desired operation.

The rigidity theorem concerns only one image language. A hypothetical
integer orbit may occupy a proper sublanguage of Y, so it does not close
the adaptive orbit-filter line or exclude any actual counterexample.
