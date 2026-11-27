---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/binary_refinement
desc: Paid image-coordinate transfer, primitive directions and adaptive binary enlargement recover complete minima with exact index, root and dual-character accounting.
tags: []
sources: []
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/binary_refinement

***

All assertions here are author-recorded. The new complete image has
Hermite basis (alpha,beta),(0,gamma), with alpha,gamma powers of two.
Membership of an integer row w means alpha divides w_1 and gamma
divides w_2-(w_1/alpha)beta. The metric is the complete Q at that cut.

## Transfer and refinement

Start with a basis of a sublattice of power-of-two index in an old
complete image. Multiply each row by the least required power of
two for membership in the new image, then Gauss-reduce with the
new Q. Each row retains its original-bank root or nonroot status;
independence ensures the second reduced length bounds the nonroot
minimum. The new sublattice again has power-of-two index.

Every proper such sublattice with basis u,v has at least one of
u/2,v/2,(u+v)/2 in the full lattice: the quotient has an element
of order two. Adjoining it reduces the index by two. Repetition
recovers the full image and never increases either successive
minimum. If g_L and g are the old and full bank-value generators,
the index factors exactly as

$$
[\Lambda:L]=(g_L/g)
[\Lambda\cap\ker(Y,1):L\cap\ker(Y,1)].
$$

Both factors are powers of two. Large index need not buy a short
second vector; it can shorten only an already short root direction.

A faster variant first makes both carried directions primitive in
the new lattice. A basis vector's integer scalar content is a
power of two, because its determinant is a power of two. Divide
by that content and multiply by the least power restoring new
membership. This can divide the old row. After Gauss reduction,
repeat until neither individual row can be divided. Every proper
division decreases the finite index.

If the sublattice is still proper, its mixed half belongs to the
full lattice. Choose (u+v)/2 or (u-v)/2 to make its inner-product
term nonpositive, adjoin it, and repeat reduction and primitive
division. Two such mixed steps either reach the full image or give

$$
R_{\rm new}^2\le R_{\rm old}^2/2.
$$

To prove this, put x=l^2<=y=R^2. After one mixed step the two
successive squared minima are bounded by min(x,(x+y)/4) and
max(x,(x+y)/4). After the second, the second is at most
max(min(x,(x+y)/4),(5x+y)/16)<=y/2. Intermediate reduction and
primitive divisions can only improve these inequalities. This
is a contraction at one fixed metric, not a bound on metric
changes between normal orders.

Two mixed steps do not generally recover the full image or give
a factor-two approximation. In Euclidean Z^2, start with
span((1,679536967323),(0,2^40)). After those steps and all
primitive divisions, the resulting basis is
((-16583,-27261),(-65551,21739)). Its index is 2^31 and its
second squared length is 4769517722, while the full squared
second minimum is one. This one example refutes every proposed
factor smaller than sqrt(4769517722); by itself it does not
disprove the existence of an arbitrarily larger universal factor.

The adaptive repair continues until the exact desired bound passes
or the full lattice is reached. It never reseeds from a new
optimum. Its decision is exactly the complete second-minimum
decision. The binary index guarantees termination; starting at
squared second length L_0, at most
2+2 ceil(max(0,log2(L_0/T^2))) mixed steps suffice to reach length
T or the full image, allowing a final partial cycle.

On the retained critical grid this passes 132 of 133 normal
transitions; n=60 is the sole complete-lattice failure. At n=89,
two mixed steps fail the 2/5 rate although the full image passes.
Adaptive refinement uses twelve mixed steps and 36 individual
binary factors to pass, leaving index 2^95. The paired/alternating
grid passes 90 of 100 and the actual/control grid 55 of 109.
These are finite tests, not an H1 selection theorem.

## Area and imbalance

For reduced lengths l<=R, area A and angle phi, define
T=log2(A/B_n^2)+log2(R/l). Then exactly

$$
2\log_2(R/B_n)=T-\log_2\sin\phi,\qquad
\sqrt3/2\le\sin\phi\le1.
$$

If d is the binary logarithm of the ordinary image determinant,
signed membership exponents e_1,e_2 and b binary enlargements
give d'=d+e_1+e_2-b. The metric area is
log2 A=d+(1/2)log2 det Q. Thus the full real change, arithmetic
membership and imbalance must be estimated together. At critical
n=60 the full normalized area term is approximately -0.139295
and the imbalance term approximately 1.604163. A small area
does not resolve the failed second-minimum estimate. Degree
extension supplies the [tested repair](block_metric.md).

## Exact short-dual certificates

For a complete reduced basis u,v with determinant 2^D, write
u=2^s(b,-A), gcd(A,b)=1. Its character Az_1+bz_2 has value
ideal 2^V Z with V=D-s. Put
pi_(A,b)^2=(A,b)Q^(-1)(A,b)^t. The root/value area identity and
the reduced angle give

$$
(2^V/\pi_{A,b})^2\le\lambda_2^2
\le(4/3)(2^V/\pi_{A,b})^2.
$$

This character is extracted from the lattice, not assumed to be
the original bank. At critical n=28 and n=60 it is
A/b=-477373967020867846/7625597484987, with V=140 and 172.
At paired n=28 and n=29 it is -11520/50857, with V=47.
These negative rational roots do not obstruct the first vector
from being nonroot at a positive bank.

The simplification alpha=1 for every legal source is false.
The gap list (1,1,1,6,4,3,0,0,0,0,6,6,0) has a positive
ordinary-three realizer 843721074306. At n=6 it gives
(alpha,beta,gamma)=(4,7670883828,8589934592), with original
bank 843721074307. Its source begins
(1,2,4,504,7680,57344,0,0,0,0,4128768,264241152).
The signed-three and five realizers of the same complete finite
word also have alpha=4; the checker verifies every ordinary step.

For odd b, combining the two character congruences gives only
v2(A-b theta)>=min(V,E)-v2(alpha), because
alpha(A-b theta)=(A alpha+b beta)-b(beta+alpha theta).
For even b, v2(b) must also be retained, and A/b is not
automatically a 2-adic-integral bank. No uniform order bound on
v2(alpha), and no cofinal cheapness theorem for these extracted
characters, is assumed.
