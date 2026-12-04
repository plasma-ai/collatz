---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/thirding_bounds
desc: "Stable thirding bounds the seed defect, but local shadow bounds and a forcing-scaled strip do not force a cyclic literal correction."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/thirding_bounds

***

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/ternary_corrections|ternary quotient]]
is ordinary and periodic, but switching between S/3 and |U|/3 can
create large forcing defects. This page tests replacing that seed
by floor(S/3), bounding its correction and treating unchanged good
edges as integer blocks. None of these tests proves unit-source
nonemptiness.

## A fixed-height unit family with unbounded switching defects

For every integer k>=0 take the finite rows
$$P=(7+48k,11+72k,17+108k),$$
$$Q=(17+384k,26+576k,40+864k).$$
Their valuations are (0,0,0) and (0,1,3), and both satisfy the
ordinary unit recurrence with alpha=(1,1). Their odd cores exceed
one and are units modulo three. The ternary selection gives
$$B=(8+144k,5+168k,19+324k),\qquad
f=(-14-96k,23+144k).$$
Thus no bound depending only on these local heights and exponents
can bound the switching defect. Substitution proves all k; the
evidence additionally checks finite carry columns at specified k
through 10^8. These rows are not a periodic source, so a theorem
using the complete closed unit source remains outside the example.

## Stable thirding repairs the defect estimate

For an ordinary source at forcing d put
$$T_i=\lfloor S_i/3\rfloor,\qquad r_i=S_i-3T_i\in\{0,1,2\}.$$
The row T is ordinary and periodic. In the source domain under
discussion S_i>=3, so it is positive. Its exact forcing is
$$f^T_i=\frac{d(1+2^{H_i})+3r_i-2^{\alpha_i}r_{i+1}}3.$$
Consequently
$$\frac{d(1+2^{H_i})-2^{\alpha_i+1}}3
\le f^T_i\le\frac{d(1+2^{H_i})}3+2.$$
This local bound does not depend on the magnitudes of P and Q.
In the preceding family,
$$T=(8+144k,12+216k,19+324k),\qquad f^T=(0,2).$$
The fixed correction E=(-1,-1,-2) gives an exact unit row
R=(7+144k,11+216k,17+324k). This repairs that finite example,
but T uses only S and does not establish a global consequence of U.

## A small local forcing defect does not bound the target error

Consider the literal recurrence in the fixed alpha phases and the
bound |R_i-S_i/3|<=C. For C=4, use
$$P=(7,11,17,26),\qquad Q=(31,47,71,107),\qquad
\alpha=(1,1,1).$$
These are ordinary unit donor paths with changing endpoint height.
The initial bound restricts R_0 to 9,...,16. Deterministic literal
propagation rejects every one:

| R_0 | first failing phase | R there | S there |
|---:|---:|---:|---:|
| 9 | 1 | 14 | 58 |
| 10 | 3 | 64 | 133 |
| 11 | 3 | 40 | 133 |
| 12 | 3 | 64 | 133 |
| 13 | 3 | 64 | 133 |
| 14 | 2 | 34 | 88 |
| 15 | 2 | 35 | 88 |
| 16 | 1 | 32 | 58 |

For C=16 a second exact failure is
$$P=(127,191,287,431,647,971,1457,2186),$$
$$Q=(511,767,1151,1727,2591,3887,5831,8747),$$
with seven alpha exponents equal to one. Every initial integer
197<=R_0<=228 fails by phase seven. All donor odd cores are greater
than one and coprime to three, and all finite upper carries are retained.

The evidence family starts with
P_0=k*2^(n+1)-1, Q_0=l*2^(n+1)-1, where (k,l)=(2,5) for odd n
and (1,4) for even n. It follows n+1 common phases, choosing the
largest common power-of-two divisor at each step. At C=1,2,4,8,16,
the first failing n are respectively 1,2,2,3,6. Only these radii
are asserted. These finite paths satisfy neither a prescribed closed
source nor a returned-sum seam. They refute a local shadow estimate,
not every source-conditioned correction bound.

## The complementary dynamics retains the minus control

