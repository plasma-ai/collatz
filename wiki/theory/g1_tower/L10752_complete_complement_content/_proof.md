---
name: theory/g1_tower/L10752_complete_complement_content/_proof
desc: Sum and difference recurrences give the complete gcd; a finite moment argument bounds the new resultant after a swap.
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:00:00Z
---

# theory/g1_tower/L10752_complete_complement_content/_proof

***

Author-recorded proof, not independently verified. All gcds below are
positive. This affine period family is distinct from the nonlinear
three-phase moments and the normalized-tail determinant families.

## Full gcd, including specialization

Let U be a positive odd integer, V a positive even integer, with
gcd(U,V)=1. Fix integers C_1 and Cbar_1, and write
Sigma=C_1+Cbar_1, Xi=C_1-Cbar_1. Define, for j>=1,

    C_(j+1)=U^(2^(j-1)) C_j+V^(2^(j-1)) Cbar_j,
    Cbar_(j+1)=U^(2^(j-1)) Cbar_j+V^(2^(j-1)) C_j.

For k>=2 put h=2^(k-2), G=(U^h-V^h)/(U-V),
L=U^h+V^h and D=U^(2h)-V^(2h). Then

    gcd(C_k,D)=G gcd(Sigma,U-V) gcd(Xi,L).                 (1)

The same formula holds for Cbar_k. In particular, (1) is a complete
integer gcd, not just a formal polynomial divisor or prime-support list.

To prove it, sum and subtract the recurrence:

    C_k+Cbar_k=Sigma G L,
    C_k-Cbar_k=Xi G W,
    W=(U-V) product_(i=0..k-3)(U^(2^i)-V^(2^i)).

The product is empty when k=2. Both G and D are odd, so G divides
C_k. The three odd integers U-V, G and L are pairwise coprime:
modulo U-V, G is h V^(h-1), and h is a power of two; successive
power-of-two cyclotomic factors have gcd dividing two. After G is
removed, 2C_k/G=Sigma L+Xi W. Modulo U-V, L is the unit 2V^h;
modulo L, W is a unit. This proves (1), with full prime powers.

## A single adjacent swap

Suppose C_1 is the intercept of a pair 01 of two affine symbols,
and Cbar_1 is the intercept of 10. The length-2^k complement word
begins 01. Swap just this first pair. The remaining suffix has
multiplier numerator U^(2h-1), so its new intercept is

    C'_k=C_k-U^(2h-1) Xi.

For h>=1 set

    F_h(U,V)=U^(h-1)-product_(i=0..k-3)(U^(2^i)-V^(2^i)).

