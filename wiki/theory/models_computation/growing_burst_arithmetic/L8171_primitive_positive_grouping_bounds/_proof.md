---
name: theory/models_computation/growing_burst_arithmetic/L8171_primitive_positive_grouping_bounds/_proof
desc: "Product floors for positive burst grouping; complete author proof and scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# theory/models_computation/growing_burst_arithmetic/L8171_primitive_positive_grouping_bounds/_proof


Use the coordinates and actual valuations of
[[theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice/_proof|L8170]].
Write |p|_p=p^{-1}. Products below multiply all d form values at the
places infinity, 2 and 3. At infinity and 3 the forms are coordinates;
at 2 they are the total sum and the d-1 offset coordinates. All their
determinants are one.

For ungrouped coordinates z, direct cancellation gives

\[
P(z)=\frac{w_0}{2^D}\prod_{j=0}^{r-2}
 \frac{2^{e_j}-1}{3^{v_3(2^{e_j}-1)}}. \tag{1}
\]

If g is the full gcd of any d-coordinate grouped vector and
 g_* = g/(2^{v_2(g)}3^{v_3(g)}), division by g changes the product by
exactly g_*^{-d}. The factors of two and three cancel between the places;
other common factors do not.

## One full positive group

Each burst satisfies n_{i+1}+1<(3/2)^{k_i}(n_i+1). Thus, for
A_r=sum_{i<r}k_i and N=sum_{i<r-1}k_i,

\[
v_{r-1}<3^N v_0 2^{k_0-A_r}
 \le 3^{N+v_3(v_0)}. \tag{2}
\]

The last inequality uses the hypothesis 2^{A_r-k_0}>=w_0. Let
 t=v_3(v_{r-1}) and w=v_{r-1}/3^t. It follows that t<N+v_3(v_0), so
C=2^Dv_{r-1}-X has v_3(C)=t. Since X is odd, C is odd as well.
For b=gcd(w_0,w), the part of gcd(X,C) prime to six is exactly b:
the identity X+C=2^D v_{r-1} identifies their common factors away from
2 and 3. Substituting in the two-coordinate product gives

\[
P_{\mathrm{prim}}(X,C)
 =\frac{w_0}{b}\frac{w}{b}\frac{C}{X+C}. \tag{3}
\]

The first two factors are positive integers. As C>=U_0 and C/(X+C)
is increasing in C,

\[
P_{\mathrm{prim}}(X,C)\ge
\frac{2^{e_0}-1}{3^{k_0}v_0+2^{e_0}-1}>0. \tag{4}
\]

Since A_r-k_0>=r-1, every fixed original eventually satisfies the
hypothesis. The constant in (4) depends only on its first burst. This
includes arbitrarily large later tails and primitive cancellation.

## Arbitrary positive partitions with e=1

Suppose all intervening e_i=1 and all k_i<=K; put G=K+1.
For a part I let s=min I, t=max I. Its coordinate is

\[
\sum_{j\in I}U_j=2^{a_s}3^{b_t}C_I,
\qquad C_I=\sum_{j\in I}2^{a_j-a_s}3^{b_j-b_t}.
\]

The first summand is the unique odd summand; the last is the unique
three-unit. Thus C_I is prime to six, and

\[
C_I\ge 2^{a_t-a_s},\qquad
C_I\ge 3^{\sum_{i=s+1}^{t}k_i}. \tag{5}
\]

At most m-1 adjacent gaps are uncovered by all intervals [min I,max I]:
each uncovered cut separates disjoint unions of whole parts, so c cuts
need at least c+1 parts. Overlaps only increase total covered length.
There is also the terminal gap from a_{r-2} to D, of size at most G.
Consequently

\[
\sum_I(a_{\max I}-a_{\min I})\ge D-mG,
\]

\[
\sum_I\sum_{i=\min I+1}^{\max I}k_i
 \ge\sum_{i=1}^{r-2}k_i-(m-1)K. \tag{6}
\]

X is odd and the group containing the last offset is a three-unit. Hence
the full grouped gcd g is prime to six and divides v_0. The exact grouped
product is w_0 product_I C_I/(2^D g^{m+1}). Apply (5)--(6) separately
to obtain both claimed inequalities.

These inequalities use positivity of every offset, hence the positive-one
carry. For 3x-1 the offsets have the opposite sign and this positive-grouping
argument is unavailable. The analogous positive-carry algebra alone cannot
exclude the 5x+1 cycles: it is a product bound, not a termination argument.
The research sketch explains its conditional large-Q implication and the
small-Q case that this implication leaves open.
