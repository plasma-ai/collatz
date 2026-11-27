---
name: theory/g1_tower/L10580_proportional_gap_flat_lattice_scale/_proof
desc: "Uniform coefficient-row scaling gives mean logarithmic lattice size O(h), without selecting a nonzero scalar constant."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10580_proportional_gap_flat_lattice_scale/_proof

***

Let m=floor(18h/5), D=floor(h/6), h>=6 and -D<=delta<=D+1. Use
the direct sources of L10563. A subset choosing i0,i1 nodes contributes

    (-1)^i 2^(14i0+13i1) t^(15i+26k) / a^(11i0+10i1+k),
    i=i0+i1<=2h, k=sum(selected indices)-i(i+1)/2.

An input basis shift and a descent test add at most 19+16 to the
t exponent. Reduction by t^20=2 contributes at most
2^(13k/10+3i/4+35/20). Projection weights in the two subtracted terms
sum to at most 6. There are at most 2^(2h) subsets. Every descent or
scalar-output coefficient of degree k is consequently bounded by

    2^((63/2)h+5) (2^(13/10)/a)^k,

and its denominator divides a^(k+22h). All node indices exceed 2h,
so adding a node increases k. The largest degree is
p=2hm-h^2, attained at delta=0; p<=(31/5)h^2.

For a degree-d multiplier, input shift s contributes source degree k-s
to equation k. Multiply that entire equation by

    a^(22h+k) 2^(ceil(13d/10)-floor(13k/10)).

The remaining a exponent is nonnegative, as is the dyadic exponent:
ceil(13d/10)+floor(13(k-s)/10)-floor(13k/10)>=0. Thus the row is
integral. The sharper coefficient bound above leaves at most one extra
bit from a floor and a factor a^s 2^(-13s/10)<=a^d. This proves the
stated B, with slack in 32h+10. The same calculation applies to each
scalar flat-jet row, not only to the descent equations.

A whole-symbol clearing by a^(p+22h) also gives the uniform bound

    rho,rho_out <= (p+22h)log2(a)+32h+10
                   +(1/2)log2(20N(p+1)) = O_a(h^2).

Dividing integer content can only improve these bounds.

For the full coefficient kernel, rational-subspace height duality gives
det(L)=det(Z^n intersect span_R(constraint rows)). This follows by
Hodge duality of primitive integer exterior products. Choose R
independent scaled rows. Saturation decreases their determinant, and
Hadamard bounds it by (sqrt(n)B)^R. This proves the determinant estimate.
At d=10h,g=h^2,

    n=(200/3)h^2+O(h), R<=32h^2+O(h),
    r>=(104/3)h^2+O(h), log2 det(L)=O_a(h^3).

Minkowski's second theorem and lambda_i>=1 imply
sum_i log2(lambda_i)=O_a(h^3). Hence at most O_a(h^(2-delta))
minima exceed 2^(h^(1+delta)), proving the proportion assertion.

These bounds do not select the scalar constant. To see the missing
inference even for primitive banded integer kernels, set m=h^2,Q=2^h,
impose x_(j+1)=Q x_j for j=0,...,m-1, and append m free coordinates.
The kernel has an orthogonal basis (1,Q,...,Q^m,0,...,0) and the free
unit vectors. Its row entries have O(h) bits and its mean logarithmic
determinant is O(h), but every vector with x0!=0 has norm at least
2^(h^3). This is a generic counterexample, not a source-family refutation.

The evidence checks all shifted nonzero coefficients at (h,a,d)=(6,3,60),
(6,5,60),(12,3,120), respectively 1807308,1807308,34509805 entries.
Their largest scaled-entry bit lengths are 307,448,612. The all-order
argument above, not those samples, proves the claim. The construction
is independent of eta and includes the multiplier control. It neither
identifies a real theta value with the fixed integer bank nor excludes
any tape by itself.
