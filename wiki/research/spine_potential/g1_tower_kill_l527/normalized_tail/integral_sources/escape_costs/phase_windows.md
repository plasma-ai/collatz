---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/phase_windows
desc: |
  Paid prefix congruences on the exact two-phase basis and the explicit remaining two-coordinate height problem.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T16:12:58Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/phase_windows

***

Use the literal source and prefix conventions of
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/interfaces|the complete coefficient interface]]. At a tail of depth d,
Phi_2(2/3)=-3^d M and Gamma(D,L) consists of integral pairs of degree at
most D with B Phi-A=O(z^L). Put a=3^D A(2/3), b=3^D B(2/3), and
N_D(P)=sum_j |P_j|2^j 3^(D-j). A complete prefix has o odd and e even
steps, k=o+d, f=F_pre+2^e z^k Phi, deg F_pre<=o, and
F=3^k F_pre(2/3) in 3^d Z. Its image at the original Y=x_0+1 is
(u,v)=(3^k b,Fb+2^(e+k)a), with full polynomial C=B F_pre+2^e z^k A
and cost Cfull=N_(D+k)(B)+N_(D+k)(C). The margin uses the guaranteed
dyadic order, the full cost, and the full evaluated gcd; no polynomial
source is divided without a separate membership argument.

The exact two-phase source is
[[theory/g1_tower/L3299_two_phase_integer_basis/_index|L3299]]: at
D=hm, L=2hm it gives a full integral basis U,V, image determinant
2^(2hm+h+1), and local cost at most 64*3^((h+1)m-1). The initial
depth is m-1. This is not a cofinal theorem at a fixed initial depth.

## Earning original-prefix ternary content

A repair outside the weak moving-bank guard imposes the original
numerator congruence. For k=o+d choose 0<=R<k and restrict the full
integral source by

    F b+2^(e+k)a == 0 (mod 3^R).                              (FILTER)

All original slopes u are divisible by 3^k. A row with v3(v)=R is
therefore nonzero at every ordinary original integer Y. Division by
3^R is now earned by a specified source restriction, and can pay much
more than the local depth. It need not satisfy WG.

### Exact inclusion and its price

Given a full source basis K and its numerator column v_i, take the
integer kernel of (v_1,...,v_r,-3^R), and project its zero rows to the
first r coordinates. The resulting r-by-r matrix T gives EXACTLY the
filtered source, with

    |det T| = 3^R / gcd(3^R,v_1,...,v_r).

The added integer coordinate records the quotient by 3^R. This is a
proper source inclusion, generally not unimodular. Its inverse is
rational and valid only on this image. The driver retains its
denominators and both operator norms. Reduction is on both original
weighted polynomials, and the actual gcd and guaranteed binary order
are recomputed after every row selection.

`evidence/util/prefix_filter.py` runs this with R=k-1. On the h=4 ramp at
reset anchor 16, D=24,L=46, it earns 54 additional ternary powers beyond
the local gcd and gives a character margin 43.084906 at the original
formal bank. At the selected actual seed27/time26 cut D=8,L=16, it
earns 18 such powers and gives margin 2.944987, below log2(28).
The integer-bank digit source of L3298 is transported with its literal
prefix too: at prefix k=16,64,128 and D=32 its margins are
0.674843,0.702774,0.737900, all below log2(3). The original content
is earned by the specified inclusion and does not by itself give a contradiction.

Rank remains an issue at arbitrary cuts. At ramp anchor 32, D=16,24,32
all three images have rank one and the character margins are negative.
The phase-change tests in the evidence entry point locate
rank-two cuts: D=40 at that anchor gives 93.541892, while
D=72 at anchor 64 gives a smaller-pair margin 233.310533. The symbolic
basis of L3299 removes the unknown source index at the exact two-phase
cuts; finite height data alone do not do so.

### Applying the paid original-prefix filter to this full basis

