---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions
desc: "The literal one-drop law, original supplier family, height locality and fixed-recipe event convention."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions

***

Let alpha=log2(3), and let E/K run through sufficiently large upper continued-fraction convergents. Choose ell in {1,2,3,4} congruent to K modulo four, put M=(K-ell)/4 and k=E-6M-(ell-1). The one-drop law, abbreviated UOD, chooses each of M permutations of (1,1,1,3) independently and uniformly, then appends ell-1 ones and k. Each of the four distinct permutations has probability one quarter.

Original canonical forms use h_i=floor(log2 x_i), a common H>=max h_i, and l_i=2^(H-h_i). Order the three labels by their placed values l_i*x_i. In that order a triangle has vector (l_j-l_k,l_k-l_i,l_i-l_j), divided by the gcd of its nonzero entries; if all three weights agree the fallback is (1,-2,1). Inactive coefficients are removed, so a two-active presentation is its primitive ordinary pair. Permuting a presentation changes only its orientation except for the stated all-equal fallback convention. The original bounded family is qT+p(e_s-e_t), where t is a triangle presentation label, s is a distinct label of the same height, p,q are nonzero coprime integers with |p|,|q|<=3, followed by actual combined primitive division. Ordinary pairs are also original members. Arbitrary localized-ring combinations are not added to that family.

For nonzero T, s=v2(DT), t=v3(DT), u=sign(T)2^(-s)3^(-t), so N(T)=uT. A close gap means 0<|N(T1)-N(T2)|<2. The no-strict-original event means every nonzero member of the preceding original family has norm at least one.

A UOD word has M independent uniform permutations of (1,1,1,3), at most three
terminal rows of exponent one, and one closing exponent k. Its period K and
exponent sum E are an upper convergent pair for alpha=log2(3). Thus
D=2^E-3^K>0, rho=3^K/2^E<1, and k=(alpha-3/2)K+O(1). The literal states
x_i=n_i/D have positive odd n_i. D is prime to six. All indices in an arc
below are in 0,...,K-1, and a forward interval from the smaller to the larger
index does not cross the closing row. Let A_i be the cumulative exponent sum,
P_i=3^i/2^A_i, and h_i=floor(log2 x_i). Write N(y)=|y||y|_2|y|_3.

A fixed recipe consists of labels, integer coefficients, and proposed heights
and normalizing branches. Its coefficients are fixed before exposing any
chosen fresh block. A real recipe event is intersected with the event that
this proposed recipe is the actual one. We bound that intersection by the
appropriate fixed linear or congruence event, rather than conditioning on
realization.

At block boundaries, P grows by R=81/64. Inside a block its relative
multiplier lies in [3/8,27/8]. Positive phase correction gives

    P_i x_0 <= x_i <= P_i x_0/rho.

For all sufficiently large convergents rho>1/2. A height band of width W
therefore lies in an interval of at most 16W+128 rows; that interval has
exponent sum at most 3(16W+128). These deliberately loose constants also
include the terminal rows of exponent one. There are O(J+1) possible labels
with height at most J, independently of K, once the minimum height is positive.

Let delta=1-rho. The return offset T=x_0 delta lies in [1/6,64]. To see the
upper bound, write T=(rho/3) sum_i P_i^(-1). Group the four terms of every
complete block, bound each partial inverse multiplier by 8/3, and sum the
geometric series with ratio 64/81. The terminal at most three terms do not
spoil 64. The first term supplies the lower bound. The minimum height tends
to infinity because delta tends to zero. In particular every draw has minimum
height at least b0=floor(log2(1/(16 delta))), since its minimum state is at
least 3x0/8. Thus b0 is a deterministic lower bound tending to infinity.
Also x_0<=C3^K since D>=1 and the
same reciprocal-product sum bounds the literal numerator. Consequently the
largest height is at most C_0 K, whereas k>=c_0 K for large K. These elementary
bounds suffice below; no logarithmic lower bound on the closing defect is
assumed.
