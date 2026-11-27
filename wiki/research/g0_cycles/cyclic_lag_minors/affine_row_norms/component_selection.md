---
name: research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection
desc: "Source-denominator bounds, a lost-row counterexample, component forcing and complete Gaussian class decisions."
tags: []
sources: []
created: 2026-10-29T14:46:00Z
updated: 2026-10-29T15:00:12Z
---

# research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the
absence of nontrivial ordinary positive shortcut cycles]]. The following
identities, counterexamples and complete coefficient-class decisions are
author-recorded. They supply no uniform strict height theorem.

## 1. Denominator bound and exact certificate floor

Use the full closed cofactor from
[[theory/g0_cycles/L12281_closed_cofactor_scope/_index|L12281]], with
f=X^K-2^A and (X-mu)T=S_c+x_0 f. For D=2^A-mu^K and
q=|D|/gcd(|D|,S_c(mu)),
[[theory/g0_cycles/L12283_cofactor_norm_denominator/_index|L12283 proves]]
that q*N_f(T-P) is integral for every integer polynomial P, without
coprimality or irreducibility. For a monic factor h it gives the sharper
component denominator q_h=|h(mu)|/gcd(|h(mu)|,S_c(mu)). Nonzero native
ratios therefore lie in (1/q)Z_{>0}, respectively (1/q_h)Z_{>0}.
This lower bound does not supply or prohibit a strict upper estimate.

On the primitive word (1,1,1,1,2,2,1,4), q=233. The ascending
coefficient vector

    P=(18944,4864,2112,528,184,60,18,6)

preserves the actual row p_6=3p_7, has coefficient cost26716 and
N(T-P)=2^91*3^4/233. Its native ratio1/233 reaches the proven floor.
The full multiplier-local membership is checked, not inferred from
that norm. Thus the two failed policies in
[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/construction|the
preserved-row construction]] do not decide this complete class. On
(1,2,2,2,2,2), P=(512,128,96,8,6,2), cost752, gives31/1319.
These are exact certificates, not claims about search frequency.

Literal clearing (c,T,P)->(qc,qT,qP) multiplies a degree-d norm by q^d
and changes the forcing. A sharper denominator bound cannot erase
this charge. Six actual ordinary native controls retain q=1 and
native ratio1 with their own multiplier and sign.

## 2. A relaxed norm representative can lose the actual row

For the positive primitive word (1,4), the labels are (5,19)/23,
theta^2=32 and T=(38+5X)/23. Its nonclosing row is r_0-3r_1=1,
with exact two-adic norm ceiling5. Every integer P preserving the
row has P=n(X+3). The complete binary condition at5 is n=-2+8z:
r_0-3n must be divisible by8 in Z_2, giving n=6 modulo8. The
multiplier-local ideal is the whole order because N(T)=28/23 is
a 3-adic unit. The complete norm polynomial is

    N(T-n(X+3))=(28+92n-529n^2)/23
               =(-2272+17664z-33856z^2)/23.

The numerator has valuation exactly5 at2. It is nonzero modulo3
for every n modulo3. For z<=0 its negative is at least2272;
for z=1+h, h>=0, its negative is18464+50048h+33856h^2.
Thus the entire required class has native minimum71/23, attained
at n=-2. This is an all-integer decision without a coefficient cutoff.
The fixed ceiling is essential: at binary target2, P=0 on this same
phase already has norm28/23 and native7/23. The counterexample does
not rule out selecting a different native precision.

Dropping the row admits P=2, U=(-8+5X)/23, norm-32/23 and
native1/23, with the same binary and multiplier-local conditions.
Its row forcing is-1. In the maximal order O=Z[sqrt(2)], U has a
denominator ideal of norm23, and multiplying its principal fractional
ideal by that denominator ideal gives the fifth power of the prime
over2. The residual integral ideal has norm1. Consequently a small
ideal or ray-class representative does not by itself supply a generator
satisfying the prescribed row and original order conditions. The
converse with those conditions omitted is false. Any such reformulation
must retain them and distinguish an ideal norm from its prime-to-native
part.

The actual rotation (4,1) gives T_rot=(80+19X)/23, P=0,
norm-224/23 and native7/23, with the row forcing still1 and ceiling5.
Its literal q=23 clearing has native161.

## 3. Complete two-state phase repair

