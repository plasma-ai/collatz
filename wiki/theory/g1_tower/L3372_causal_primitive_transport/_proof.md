---
name: theory/g1_tower/L3372_causal_primitive_transport/_proof
desc: "Primitive unit-value rounding at causal precision and summable inverse-quality transport with the full source price."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# theory/g1_tower/L3372_causal_primitive_transport/_proof

***

## Complete source and norm

For the shortcut map with odd multiplier a and offset eta, write
R=(a-2)x+eta and Y=R_0. A one sends R to aR/2; a zero sends
R to (R+eta)/2. The entire prefix gives

    2^t R_t = a^O Y+v_t,  S_t=v_t/a^O,  h_t=2^t/a^O.

At each source cut retain its complete S_j. On a finite set of cuts let

    N(u,v)=min sum|z_j|,
    sum z_j=u, sum S_j*z_j=v, sum h_j*z_j=0.

Assume the three constraint rows are independent. The homogeneous image
norm and its exact width

    K=max_(i<j) |(Y+S_i)h_j-(Y+S_j)h_i|/(h_i+h_j)

are those of [[theory/g1_tower/L3371_mixed_window_value_width/_index|L3371, which supplies the real value bound and pair maximizer]]. The full price
Pi=|Y|+sum|f_m|(2/a)^m is at least max|Y+S_j|. In the positive-three
case it equals Y+S at the last cut. This family is the adjacent-block mixed
hyperplane; it is not a separate full contact kernel or the original
nonlinear three-phase moment family.

## Odd rounding along one fixed original-bank root

Choose a fixed nonsingular triple contained in every window under discussion.
Let z_root lift (1,-Y) and C=sum|z_root|. The bank and C stay fixed while
the source window grows. A width-maximizing pair has a real lift of bank
value M=2^E, cost M/K and slope u_real. Choose an odd integer u within
distance one of u_real and add (u-u_real)z_root. The image becomes

    (u,v)=(u,M-Yu),  Yu+v=M,  gcd(u,v)=gcd(u,2^E)=1,
    D<=M/K+C.

This lies in Gamma_E={(u,v): Yu+v=0 mod 2^E} and is nonroot. Its support
is contained in the union of the maximizing pair and the fixed triple.
[[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370 supplies a rational lift on at most three cuts without increasing cost]], if a sparse lift is wanted.

For common odd degree N, the polynomial coefficient at degree N-O_j is
z_j/(a^O_j 2^(N-O_j)). After clearing by b, its full endpoint image is
(bu,bv), with gcd exactly b. Thus complete content division leaves the
primitive image unchanged, with effective precision E. This is precisely
[[theory/g1_tower/L3360_direct_source_congruence/_index|L3360's full-prefix congruence and complete-clearing interface]], not precision inferred from the chosen cuts.

Let r_odd=M/(Pi D), and let r_prim be the optimum among primitive
nonroot images at this same scale. The real value bound gives

    K/[Pi(1+KC/M)] <= r_odd <= r_prim <= K/Pi,
    0 <= K/Pi-r_prim <= C*Pi/M.

The last estimate uses K<=Pi. The unrestricted optimum lies between the
same bounds, so its advantage over primitive optimization is at most this
error. Its own minimizing image need not have growing effective precision.

## Complete unit-value optimization and transport

Restrict explicitly to Yu+v=M and odd u. On any nonsingular triple its
lift is u*z_root+M*z_intercept. Its one-norm is a coercive convex piecewise
linear function of u. Two odd integers adjacent to each coordinate kink
contain a minimum, including a flat minimizing interval. Minimize these
values over all triples. L3370's image-preserving sparsification makes this
the complete minimum D_n in the specified unit-value family.

Suppose E_(n+1)>E_n and the windows are nested. Embed an old minimizing lift
and multiply it by L=2^(E_(n+1)-E_n). Its slope is even. Adding one copy of
the same fixed root lift makes the slope odd without changing its value.
Therefore

    D_(n+1)<=L*D_n+C,
    q_(n+1)<=q_n+C/2^E_(n+1),  q_n=D_n/2^E_n.

Distinct increasing integer precisions have
sum_(j>n)2^(-E_j)<=2^(-E_n). Consequently, for m>n,

    q_m<=q_n+C/2^E_n,
    r_m>=1/[Pi_m*(q_n+C/2^E_n)].

The estimate retains the actual initial q_n, every intervening shallow cut
and the complete changing price. It asserts no local multiplicative gain.

## Conditional H1 consequence and controls

On a hypothetical actual positive-three tending-H1 orbit, block types cannot
be permanently identical, since their depths would be bounded. A changed
block supplies a fixed rank-two triple by
[[theory/g1_tower/L3369_full_block_content/_index|L3369's neighboring determinant test]]. At an anchor (t_n,d_n), the following d_n ones add no source.
The whole prefix through t_n+d_n independently certifies causal precision
E_n=t_n+d_n. These precisions increase and E_n>=O_n, the preceding odd
count. [[theory/g1_tower/L3359_formal_h1_source_price/_index|L3359 gives log(Pi_n)=o(O_n) under tending H1 and the full real envelope]]. Hence

    C*Pi_n/2^E_n <= exp(-O_n*log(2)+o(O_n)) -> 0.

In particular, stopping only at anchors where C*Pi/2^E<=2^(-j-2) gives
cofinal certified precision and a stated error allowance. These primitive
unit-value images are distinct, since their exact values are distinct
powers of two at the same integer bank. This closes the freshness
obligation for this specified selector, even when Pi is unbounded.

All finite rounding and transport identities hold for signed-three and
positive-five with their full absolute prices and actual bank residues;
five requires Y=1 mod 3. The H1 price deduction uses the positive-three
input of L3359, whose coefficient 2-3log2(3/2)>0 is not positive for five.
One integer bank is essential to the integral unit value and primitive gcd.
No ratio above one, actual-H1 gain theorem or proof of L527 follows.


## Verification standing

This is an author-recorded argument. The exact finite checks test the
specified identities and witnesses; the universal deductions are the
written proof. No independent review or unexamined external theorem
is used as a warrant. The evidence page gives the reproducible scope.