For the original h=4,d=1 ramp, use anchor j=4(m-2). Its complete
prefix has

    k=2m(m-1)-3,    e=4m-8,    R=k-1.

Since V's numerator value is a 3-unit, FILTER has exact source index
3^R. Uniformly divide its evaluated original image by 3^R. The image
determinant is exactly

    3 * 2^T,       T=e+k+8m+5.                              (FIMAGE)

Indeed the prefix determinant is 3^k 2^(e+k), the local determinant
is 2^(8m+5), the filter index is 3^R, and division of two coordinates
costs 3^(2R). Since the normalized slopes are divisible by three and
both rows approximate the SAME original source to binary order T,
this is exactly the original-bank congruence lattice with that slope
restriction. It does not supply a small coefficient lift by itself.

| m | original k | (D,L) | smaller original pair margin | character margin |
|---|---|---|---|---|
| 3 | 9 | (12,24) | 14.665242 | 14.949874 |
| 4 | 21 | (16,32) | 22.944758 | 22.944758 |
| 6 | 57 | (24,48) | 42.981648 | 44.852903 |
| 10 | 177 | (40,80) | 95.100406 | 95.100406 |
| 18 | 609 | (72,144) | 237.615447 | 238.255524 |
| 34 | 2241 | (136,272) | 679.866596 | 681.273873 |

All costs here are the complete original polynomial costs. At m=34,
the coordinate inclusion has norm log2 1805.016429, its inverse log2
-1745.213612, and an inverse denominator of 3551 bits. A negative
inverse norm log is consistent with a large-index inclusion; it is
not an unrestricted integral inverse. The full source is exactly the
two rows in the L3299 basis throughout, so no HNF or polynomial-basis
index is omitted. Both images, every full gcd and every inclusion are retained
in the rerunnable output. The displayed growth remains finite evidence.

### The exact height input, and why volume does not prove it

This reduces the calibrated attempt to an explicit two-coordinate
problem. With v_U,v_V the COMPLETE original numerator values of U,V,
find cofinally many integer pairs (p,q) with

    v_U p+v_V q == 0 (mod 3^(k-1)),
    (v_U p+v_V q)/3^(k-1) not divisible by 3,                 (ESC)

and with the coefficient cost of pU+qV, after the full prefix and
division by 3^(k-1), below 2^(T-w_m), for w_m tending to infinity.
This is a sufficient height statement; the finite tests do not prove it.

For this ramp F_pre(2/3)<=6: successive positive terms contract by at
most 8/9. Also 2^(e+k)<=3^k. Indeed log2(3)-1>1/2 and
k/2-e=m^2-5m+13/2>0 for every integer m>=2. The literal prefix
bound is therefore 3^k(7 N_D(B)+N_D(A)). The L3299 basis gives the explicit
upper cost bound C_h 3^(D+1)(|p|+|q|) after division by 3^(k-1),
where C_h=448 is sufficient.
A sufficient coordinate form of the missing estimate is

    log2(|p|+|q|) <= T-(D+1)log2(3)-log2(C_h)-w_m.

Generic two-dimensional volume only supplies one short direction and
does not force ESC. The filtered-image identity makes the failure concrete: for an integer
original bank Y the small exact-root line (u,v)=(3r,-3rY) is present
in the congruence lattice and has zero ternary character. Every escaping
row has nonzero value divisible by 2^T, so its actual coefficient price
is at least 2^T/max(1,Y). The integer-digit and actual-orbit tests above
retain this obstruction despite earning the large prefix
gcd. Thus neither the determinant nor the congruence alone proves the
cofinal height estimate. A bound special to the explicit reset
residue and its coefficient lift remains necessary.

The chosen two-phase cuts have a symbolic full integer basis, exact contact, exact
evaluation image and a useful local price. This removes the generic
polynomial-generator saturation gap on these cuts and makes the new
height problem an explicit two-variable congruence with both maps paid.
It does not remove the independent arbitrary-H1 selection problem.