On a block where both donors are odd and alpha=1, write
$$S_i=3K_i-2,\qquad K_{i+1}=3K_i/2,\qquad R_i=K_i-c_i.$$
Suppose K_i,c_i are integers, R_i>0, c_i is nonzero and
nu_2(c_i)<nu_2(K_i). Then low(R_i)=low(|c_i|), and the literal
target equation is exactly
$$c_{i+1}=\frac{3c_i-\operatorname{low}(|c_i|)}2.$$
For c_i>0 this is nondecreasing and fixes precisely the powers of
two. It is the normalized minus-forcing dynamics, with the valuation
restriction essential. At K=12,c=4 the formula predicts c_next=4,
but R=8 propagates to 16 and K_next=18, giving c_next=2 instead.

The 3x-1 cycle through 5 gives normalized values 5,7,10=2*5.
The cycle through 17 gives
17,25,37,55,82,122,182,272=16*17. Thus the minus controls actually
occur in the local complementary mechanism; their relevance is not
merely absence of the original odd-half source antecedent. This local
identity does not extend across arbitrary changing-height source phases.

## A forcing-scaled strip is not complete on the controls

A proposed periodic target bound is
$$W(R)=\max_i\frac{|3R_i-S_i|}{d(1+2^{H_i})}\le1.$$
Enumerate every positive t-word v of total a with D dividing d*rho(v).
For each, form its canonical q with minimum zero and all nonnegative
common shifts. It suffices to check shifts until every 3R_i>=S_i:
thereafter each absolute discrepancy is nondecreasing. To count all
scales with W<=1, continue until this monotone region also has W>1.
This gives the complete minimum and admitted-scale count over all
ordinary targets in these phases, including all dyadic scales.

| d | canonical targets | relevant scales | scales with W<=1 | minimum W |
|---:|---:|---:|---:|---:|
| 59 | 0 | 0 | 0 | none |
| 2741 | 0 | 0 | 0 | none |
| 5063 | 14 | 14 | 0 | 504/83 |
| 2617 | 504 | 513 | 8 | 2384/7851 |

The forcing-5063 target attaining its minimum has
q=(1,1,1,0,0,0,1), the target in the ternary correction account.
Here
$$3R-S=(13603,27999,49593,40992,61488,92232,34587).$$
The half cell is inhabited but no target lies in the proposed strip.
This refutes the forcing-covariant completeness assertion only; it
is not a unit-source counterexample.

At 2617 the minimum is attained by
$$q=(0,0,1,1,0,0,0,1,0),\qquad v=(3,2,1,1,1,2,2,2,1),$$
$$R=(23621,9185,15086,25246,20243,31673,24409,37922,14875),$$
$$3R-S=(2384,894,1341,5937,2490,1118,-470,-705,717).$$
It has k=6693, D*k=87577905, lies in R<S and has primitive ranks
9 and 15. All cyclic equations, odd cores, disjointness from the
source and terminal carries are checked. The positive-box condition
R<S is still not proved complete for arbitrary inhabited half cells.

## Integer amplitudes on an unchanged good block

Suppose the correction to B preserves its forcing on L consecutive
edges starting at i. Put A_j=sum_(k<j)alpha_(i+k), A=A_L.
Then every ordinary solution of the homogeneous correction equations
has the exact form
$$E_{i+j}=3^j2^{A-A_j}m,\qquad 0\le j\le L,\quad m\in\mathbb Z.$$
Indeed E_(i+j)=3^j*E_i/2^A_j; integrality at j=L forces 2^A
to divide E_i, and this condition also suffices at all intermediate
phases. For targets in R<S, the complete allowed m interval is the
intersection of
$$1-B_{i+j}\le3^j2^{A-A_j}m\le S_{i+j}-B_{i+j}-1.$$
Exact valuations of R and the boundary equations still have to hold.

For the forcing-5063 seed, preserving all five good edges gives
$$ (E_1,\ldots,E_6)=(256,384,288,432,648,243)m,
\qquad -61\le m\le122.$$
After allowing changes at good edges 1 and 2, the remaining block is
$$ (E_3,\ldots,E_6)=(32,48,72,27)m,
\qquad -650\le m\le1300.$$
The exhibited complete target has m=427. The block parametrization
therefore retains useful exact integer choices, but their nonempty
individual intervals do not prove simultaneous cyclic solvability.

**Remaining link and repair.** Local forcing bounds survive stable
thirding; fixed correction radii and frozen good edges do not suffice
under their tested hypotheses. A global correction can change good
heights and use the exact integer block amplitudes while retaining
both source modes and the complete boundary. Proving its feasible
set nonempty at unit forcing is still open. The full target consumer,
including positivity and original rank decrease, is already available.