For a two-state word (a,b), A=a+b, direct substitution gives

    x_0=c(mu+2^a)/(2^A-mu^2),
    T=(mu*x_0+c)+x_0 X,
    N(T)=c^2*(2^A-2^(2a))/(2^A-mu^2).

For a primitive positive unit 3x+1 word the two exponents differ.
Choose the actual phase a>b. Positivity gives A>=4; the norm is
nonzero and its binary valuation is A. Its native ratio is at most

    (2^(a-b)-1)/(2^A-9)<1.

The strict inequality follows from
2^(a-b)(2^(2b)-1)>8: if b=1, positivity and a>b give a>=3,
and otherwise b>=2 makes it immediate. This proves the restricted
two-state repair, including even A. It is not an arbitrary-length
supplier. The 3x-1 word (2,1) through (7,5), its negative 3x+1
counterpart, and the 5x+1 word (4,1) through (3,1) all retain native1.

In general rotation of the full ordered source gives, in Q[X]/(f),

    2^a_0 T_rot=theta*T,
    N(T_rot)=(-1)^(K-1)*2^(A-K*a_0)*N(T).

Indeed each shifted coefficient moves one position, with the last
one reduced using theta^K=2^A. The unshifted full native norm is
rotation-invariant. Rotation can still change which forced row and
integer remainder is admissible; a selected component can also change
which norm is used.

## 4. Components and the forcing lost on projection

For the primitive word (1,2,3,2), the labels are (19,41,37,17)/25 and

    T=(1088+296X+82X^2+19X^3)/25,
    f=(X-4)(X+4)(X^2+16).

Here T(4)=192 and T(-4)=0. In h=X^2+16, however,
gamma=T mod h=(-224-8X)/25 has norm2048/25 and native1/25.
The corresponding integer quadratic in ascending full coefficients is

    (r_0-16r_2)^2+16(r_1-16r_3)^2
      =1024*((2x_3-x_1)^2+(x_2-2x_0)^2).

Literal degree-two clearing gives native25. For (1,3), the linear
component values are6 and2/7; for the repeated trivial (2,2) they
are8 and0, with nonzero native norm1.

A preserved full row need not force a nonzero component. In this
four-state example the full row p_2-3p_3 can be changed by u-3v
by adding h(u+vX), without changing the component. These changes
have gcd1, so every component polynomial has a lift preserving the
full row. A component-relative functional is required.

[[theory/g0_cycles/L12284_component_forcing_lattice/_index|L12284 supplies
that functional and the complete local feasibility criterion]]. In a
monic irreducible component, put s=S_c mod h and choose s_i nonzero.
Set lambda(u)=[X^i]((X-mu)u mod h). Then lambda(gamma)=s_i.
For a full binary lattice I_2 with a proved native norm divisor,
an integer P preserving lambda exists with gamma-P in I_2 and
(gamma-P)/gamma in R_mu exactly when

    s_i belongs to lambda(I_2).

The row forces nonvanishing in the component field. A basis of I_2
makes this an explicit ideal-membership test; CRT in the integer
kernel supplies the complete affine coefficient lattice. This proves
feasibility and native lower divisibility, without a real height bound.
If s=0 then gamma=0 and this forcing is unavailable. For a positive
unit source, the component containing the positive real root has
s(theta)>0 and is available, but need not have strict height: its
value192 in this example illustrates the distinction.

## 5. Complete Gaussian component class

For h=X^2+16, gamma=(-224-8X)/25 and s=32-8X. Choose
lambda(a+bX)=a-3b, with forcing-8. In coefficient coordinates the
complete binary lattices for norm valuation at least11 and12 are

    I11: H11=[[64,32],[0,8]], index512,
    I12: H12=[[64,0],[0,16]], index1024.

To derive them directly, write the norm as a^2+16b^2. If
v_2(a) differs from v_2(4b), the smaller doubled valuation is the
norm valuation. If they agree, the two odd squares sum to2 modulo8,
adding exactly one. Thus I11 consists of a=32A,b=8B with A=B
modulo2, and I12 of a divisible by64 and b divisible by16.
Their row images are8Z_2 and16Z_2, respectively. The forcing-8
meets the first and fails the second: the exact row ceiling is11.

For forcing c, every row-preserving integer polynomial is n(X+3).
The residual has

    a=-224c/25-3n, b=-8c/25-n,
    H11 coordinates=(-3c/25+n/64, -c/25-n/8).

