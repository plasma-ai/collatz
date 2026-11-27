---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/jets
title: "Reversed jets, root rank and the source budget"
desc: "Conditional useful rows, full and discounted indices, and exact limits of three sufficient counting estimates."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:35:42Z
---

# Reversed jets, root rank and the source budget

***

Fix a guarded positive binary chart qy'=py+(p-q)epsilon with p>q>=2
coprime. Put R=p-q, r=p/q, beta=q/p, b=N+1, n=N+1 and
L=floor(alpha N),0<alpha<1. Let Lambda be the saturated integer kernel
of T_(t,i)=epsilon_(b+t-i). The source-price consumer requires a useful
row B with r^(N+1)|B(beta)|>||B||_1 and a height affordable by this one
y_0. Subexponential H_beta suffices when kappa=alpha log q-log r>0.
Logarithms in these rate estimates are natural logarithms.

## A conditional constructor that handles exact roots

For A=sum_(i=0)^N a_i X^i define the integral reversed Hasse jets

    J_j(A)=sum_(i=0)^(N-j)binom(N-i,j)a_i p^(N-i-j)q^i.

For H>=1 set k=min(N,floor(log_p H)) and choose the least nonnegative
t_j with p^(t_j+j+1)R^j>Hq^(N+1). The lattice J is cut out from
Lambda by p^t_j|J_j(A),0<=j<=k.

[[theory/models_computation/growing_burst_arithmetic/L8215_reversed_jet_constructor/_index|L8215 proves that any nonzero A
in J with ||A||_1<=H<Rq^L yields a useful B in the same kernel]]. It
uses the first nonzero reversed jet after exact-root division. The
single-value version is false: [[theory/models_computation/growing_burst_arithmetic/L8216_single_jet_deflation/_index|L8216
gives an explicit N=24,9/8 root trap]] satisfying every value congruence
whose quotient fails the useful-value inequality. Neither result asserts
existence of the required short A.

## Generic full-index box: a proved budget failure

The ambient jet index is I_ambient=p^(sum t_j). The actual kernel index
I_Lambda=[Lambda:J] can be smaller. A simple sufficient certificate uses
the box0<=a_i<=h, integer h>=1, H=nh:

    (h+1)^n > (H+1)^L I_ambient.                         (1)

Two equal images give a nonzero difference in J of l1 norm at most H.
Assume also H<Rq^L. This is a valid finite sufficient condition.

If log H=o(N) and log H tends to infinity, the full jets cost

    log I_ambient >= (log q/log p) N log H-o(N log H).

After the L digit equations the box has at most
(1-alpha)N log H+o(N log H) available. Hence(1) fails at every fixed
alpha>log r/log p. The source consumer needs alpha>log r/log q;
since log q<log p, the two permissible ranges do not overlap.

The same problem remains at exponential height. Suppose
log H=h_0 N+o(N),0<h_0<kappa. This implies h_0<log p, so the root cap
k<N for large N. Direct summation of the positive precisions gives

    N^-2 log I_ambient
      =h_0 log q/log p+h_0^2 log(p/R)/(2(log p)^2)+o(1).

Condition(1) would require

    1-alpha>log q/log p+h_0 log(p/R)/(2(log p)^2),

again outside the source-paying regime. These are failures of a specified
sufficient certificate. They are not lower bounds for the true shortest
useful vector or impossibility theorems for a source-specific construction.

| p/q | Full box cannot work above this alpha | Subexponential source price needs alpha above |
| --- | --- | --- |
| 9/8 | log(9/8)/log9 | log(9/8)/log8 |
| 243/128 | log(243/128)/log243 | log(243/128)/log128 |
| 2187/2048 | log(2187/2048)/log2187 | log(2187/2048)/log2048 |

## Stronger repair: two dimensions per root

If A=(pX-q)^s B is in Lambda and ||A||_1<Rq^L, exact-root removal
gives all predecessor equations

    sum b_i epsilon_(k-i)=0,
    b-s<=k<=b+L-1, deg B<=N-s.                          (2)

For one division the convolution c of B satisfies q c_k=p c_(k-1)
on the previous window. The full q-power divides the initial c, and its
absolute value is less than that power. Thus c vanishes, giving one more
predecessor equation. Repeat with the longer window; the norm threshold
continues to hold. All indices in(2) are at least1.

Let T_s be the resulting(L+s)-by-(N-s+1) matrix. If it has full row
rank, the space containing these short vectors with root order at least s
has dimension at most d-2s, d=n-L. Therefore d-2s+1 independent short
vectors satisfying just jets0,...,s-1 would yield one with root order
below s and hence a useful quotient. This avoids imposing every possible
root jet, but it must pay for those independent vectors.

For a d-dimensional integral lattice J with Euclidean successive minima
lambda_i, choose shortest independent vectors greedily and an orthonormal
basis adapted to their flag. Scale direction i by1/lambda_i. A lattice
vector whose last nonzero coordinate is i had norm at least lambda_i;
earlier directions are scaled by at least1/lambda_i. The transformed
lattice therefore has minimum norm at least1. Packing radius1/2 balls
gives, with V_d the unit-ball volume,

    product lambda_i<=2^d det J/V_d<=d^(d/2)det J.

The last inequality follows from the cube of side2/sqrt(d) inside the
unit ball. Original integral lattice vectors have Euclidean norm at least1.
Consequently, for1<=2s<=d, the exact sufficient criterion

    H^(4s)>n^(2s)d^d I^2 Delta_Lambda^2,                (3)

with I=[Lambda:J] and Delta_Lambda=det Lambda, forces
lambda_(d-2s+1)<=H/sqrt(n). This supplies the desired independent l1
vectors. A saturated kernel basis gives Delta_Lambda^2 by its exact Gram
determinant; no nonsaturated basis or unpriced determinant is substituted.

