---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/failures
title: "Local balance failures and the surviving image repair"
desc: "Exact finite counterprofiles isolate the missing global lift and preserve finite versus cofinal distinctions."
tags: []
sources: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T07:40:00Z
---

# Local balance failures and the surviving image repair

***

All objects below use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|the native binary matrices]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/_index|exact checker]] recomputes each stated finite
inequality with integers. Decimal logarithms are descriptive.

## Covolume is a mean, not the selected price

Let $P_S(Y)$ run over the $n$-minors of $A$, let $D$ be their largest
degree, and let $v$ be the minimum assignment weight over all $n$-column
subsets. Every minor is divisible by $Y^v$.
The integers

$$J_S=9^{D-v}(Y^{-v}P_S)(8/9)$$

represent the rational Pluecker point of the row space.
Each determinant has at most $n!$ monomials and normalized exponents
between zero and $D-v$. Thus
$|J_S|\le n!9^{D-v}$.
Divide their common integer gcd. A primitive integer Pluecker vector
has Euclidean norm equal to the covolume of its saturated row lattice;
the primitive orthogonal-complement lattice has the same norm of its
Hodge-dual Pluecker vector. Consequently, if $W_{\max}$ is the largest
assignment weight,

$$\operatorname{covol}(\Lambda)
 \le\sqrt{\binom mn}\,n!\,9^{W_{\max}-v}.$$

For $c=n/2+O(1)$, $v=n^3/8+O(n^2)$.
For the maximum, reverse the ordered columns by Monge uncrossing.
With the column endpoints fixed, convexity in the gaps places a
maximum at a selection of the lowest $(1-t)n$ columns and highest
$tn$ columns. In scaled coordinates its leading weight is

$$\frac12\int_0^t(2x-2)^2\,dx
 +\frac12\int_t^1(2x-3/2)^2\,dx
 =\frac7{24}+\frac78t-\frac12t^2.$$

This is maximized at $t=7/8$, giving $259/384$.
Binary perturbations change each exponent by $O(n)$ and therefore
the total by $O(n^2)$. With $b=m-n=n/2+O(1)$ the result is

$$\frac{\log_2\operatorname{covol}\Lambda}{b}
 \le\frac{211}{192}\log_2(9)n^2+O(n\log n).$$

This bounds a product of minima. A determinant increment along a
coordinate flag does not force its old long direction to shorten:
an aligned diagonal extension preserves that direction. A proof for
these native flags must additionally control the new residue classes.

## A native tropical counterprofile

Restrict to the consecutive $n+1$ columns $c,\ldots,c+n$.
For deletion $j$, let $v_j,w_j$ be its minimum and maximum assignment
weights, and put

$$A_j=v_j-\min v,\quad B_j=\max w-w_j,\quad
a_j=3A_j,\quad b_j=2B_j,$$
$$T=\log_2(9)\max_j(A_j+B_j),\qquad
x_j=T-\log_2(9/8)A_j.$$

The tropical cofactor identity makes each row's minimum of
$a_j+3u_{i-k_j}$ and of $b_j-2u_{i-k_j}$ occur at least twice.
One proof duplicates that row in the assignment problem and exchanges
the two copies in an optimum. The corresponding real maximum of
$x_j-\log_2(9/8)u_{i-k_j}$ occurs at the first set of ties.
Also $x_j\ge a_j+b_j\log_2 3$ and the target has $a_n=0$.
Zero coordinates outside these columns are allowed.

At the fixed Thue–Morse $n=24,c=14$ window,
$\max(A_j+B_j)=363$ and $9^{363}<2^{1151}$.
The full specialized lattice has rank $b=11$, and its exact Gram
determinant satisfies

$$\operatorname{covol}(\Lambda)^2
 >2^{\,2b(1151+31\cdot24)}.$$

Thus the profile lies below
$\operatorname{covol}(\Lambda)^{1/b}2^{-31n}$.
The proposed rowwise relaxation cannot prove that lower bound uniformly
on native finite windows. The profile is not an integer kernel vector
and does not refute a bound for actual lattice minima, or a cofinal
version with other constants.

## Repair tested with every local row consequence

Let $r$ be the primitive integer kernel vector on those same $n+1$
columns, and put

$$S=\min_{r_j\ne0}
 \left\lfloor\log_2
 \frac{|r_j|}{2^{v_2(r_j)}3^{v_3(r_j)}}\right\rfloor.$$

Use $r/2^S$ at infinity and $r$ at the two finite places.
All equations and their local linear consequences hold, and each
coordinate satisfies
$|r_j|/2^S\ge2^{v_2(r_j)}3^{v_3(r_j)}$.
At $n=24$, $S=7224$, with real size about $2^{1149.748}$
and primitive integer size about $2^{8373.748}$.

These are different local vectors, deliberately not a common global
integer vector. The example locates the missing simultaneous integral
lift; it does not contradict the product formula.
Adding separate local equations to the tropical relaxation does not
supply that lift.

## Degree, scalar and perturbation tests

The primitive consecutive Thue–Morse vector at $n=36$ exceeds $R_{36}$.
This is a finite failure of that support. A degree/height upper bound
failing at a later order proves no lower bound on the actual size.
No eventual or cofinal failure of consecutive anchors has been proved.
The fixed finite packet in L4488 has its last one at index 886;
its original $M=18n$ windows are zero for every $n\ge60$ and admit the
explicit Gaussian construction. It therefore cannot witness cofinal
failure.

The declared common graph multiplier of L11430 also has a finite
failure. Here the chosen degree is the largest assignment weight
among the pivot and its one-column replacements, minus the common
lowest weight. It is an upper bound for the required polynomial
degree, not a primitive degree after all cancellations.

| Thue–Morse order | Declared degree | $\log_2|d|$ | $\log_2R_n$ |
| ---: | ---: | ---: | ---: |
| 6 | 72 | 212.504 | 693.287 |
| 12 | 474 | 1475.028 | 2763.639 |
| 24 | 3083 | 9724.136 | 11045.047 |
| 36 | 9574 | 30275.758 | 24847.393 |

The last scalar alone exceeds the allowance. This refutes a uniform
finite bound for this declared construction, not optimal cancellation,
an optimal lift, or a cofinal supplier.

A one-bit deformation of the zero word is not a rank-one matrix
update. At $n=24,c=13,M=432$, change the bit at $M+1-c=420$.
After common clearing, the pivot difference is upper triangular
with nonzero diagonal, so has rank 24.
Sparse word structure may still help, but this rank-one repair is false.

## Full saturation repairs a genuine integral loss

In the Thue–Morse $n=6$ degree-45 polynomial kernel, the free-constant
image has determinant
$32327699032050248409253$.
The checker proves rational nullity two and primitive coefficient
content one for its two retained generators.
Polynomial combinations and shifts of these generators keep their
free constants in that same lattice.
The retained degree-169 odd relation has free constants $(1,0)$
outside it. Thus shifting the low-degree integral basis does not
replace full saturation at a higher degree.

At degree 46 the actual evaluated image already equals $\Lambda$.
At degree 120 the fixed period-ten $n=9$ image instead has permanent
index eleven, by L11431. The right repair retains a proper image
when it occurs and asks for a short odd member.

The unresolved link is a cofinal bound on that selected class, jointly
with the full integral preimage and allowed window. None of the
counterprofiles or finite failures closes this arithmetic route.