For integer c, these coordinates are binary integers precisely when
n=64z. For odd c the norm valuation is exactly11. If 3 does not
divide c, the fixed row makes a nonzero modulo3, and a^2+16b^2
cannot vanish modulo3. Also gamma is a unit at3, so there is no
extra multiplier-local restriction. The complete native ratio is

    R_c(z)=c^2/25+2cz+50z^2.

For the unit source, R_1(z)-1/25=2z(25z+1)>=0 for every integer z.
The global minimum1/25 is attained at0. Both complex conjugates have
the same modulus, so the product height2048/25 is exact and the
paid native divisor is2048. The selected polynomial has degree2
and the minimizing subtraction P=0 has coefficient cost0.

For the literal ordinary clearing,
R_25(z)-25=50z(z+1)>=0. Its complete class has native minimum25
at0 and-1. The partial offset c=5 has minimum1, since
R_5(z)-1=10z(5z+1)>=0. Rationality alone does not force strictness
for a prescribed component and row. All clearings pay their actual
forcing and degree.

For the rank-one component X+4 on5/7, gamma=2/7, lambda(u)=-7u
and forcing-2. The only preserved-row P is0; its ceiling is1,
native1/7, and its ordinary clearing has native1.

## 6. Real geometry: two precise scopes

At coprime totals for mu=3, write R=Z[theta], theta^K=2^A, and
f_3=v_3 N(T). At fixed e>=0, the full native lattice J has index
2^(e-G(e))*3^f_3. Here G(e) counts the missing nonnegative integers
below e in the semigroup generated by A,K. The distinct residues
iA modulo K show that its exponent is
sum_(0<=i<K) max(0,ceil((e-iA)/K))=e-G(e). Counting the gaps by
residue gives G(e)<=(A-1)(K-1)/2.

For the trace metric sum_sigma |sigma(U)|^2, the order covolume is
sqrt(|disc R|)=K^(K/2)*2^(A(K-1)/2). With M=2^e*3^f_3,

    covol(J)/M >= K^(K/2)*2^((K-1)/2).

The fixed AM-GM certificate ball has squared radius K*M^(2/K),
so its volume divided by covol(J) is at most

    rho_K=pi^(K/2)/(Gamma(K/2+1)*2^((K-1)/2)).

This is below1 for K>=6: check K=6,7 directly, then use
rho_(K+2)/rho_K=pi/(K+2). Averaging over the full ambient torus
shows that some translates miss this fixed ball. The statement
also holds for any one fixed determinant-one twist respecting
complex conjugation. It does not locate translates supplied by
actual sources, or address a source-dependent choice among twists,
moduli, phases or components. It does not retire height selection.

There is also a full-source real estimate for a positive unit 3x+1
word. Put epsilon=D/3^K and rho=3/2^(A/K). Ordered affine rows give

    x_j*2^B_j/3^j=x_0+E_j,
    E_j=sum_(i<j) 2^B_i/3^(i+1),
    0<=E_j<=E_K=epsilon*x_0.

Thus y_j=x_j*2^(B_j-jA/K)=rho^j(x_0+E_j) lies between
x_0/(1+epsilon) and x_0*(1+epsilon). For every nonprincipal root
of f, the constant Fourier sum vanishes, giving
|sigma(T)|<=theta^(K-1)*K*x_0*epsilon. This bound uses positivity
and the full closing identity, but no integrality. It is not a
strict-height supplier by itself and cannot be imported unchanged
to the signed or multiplier-five controls.

## 7. Remaining link and evidence

The live construction must select, from the same hypothetical ordinary
positive unit source, an actual phase or irreducible component, a
nonzero forcing coordinate, a complete native lattice and an integer
coefficient vector whose paid height is strictly below its native
divisor. The component theorem supplies feasibility and nonvanishing;
the uniform selection and height input is unknown. A sufficient cover
of all noncoprime totals is also unproved. No remainder is asserted to
be a new cycle, and no strictly weaker keystone is claimed.

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/_index|The
portable evidence]] retains the exact polynomial inputs and six native
ordinary controls, checks the denominator identities, and verifies the
complete Gaussian class formulas using multiplication matrices and
reduced resultants. The all-integer inequalities above decide the
classes without a finite coefficient search. All proofs use only the
ordered affine source and elementary algebra; no external premise is
imported. The next construction couples the component row-image test
to its actual embedding geometry. The Gaussian class and degree-eight
floor certificate are successful first tests, not a uniform theorem.
