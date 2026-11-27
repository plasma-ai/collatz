---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_content
desc: Full-prefix content, the nominal versus exact precision distinction, and the absence of a free terminal recurrence dividend.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_content

***

## Prefix and primitive image

For $(a,\eta)=(3,1),(3,-1),(5,1)$ use $y=(a-2)x+\eta$.
The prefix map on a local affine pair is

$$
\Pi_s(X,V)=\bigl(a^o(a-2)X,\ \eta(a^o+E)X+2^sV\bigr).
$$

It evaluates to $2^s(Xy_s+V)$ at the original integer, by
[[theory/g1_tower/L3183_growing_phase_pullback/_index|L3183's complete pullback identity]].
Let $\Lambda_W$ denote the pair lattice giving divisibility $2^W$
at a specified compatible residue. For a rank-two local image $J$,
determinants give

$$
[\Lambda_{s+W}:\Pi_sJ]
=a^o(a-2)[\Lambda_W^{\rm local}:J].
$$

This identity gives no bound for a useful primitive direction.

For $a=3$, first divide the local gcd and pay its two-part in the
precision. Suppose thereafter $\gcd(X,V)=1$ and $X\ne0$. The global
content is $2^b3^e$. If $3\mid X$, then $e=0$; otherwise

$$
e=\min\bigl(o,v_3(\eta E2^{-s}X+V)\bigr).
$$

The prefix determinant excludes other odd primes. If $3\mid X$,
the term $2^sV$ excludes three. Otherwise the slope has valuation
$o$, and adding the intercept term $\eta3^oX$ does not alter the
minimum with $o$. These observations prove the formula. Unnormalized
local three-content cannot be counted as new prefix agreement.

At nominal local precision $W$, the full primitive surplus is

$$
s+W+e\log_2 3
-\log_2\left(3^o|X|+|\eta(3^o+E)X+2^sV|\right).
$$

The two-part cancels between precision and height. Dropping the
intercept yields an upper bound, not a sufficient supplier. At $s=o=0$,
take $X=1$, $V=2^{2W}-(M+1)$ for fixed positive $M$. The primitive
original form is $z+2^{2W}-M$, with exact valuation $2W$ at $M$.
Its slope margin diverges while its full surplus tends to zero.

For $a=5$ the prefix determinant involves primes $2,3,5$; the
three-only content split is invalid.

The related convex gap-one calculation in
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162]]
is a restricted comparison, not a ban on all growing directions.

## Nominal horizon and a counterexample to its overextension

[[theory/g1_tower/L3180_equal_clock_horizon/_index|L3180 proves the uniform equal-clock horizon]]
for $\prod_i1^{d_i}0$ with $1\le d_{i+1}-d_i\le h$.
It permits any common positive zero count, any number of macros at
least two, and any starting cut. Its $O_h(d_i^{3/2})$ bound loses
against quadratic original-prefix cost in the three-free nominal
subcase. It says nothing about extra exact valuation.

That distinction has an exact witness on $d_0=4$,
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$.
Start at anchor 40, clock $s=1370$, with $r=4,k=2,L=71$.
Its complete growing-phase image has nominal precision 1938, with
the nominal slope-only upper bound below $-170$. Intersect that same
image with an additional future congruence and take the retained
primitive direction:

| Future requested precision | Exact primitive precision | Three-exponent of raw gcd | Exact surplus interval |
| ---: | ---: | ---: | --- |
| 4000 | 4000 | 0 | (880,881) |
| 8000 | 8002 | 0 | (2884,2885) |

The assets retain the coefficients and full raw content. The checker
reconstructs the complete image and verifies membership, gcd, residue
valuation, noninteger roots, and both surplus bounds using integers.
These choices consume future data. They refute an exact-surplus bound
from the nominal window alone; they do not give an all-H1 selection law.

## Terminal factor and saturation

L3183 gives terminal numerator $P^{k-1}$ times the initial numerator.
After pullback the same factor multiplies the full coefficient gcd,
so primitive normalization gives the identical pair. Counting its
$(k-1)O$ three-exponent as a second gain is false. Mirrored windows
ending at anchors 12,20,40 test this identity as well as the forward
window test. A coupling to a different future relation would be new
input; separate congruence lattices do not supply it for free.

If $[\Lambda_K:J]=2^\alpha m$ with $m$ odd, then
$J^{\rm oddsat}=J+2^\alpha\Lambda_K$ has index $2^\alpha$.
The primitive directions of vectors with odd coefficient gcd in $J$
are precisely the primitive integer vectors of this odd saturation.
This is a primary-decomposition identity, not a height theorem. For
$J=2\Lambda_K$ it contains no primitive integer vector: dividing even
content changes the claimed precision. No universal half-precision
optimum is presumed.

For a rank-one Hankel pencil with determinant $aX+b$, a prime is
coefficient content only when it divides both $a$ and $b$. Singularity
of the constant matrix tests only $b$, so it is not a sufficient
coefficient-content criterion. Rotation or cyclotomic divisors would
need both conditions and a quantitative growth argument. The finite
global-kernel content tests supply no such cofinal law; they do not
rule out content in other directions.
