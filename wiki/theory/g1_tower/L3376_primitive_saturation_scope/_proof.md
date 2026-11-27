---
name: theory/g1_tower/L3376_primitive_saturation_scope/_proof
desc: "All-order primitive saturation with future-certified precision and a distinct causal optimum with unchanged primitive precision."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# theory/g1_tower/L3376_primitive_saturation_scope/_proof

***

## Full-price scope of saturation

Use [[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370's complete mixed family and root-excluded image norm]] with the original integer bank.
[[theory/g1_tower/L3371_mixed_window_value_width/_index|L3371 supplies its pair width and exact root-line pin]].
If y_j=Y+S_j=c_0*h_j*R_j, R_n/R_i=G>1 and lambda=y_n/y_i, then

    K_pair=y_n*(1-1/G)/(1+lambda/G).

For a positive source Pi=y_n, so Pi/K<=(1+lambda/G)/(1-1/G).
With a signed source its absolute price must be retained:

    Pi/K <= (Pi/y_n)*(1+lambda/G)/(1-1/G).

The omitted factor is not innocuous. On the signed-three seed 17, bank 16,
cuts 0,5,11,16, the rank-two window has

    K=768/113, Pi=3047264/177147,
    Pi/K=10760651/4251528 > 1213415/531441,
    (Pi/y_n)*(1+lambda/G)/(1-1/G)=23109974041/8707129344.

The middle right-hand fraction is the incorrect unsigned upper bound;
the corrected last value is a valid upper bound. All chart values here
are positive. Thus this saturation statement is not transported to the
negative offset by identifying its price with its final source value.

## Future-certified primitive saturation


Take k=6+4096l, l>=1, A=3^k, B=2^k and actual seed B-1 at bank Y=B.
The identity 3^4096=1 modulo2^14 follows by repeated squaring, or from
v2(3^(2^s)-1)=s+2 for s>=1. After the first k ones, the actual word therefore has
the same14 letters as the chart starting at729:

    000 11 0 111 0 1111.

The anchor k+6 has depth three and qualifies at D0=3, witnessed by k+10
of depth at least four. The first two complete block types are (k,3),(2,1),
so the three-cut family has rank two. On cuts0,k+3,k+6,

    h=(1,8B/A,64B/(9A)), S=(0,7B/A,95B/(9A)),
    Pi=B*(1+95/(9A)).

Put Dstar=4A-39B>0. The exact original-bank root lift is

    z_root=(-B(A+39)/Dstar,
             A(9A+95-64B)/(8Dstar),
            -A(9A+63-72B)/(8Dstar)).

It has sum1, S dot z=-B and h dot z=0. For k>=8 its one-norm is at most 2A and Pi<=2B. To check the first inequality, the signs of the three coordinates are negative, positive, negative, so the one-norm is twice the middle coordinate minus one. The sufficient inequality 312B+95<=23A holds at k=8 and is preserved as k increases. The pair0,k+6 has width

    K_pair=(Pi-B*h_2)/(1+h_2), h_2=64B/(9A).

Choose E=3k, certified by the actual full prefix, and M=2^E. Round the
real value-M width lift's slope to the nearest odd integer. The displacement
along the root is at most one, and the integral image (u,M-Bu) has gcd one.
Clearing the polynomial contributes exactly its clearing denominator to full
endpoint content. Thus effective precision remains E, and its paid ratio r
satisfies

    1/r <= Pi/K_pair+Pi*N_root/M
         <=1+(256/9)(2/3)^k+4(3/4)^k
         <=1+33(3/4)^k.

Here Pi/K_pair-1=(Pi+B)h_2/(Pi-Bh_2)<=4h_2 because h_2<=1/2.
For every c>1 this supplies an actual primitive old certificate with every
later paid gain below c. The same conclusion holds for a best containing
family, including its restriction to primitive images. The retained checks replay the complete actual prefixes at k=4102 and 8198, including effective precisions 12306 and 24594. Floating logarithms are not used to decide a bound.

This is future-certified precision, not a requirement on a causal selector.
It varies the integer bank and is not a cofinal sequence on one H1 orbit.

## Causal precision and the cost of changing primitive direction

At the same window use E_c=k+9. Every Gamma_(E_c) image has v divisible
by B. If v is nonzero, its cost is at least |v|/S_max>=9A/95. The exact
norm of (1,0) is

    N(1,0)=(79A+156B)/(16A-156B)<=11 for k>=8.

For k>=11, (512,0) costs at most5632, less than9A/95. Among v=0 images
the congruence requires512 divides u. Hence the complete causal optimum is
exactly plus or minus(512,0), and

    r_c=1/((1+95/(9A))*N(1,0)) ->16/79.

Its complete gcd is512; its primitive effective precision is k.

At witness cut k+10 add h_3=1024B/(243A), S_3=3077B/(243A), and use
causal precision k+10+d_next. The complete four-cut optimum at k4102 and8198
improves the paid ratio, but its primitive image
is still(1,0), effective precision k. This is a lift improvement, not a new
primitive certificate.

Every nonzero-intercept image in that window instead satisfies

    D>=243A/3077,
    r<=(3077/243)*2^(E-k)/3^k.

This follows from v divisible by B and the complete S_max. Remove odd
content inside Gamma_E first; even division changes cost and precision
together. For a primitive certificate of effective e>k the old ray is
excluded and the same bound holds with e. Consequently r>=epsilon requires

    e>=k+k*log2(3)+log2(epsilon)-log2(3077/243).

This is an exact precision delay for this fixed source window. A growing
source window may repair it; reusing the old primitive image does not.

The finite audit can also minimize while excluding both the actual root
and the old ray. In a Gauss-reduced basis with squared lengths U<=V,
at least one of b2,b1+b2,2b1+b2 avoids the two forbidden lines.
Its squared Euclidean lift norm is at most 7V, hence its three-coordinate
one-norm at most sqrt(21V). A second basis coefficient of absolute value
at least six has squared perpendicular length at least 27V, and cannot
minimize. Thus only second coefficients 1 through 5, their negatives,
and the first basis ray are needed. At fixed second coefficient the
one-norm is convex piecewise linear. Coordinate kinks and two additional
integer neighbors bypass at most two forbidden points. This proves the
finite excluded-ray search used by the evidence, without treating a
bounded enumeration as a complete search by assumption.


The odd-slope pin uses
[[theory/g1_tower/L3372_causal_primitive_transport/_index|L3372's root correction, which gives a primitive image with no even-content loss]].
Full rational clearing and gcd division use
[[theory/g1_tower/L3360_direct_source_congruence/_index|L3360's independent-prefix content rule]].
Every E is certified from the entire actual word, not the selected
source cuts. Future-certified precision deliberately differs from causal
precision at the source endpoint.

The algebraic pin transports to both control maps with full absolute
price and their true bank. The suffix and powers in this construction
are positive-three data. The signed counterexample identifies the
price factor that cannot be dropped. No cofinal single-bank H1 sequence
or whole-pillar conclusion follows from this family.


## Verification standing

This is an author-recorded argument. The exact finite checks test the
specified identities and witnesses; the universal deductions are the
written proof. No independent review or unexamined external theorem
is used as a warrant. The evidence page gives the reproducible scope.