Even this stronger certificate misses the budget at full jet index. Put
s=theta N+o(N), log H=h_0 N+o(N),0<theta<=(1-alpha)/2. In the paid
regime0<=h_0<kappa all relevant leading precisions are positive, and

    N^-2 log I=theta(log q+h_0)
                 -(log p+log R)theta^2/2+o(1).

Even discarding the nonnegative Gram and dimension costs,(3) would need

    h_0>=log q-(log p+log R)theta/2
        >=log q-(log p+log R)(1-alpha)/4.              (4)

The latter exceeds kappa by

    log r+(1-alpha)(log q-(log p+log R)/4)>0.

Indeed kappa>0 and alpha<1 imply p<q^2, and R<p gives pR<q^4.
Thus(3) with full index cannot be the required supplier. Failure of full
rational rank in T_s gives a finite recurrence of degree at most L+s-1
on N-s+1 starts; a suitable gluing chain remains a separate requirement.
Rank loss only modulo3 is not a rational recurrence.

## Actual index: exact first tests, including genuine savings

For the three required charts p is a power of3 and q is a unit modulo3.
If T restricted to columns0,...,N-s has rank L modulo3, adjoining the
first s jet rows has rank L+s modulo3: their last s coordinates form a
triangular block with unit diagonal. The unit Smith factors of T at3
ensure that every modular kernel vector lifts to an exact integer kernel
vector. The same fact for the combined matrix makes the jet residues
arbitrary, including unequal precisions. Therefore

    [Lambda:J]=p^(sum_(j=0)^(s-1)t_j).                 (5)

Other-prime Smith factors and original source conductors are not discarded.
Equation(5) holds on all28 retained ladders at the fixed ceiling source
U_(3/2),1 and the three complete finite ordinary realizers.

| Chart; N | H=N^2 | Full root-cap jet count | Minimum l1 among exhibited basis rows |
| --- | --- | --- | --- |
| U_(3/2),1;24 | 576 | 6 | 672564085 |
| U_(3/2),1;48 | 2304 | 8 | 833584212099 |
| U_(3/2),1;80 | 6400 | 8 | 1760906515760 |
| 9/8;24 | 576 | 3 | 17596088 |
| 243/128;24 | 576 | 2 | 3067101 |
| 2187/2048;24 | 576 | 1 | 67760 |

These displayed norms are upper bounds from particular vectors. No shortest
vector claim follows. The evidence checks each basis by original kernel
membership, all preceding jet congruences, and its exact Gram determinant.
At N=24 the extended ranks for s=1,2,3 are19,20,21, giving dimensions5,3,1.
At N=48 they are full for s<=6, and at N=80 for s<=8. All23 applicable
instances of sufficient inequality(3) fail; they do not prove vector absence.

Two further finite words at N=8,L=6 distinguish kinds of discount:

- For1011001111111110, Lambda is generated by X-1,X^2-1,X^3-1.
  The scalar-jet discount is p^5. This is a degree saving, so the
  homogenizing factor p^N must not be counted as new arithmetic.
- For0110110111000100, the saturated kernel contains the full-degree
  row(-6,-1,2,-5,2,0,1,0,3). Its last-coordinate image and its scalar-jet
  image are exactly3Z in all three charts. The discount is exactly3,
  without a degree drop.

All six realizers keep every native parity and original bank. The second
word's ordinary sources in the three charts are191717680128107,
13474723666793649704310786528688807, and
6385557274043798733351478023980627911242011421500506095.
These changing-source finite witnesses give no cofinal saving.

At alpha=3/4, polynomial-height box counting would still need a leading
discount of at least

    [alpha-log r/log p]N log H

before further box factors. The respective coefficients are approximately
0.696395,0.633302,0.741461. This is the bill for this construction, not
a necessary property of every hypothetical divergent orbit.

## Weighted repair and its additional division price

Because the source lemma pays H_beta, try coordinate bounds
h_i=floor(H_w r^i/n). They have sum beta^i h_i<=H_w. Use their exact
unweighted sum H in the jet thresholds and their exact digit-row ranges
sum_i T_(t,i)h_i+1 in the count. At N=24,H_w=576 the log of domain
count divided by the full image bound is respectively
-351.680644,-242.333678,-544.587143,-210.111535 for the ceiling control
and the three required charts. Exact integer comparisons, not rounded
logarithms, establish failure of these sufficient counts.

Root removal also has a different weighted price:

    A(beta X)=q^s(X-1)^s B(beta X),
    H_beta(B)<=binom(N,s)q^(-s)H_beta(A).

[[theory/models_computation/growing_burst_arithmetic/L8217_weighted_deflation_factor/_index|L8217 refutes using the old
factor R in this weighted norm and proves the inverse-difference bound]].
Its cubic counterexample lies in an all-zero finite GE kernel and has a
positive ordinary realization with the required coset and conductor.

Even granting the construction an optimistic weighted price, its standard
global row-range estimate does not fit the paid regime. Suppose
log H_w=h_w N+o(N),0<=h_w<kappa, and put u=h_w+log r<log p. The
weighted box has leading log-volume(h_w+(log r)/2)N^2; the generic L
row ranges cost alpha uN^2, and the full root-cap index costs

    [u log q/log p+u^2 log(p/R)/(2(log p)^2)]N^2.

The remaining leading amount is

    [1-alpha-log q/log p]u-(log r)/2
         -u^2 log(p/R)/(2(log p)^2),

negative at alpha=3/4 in all three required charts. Actual row-range
savings, actual-index savings and other geometry remain possible.
No bound for them on the unchanged source is proved here. In particular
the valid weighted division loss must be paid in any future construction.