## Exact transition and weighted price

[[theory/g1_tower/L3304_two_phase_prefix_transition/_index|L3304]] retains
the complete source and prefix across adjacent two-phase cuts. Put
t=(2/3)^m and B(t)=81+36t+48t^2+40t^3+256t^4. For the normalized
original image matrices E_m its transition is

    H_m E_m=E_(m+1),
    H_m=((24t^3,-8t^3),(512t-3B(t),B(t))).

The forward row-sum norm is at most 324; the inverse norm is between
81/(4096t^4) and 243/(4096t^4). On full integral coordinate bases
the transition has Smith factors 1,2^(4m+12). This is an exact
image-preserving map between specified integral domains. It is not an
identification of their different polynomial sources or a free inverse.

The same claim gives both sides of the complete coefficient price.
For nu_m(p,q)=t^3|p|+|q|,

    (601/729)3^(D+1)nu_m(p,q)
       <= Cfull(p,q)/3^(k-1) <=172*3^(D+1)nu_m(p,q).

Thus the remaining ESC problem is explicitly a weighted congruence
problem, up to fixed multiplicative constants. An escaping primitive
filtered row has no remaining odd evaluated gcd after the uniform
division: its normalized intercept is a ternary unit, and its gcd
divides the image determinant 3*2^T. Powers of two in the gcd cancel
from precision minus logarithmic cost. This observation supplies no
new short vector.

For example, let lambda_2 be the Euclidean second minimum after
scaling the first coordinate by t^3, and put

    kappa_m=lambda_2/(3^((k-1)/2)t^(3/2)).

A two-dimensional reduced basis and the price bound give a sufficient
escaping margin, up to an absolute additive constant, of

    (2-log2(3))m^2+(17/2-(3/2)log2(3))m
                                                   -log2(kappa_m).

At least one basis row has nonzero ternary character because its
image determinant has ternary order exactly one. A bound
log2(kappa_m)<=(2-log2(3)-epsilon)m^2 for some epsilon>0 on
cofinal cuts would therefore suffice. It is not proved here.
The unequal Smith factors allow concentration in one direction;
the bounded forward operator by itself does not rule that out.
This is a sufficient balance criterion, not a necessary replacement
for finding one cheap escaping row.

### The primitive root lift reaches the same scale

Suppose conditionally that one fixed positive integer Y realizes the
entire ramp. With u_i=3^k b_i and v_i=3^k f_m b_i+2^(e+k)a_i
the undivided original images, set C_i=u_i Y+v_i. Both C_U and C_V
have exact binary order T by L3299's error formula and the complete
prefix. No odd prime can divide both: the determinant of the local
evaluation matrix is a power of two, and such a prime would then
divide 2^(e+k). Hence

    gcd(C_U,C_V)=2^T,   r_0=(C_V,-C_U)/2^T.

This is the primitive integer coordinate lift of the actual root
line. It belongs to the filter, since its intercept is a multiple
of 3^k after cancellation of 2^T. Its ternary character is zero.
It is not a small evaluated root assumed to have an inexpensive lift.

The explicit basis gives a_U/3^D=t^3, b_U/3^D=t^3(1-2t), while
(a_V,b_V)/3^D tends to (-3,-3). Also f_m tends to a finite positive
F_infty and gamma_m tends to zero. Because Y+F_infty is positive,

    nu_m(r_0)=Theta_Y(t^3 3^(k+D)/2^T).

The weighted filter has covolume t^3 3^(k-1). Dividing that volume
by this true primitive-root length yields

    Theta_Y(2^T/3^(D+1)).

After the complete coefficient price is restored, this is exactly
the scale of ESC with a bounded factor. It does not supply its
required growing saving. The evidence for L3304 checks the exact
root divisor, primitive coordinates, filter membership and zero
character on finite compatible positive banks. Those banks vary
with the cut; the asymptotic argument assumes one fixed Y and does
not infer it from the finite tests.
