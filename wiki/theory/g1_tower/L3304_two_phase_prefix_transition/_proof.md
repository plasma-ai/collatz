---
name: theory/g1_tower/L3304_two_phase_prefix_transition/_proof
desc: |
  Four-reset prefix composition gives the exact transition; two
  literal coefficients and weighted products give both price bounds.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# theory/g1_tower/L3304_two_phase_prefix_transition/_proof

***

Use L3299's ordered pair (A,B) and its full integer basis U_m,V_m.
All indices below refer to the original h=4,d=1 ramp. The scalar
z=2/3 is distinguished from the polynomial variable Z when needed.

## The complete prefix and its filter

At anchor s=4(m-2), summing the original depths gives

    k=2m(m-1)-3,  e=4m-8,  R=k-1.

The complete prefix identity is

    f_original(Z)=F_m(Z)+2^e Z^k Phi_m(Z),

where Phi_m starts at depth m-1. Its first four subsequent depths
are m. Set t=z^m and G(t)=1+2t+4t^2+8t^3. Exact block composition
therefore gives

    f_(m+1)=f_m+gamma_m G(t),
    gamma_(m+1)=16t^4 gamma_m,                           (1)

with f_m=F_m(z), gamma_m=2^e z^k. No original prefix is omitted.

For a basis row write a=3^D A(z), b=3^D B(z). Its original image
before division is (u,v)=(3^k b,3^k f_m b+2^(e+k)a).
After division by 3^R it is the row 3(b,f_m b+gamma_m a) of E_m.
The division is integral exactly on the stated coordinate filter.
The second numerator is a ternary unit on V_m: its A polynomial
has top coefficient -16, whereas the other term has a factor three.
Thus the filter has index 3^R.

L3299 gives the local determinant 2^(8m+5) and exact local error
order 8m+5. The prefix gives order T=e+k+8m+5 and undivided image
determinant of absolute value 3^k 2^T. On the filter, dividing two
coordinates by 3^R yields image index 3*2^T. Its slopes are
divisible by three and its values are zero modulo 2^T at the SAME
formal original bank Y. Equality of indices identifies the image as

    I_T={ (u,v) in Z^2 : 3 divides u,
                              v+uY=0 mod 2^T }.         (2)

This is an equality of the actual image, not a substitution of a
larger saturated lattice for it. It asserts no small lift.

## Exact transition and its integral restriction

After dividing a,b by 3^D, the local evaluation matrix is

    J(t)=((t^3,t^3(1-2t)),
       ((1+(1-z)sum_(j=1)^4(2t)^j-t^3)/(z-1),
        (1-2zt-t^3(1-2t))/(z-1))).

Its determinant is -32t^8. At the next cut t is replaced by zt
and the cleared evaluations acquire the factor 3^4=81. By (1),
their a-coordinate, expressed at the old prefix, is
16t^4 a_new+G(t)b_new. Consequently

    H_m=81 J(zt) ((16t^4,0),(G(t),1)) J(t)^(-1).          (3)

Multiplying the two-by-two matrices gives exactly

    H_m=((24t^3,-8t^3),(512t-3B(t),B(t))),
    B(t)=81+36t+48t^2+40t^3+256t^4.

Thus H_m E_m=E_(m+1) and det H_m=4096t^4. This identity is
at evaluation z=2/3. It does not claim that the original polynomial
pairs, their degrees or their contacts agree at the two cuts.

The images (2) satisfy I_(T+delta) subset I_T with
delta=T_(m+1)-T_m=4m+12. In the coordinates (u/3,v), I_T is the
kernel of one surjective homomorphism to Z/2^T. The quotient
I_T/I_(T+delta) is cyclic of order 2^delta: choose a v-coordinate
multiple of 2^T to obtain every class. It follows that, for ANY
full integral coordinate bases W_m of the filters,

    W_(m+1) H_m W_m^(-1)

is integral and has Smith factors 1,2^delta. Its rational inverse
is valid only on that image; it is not an integral inverse.

## Both operator norms

For m>=2, 0<t<=4/9. The entry 512t-3B(t) is negative, since
-243+404t<0 and its remaining coefficients are negative. Therefore
the second row sum of H_m is

    4B(t)-512t=324-368t+192t^2+160t^3+1024t^4.

This is convex on [0,4/9]; its endpoint values are at most 324.
The first row sum is 32t^3<3. Hence ||H_m||_infty<=324.

The inverse is

    (4096t^4)^(-1) ((B(t),8t^3),(3B(t)-512t,24t^3)).

Its entries are nonnegative. The first numerator row sum is at
least B(t)>=81 and at most its endpoint value at 4/9, less than
243. The second numerator row sum is

    243-404t+144t^2+144t^3+768t^4.

It is convex and has endpoint values at most 243. This proves
both inverse bounds. In particular its logarithmic cost grows as
4m log2(3/2)+O(1), even though the forward operator is bounded.

## The complete coefficient cost

Let (A,B)=pU_m+qV_m and C=B F_m+2^e Z^k A. The full cost is
N_(D+k)(B)+N_(D+k)(C). Write eta_m=t^3=z^(3m).

The coefficients of B at exponents 0 and 3m are respectively
-q and p+2q. This follows directly by division by Z-1 in L3299's
V polynomial; m>=2 ensures 3m>=m+1. These are distinct positions.
The first summand of the full cost alone therefore gives

    Cfull/3^R >= 3^(D+1)(|q|+eta_m|p+2q|)
       >= (1-2eta_m)3^(D+1)(eta_m|p|+|q|).              (4)

Here eta_m<=64/729, so 1-2eta_m>=601/729.

For the upper bound, F_m has nonnegative coefficients and
F_m(z)<=6: its successive terms have ratio at most 8/9.
Also gamma_m<=1. Indeed log2(3)-1>1/2 and
k/2-e=m^2-5m+13/2>0 for integral m>=2. Weighted polynomial
products and the triangle inequality give

    Cfull/3^R <=3(7N_D(B)+N_D(A)).                        (5)

For U_m, N_D(A)=3^D eta_m and
N_D(B)=3^D eta_m(1+2t)<= (17/9)3^D eta_m. Thus its right
side in (5) is less than 15*3^(D+1)eta_m.
For V_m, L3299's explicit bounds are
N_D(A)<=46*3^D and N_D(B)<=18*3^D. Its contribution in (5)
is at most 172*3^(D+1). Applying the triangle inequality to
pU_m+qV_m proves the asserted upper bound. These estimates apply
to all integral p,q; evaluated division is used only on the filter.

The proof changes no root condition. Changing the carry sign
negates the second image column and leaves (3), all absolute costs,
and all source inclusions intact. An integer exclusion would still
need a cofinal nonzero same-bank form at a sufficient height.
