---
name: theory/g0_cycles/L2931_powered_phase_minimum_descent/_proof
desc: "Minimum descent for every powered closed path of the paired phase graph."
tags: []
sources: []
created: 2026-10-27T15:31:01Z
updated: 2026-10-27T15:31:01Z
---

# theory/g0_cycles/L2931_powered_phase_minimum_descent/_proof

***

Let C be exactly the strong component specified in L2930, with 182 states and
681 edges, rebuilt by that card's evidence/graph.py. A state u=(h,j,b) has
p_u=29*2^h*3^j and Z_u(w)=p_u*w+b. Source labels are s=0,1,2, representing
R_s=(1^s,2,2), and obey

    w' = r_s*w + delta_s,
    r_s = 3^(s+2)/2^(s+4),
    delta_s = d_s/2^(s+4),  d=(0,1,5).

Each graph edge (u,v,s,V) is the exact affine identity
F_V Z_u = Z_v F_s, with V a positive exponent word. Its output counts are
k=s+2+j_v-j_u and a=s+4+h_u-h_v. The graph keeps only states with
2p_u+b_u>0. No approximate identity is used below.

**Claim.** Suppose one nontrivial positive ordinary cycle has a paired
presentation R_(s_0)...R_(s_(n-1)). If some positive power of its label word
has a closed path in C, the path reconstructs a nontrivial positive ordinary
cycle with strictly smaller least odd state. The power is arbitrary; the
closed path need not output an exponent at least three.

## Source and target

At every source boundary x=18w+1 with an integer w>=2, by the last two
exponents two and the direct descent of 19. The source minimum occurs at a
macro boundary: each exponent one increases a value above one and the final
two exponent-two steps decrease to the next boundary. Thus if W is the least
boundary coordinate, the least odd state is m=18W+1.

Let the path code r source laps. Its closed phase coordinates telescope, so
its output has K'=rK and A'=rA. All output values are positive: boundaries
are positive from w>=2 and 2p+b>0, and every positive literal branch is
positive. Every target value belongs to Z[1/6]. Closure also writes every
rotated target value with denominator dividing 2^(rA)-3^(rK), which is
positive because 2^A=product(3+1/x_i)>3^K, and prime to six. Every target value is therefore an integer.
Its rotated numerator and conductor are odd, so all values are odd and
the prescribed exponents are exact valuations. This is ordinary unit
forcing; clearing a rational source does not provide the premise.

Since every odd state of a nontrivial ordinary source exceeds one,
2^A=product(3+1/x_i)<4^K. Thus A<2K and A'<2K'. The target cannot contain
one, whose only odd itinerary has A'=2K'. It is nontrivial independently of
its primitive period or any chosen block count.

## Exact lower-bound certificate

First suppose W>=100. Assume for contradiction that every target value is
at least m=18W+1. For every edge e:u->v, write each target prefix, including
the initial value and complete output, as alpha*w+beta, with alpha>0. Set

    c_e = max(1, max_prefix min(18,18+(1-beta)/100)/alpha).

Since w>=W and alpha*w+beta>=18W+1, every actual occurrence of e satisfies
w/W>=c_e. The bound is valid simultaneously for all W>=100; the minimum in
the formula is the infimum over that entire range of W.

For each state u initialize L_u=1. A bound L_u means that every occurrence
of u on the hypothetical closed path has w/W>=L_u. Simultaneously replace
each L_v by the following quantity, rounded DOWN to a multiple of 1/4096:

    max( L_v,
         min_(e:u->v) r_(s_e)*max(L_u,c_e),
         min_(e:v->z) max(c_e,(L_z-delta_(s_e)/100)/r_(s_e)) ).

Every incoming edge gives the second bound by w'=r*w+delta and delta>=0.
Every outgoing edge gives the third bound because delta/W<=delta/100.
Minimizing over all graph edges incident to that state only weakens the
bound. Every occurrence on a closed path has both an incoming and an
outgoing edge. Rounding down preserves validity and cannot lower the old
bound, which already lies on the same grid. Induction proves the asserted
meaning of every L throughout the finite computation.

The exact checker regenerates all graph edges, verifies their identities,
builds every prefix, and performs these rational updates. After 94 updates,

    min_(u in C) L_u = 4151/4096 > 1.

One actual source boundary attains W, and its phase state belongs to C.
The resulting w/W>1 is a contradiction. This computation is a finite
inequality certificate for all closed paths, with no source-length or
power cutoff. It does not infer a uniform result from a word census.

For W<100 the least odd state is less than 1801. The checker explicitly
iterates every odd integer 3 through 1801 until it drops below itself;
there are 900 starts and the largest number of odd steps is 51. A cycle
whose minimum is in this set is impossible. Thus the low-minimum case
cannot be an ordinary nontrivial source. Combining the cases proves the
claim.

## What the claim does and does not supply

A globally least-minimum countercycle cannot admit any such powered closed
path. This removes the primitive-one-turn restriction of the old
(A-K,block-count) consumer on this graph. It does not replace that rank in
the other constructions without their own minimum-decrease proofs.

The missing supplier is a closed graph path from one actual ordinary source,
or a larger compatible construction when this graph rejects it. A product
relation for one source lap decides acceptance at every positive power by
finite cycle detection. It is a decision procedure for a specified word,
not a proof that the ordinary-source language is covered.

The evidence also reconstructs the zero-label subgraph: it is acyclic and
its longest path has eight edges. Any word containing nine consecutive
zero labels is therefore rejected at every power. The
[[theory/g0_cycles/L2932_grouped_paired_zero_exclusion/_index|grouped source family]]
has rational members of unbounded minimum with this obstruction, but its
ordinary members are excluded by that separate result. Arbitrary
interleavings remain outside the grouped exclusion.

The result uses multiplier three and forcing +1 in every literal edge.
The native cycles for 3x-1 and 5x+1 do not satisfy these identities;
negative 3x+1 cycles fail positivity. The checker reconstructs all seven
stated native controls without applying the exclusion to them.