Then the complete specialized gcd is

    gcd(C'_k,D)
      =gcd(h Sigma-Xi,U-V) gcd(Xi,G) gcd(Xi F_h(U,V),L).   (2)

For a swapped complement, replace Xi by -Xi in the first factor;
the other gcds are unchanged. This formula includes k=2, where
F_1=0 and the swap can give a shorter period.

For (2), work separately modulo the three coprime factors of D.
Modulo U-V the original intercept is h V^(2h-1) Sigma, hence
the modified intercept is V^(2h-1)(h Sigma-Xi). Modulo G the
original intercept vanishes and U is a unit. Modulo L,
G=-2V^h/(U-V) and U^h=-V^h; therefore the modified intercept
is V^h Xi F_h. These identities hold modulo the whole factors,
not just their radicals. In particular gcd(C'_k,G)=gcd(Xi,G):
the large divisor G can disappear after a single swap.

## An all-order bound on the new resultant

For h=2^t>=2 define

    f_h(x)=x^(h-1)-product_(i=0..t-1)(x^(2^i)-1),
    R_h=|Res(f_h,x^h+1)|.

The leading terms cancel and f_h has degree h-2, with leading
coefficient 1. The polynomial x^h+1 is irreducible: replacing x
by x+1 gives Eisenstein's criterion at 2, because every interior
binomial coefficient of a power-of-two exponent is even and the
constant coefficient is 2. Thus R_h is a positive integer. For
coprime U,V,

    gcd(F_h(U,V),U^h+V^h) divides R_h.                    (3)

Indeed V is a unit modulo any common divisor. Divide by V^(h-1)
and evaluate a Sylvester Bezout identity at U/V modulo that
divisor. This retains multiplicities and proves (3).

The useful size estimate, with natural logarithms, is

    log R_h <= h(2 log 2+sqrt(5 log_2 h)).                 (4)

Here is an elementary finite proof of (4). Choose z uniformly among
the h roots of x^h+1 and put Z_i=log|1-z^(2^i)|, 0<=i<=t;
Z_t=log 2. Conditional on z^(2^(i+1)), its two square roots occur
equally often, and their two distances to 1 have product
|1-z^(2^(i+1))|. Hence

    E(Z_i | z^(2^(i+1)))=Z_(i+1)/2.

The variables D_i=Z_i-Z_(i+1)/2 are pairwise orthogonal reverse
martingale differences. Uniformly in i<t, E Z_i^2<=5. To check
this last bound without a limit theorem, the angles are the midpoint
grid x=(j+1/2)/m, with m a power of two at least 2. On (0,1/2],
2 sin(pi x)>=4x. The positive part of log(2 sin(pi x)) is at
most log 2, while its negative part has square at most log^2(1/x).
By symmetry and convexity of log^2(1/x), the midpoint sum of the
latter is at most 2 integral_0^1 log^2(1/x) dx=4. Adding
(log 2)^2 gives a number below 5. Thus E D_i^2<=5.

For Z=sum_(i<t) Z_i, substitution gives

    Z=(1-1/h)log 2+sum_(i<t)(2-2^(-i))D_i.

Consequently its mean mu is between 0 and log 2, and its variance
is at most 20t. The elementary inequality
E max(0,Z)<=mu+(Var Z)^(1/2)/2 yields
E max(0,Z)<=log 2+sqrt(5t). Finally,

    log|f_h(z)|<=log(1+exp Z)<=log 2+max(0,Z).

Summing over the h roots proves (4). No asymptotic distribution,
unproved paper, or irrationality theorem is used here.

## Shortcut block specialization and exact root weights

Use O for an odd shortcut step and E for an even one, in the map
with odd branch (ax+eta)/2. Set Y=(a-2)x+eta. Then O sends
Y to aY/2 and E sends Y to (Y+eta)/2. The block

    B(d,g)=O^d E O E^g

has length d+g+2, d+1 odd steps, and affine numerator
eta[a+4(2^g-1)]2^d. For the two symbols g=2,3, put

    u=a^(d+1), v=2^(d+4), U=u^2, V=2v^2.

Remove the common power 2^d and the sign eta from the intercepts;
neither affects their gcd with the odd period denominator. Then

    C_1=(a+12)u+(a+28)v,
    Cbar_1=(a+28)u+2(a+12)v,
    Sigma=(2a+40)u+(3a+52)v,
    Xi=-16u+(4-a)v.

For a in {3,5} define M_3=3^(d+1)-2^d and
M_5=5^(d+1)+2^d. The residual factors in (1) satisfy

    gcd(Sigma,U-V) divides 511,
    gcd(Xi,U^h+V^h)=gcd(M_a,2^(9h)+1).                  (5)

The first statement follows from
2(2a+40)^2-(3a+52)^2=511, since v is a unit modulo U-V.
For the second, Xi=-16 M_a and modulo M_a one has
U=2^(2d), V=2^9 2^(2d). These are identities modulo the
full integer M_a, so (5) retains every prime power. At a=3 the
511 factor requires the actual root u/v=4 mod 7 or u/v=32
mod 73. Mere quadratic-residue or order support is insufficient.
For example the second factor is 17 at (a,d,k)=(3,5,4),
193 at (3,6,6), and 27 at (5,1,2).

For the swap, the same quadratic norm identity gives

    gcd(h Sigma +/- Xi,U-V) divides
      511 |h^2 -/+ 6h+1|.

The factors G and L are coprime, so the product of the portions
they take from Xi is at most M_a. Combining (2)--(5), for k>=3,

    gcd(C'_k,D) <= 511(h^2+6h+1) M_a R_h.               (6)

This is an all-order bound on the complete integer content, including
specialized defects outside the original formal divisor. The uniform
error in its binary logarithm is O(d+log h+h sqrt(log h)).

Equal gap counts do not imply the divisor G: at a=3,d=8, the
eight-symbol word 00001111 has gcd 5, whereas 01101001 has gcd
420974921=G. Both have four zeros and four ones. Formula (6)
concerns the prescribed swap, not every balanced rearrangement.

The algebra transports unchanged to eta=-1. The coefficient identity
511 uses a=3 or 5 explicitly; it is not asserted for arbitrary a.
No conclusion here excludes an integer orbit or identifies coefficient
content with a nonzero value at an original positive integer bank.
