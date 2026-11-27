---
name: theory/g1_tower/L3377_contact_threshold_failure/_proof
desc: "A complete rank-two contact family has unbounded absolute and relative metric potential while its fully paid primitive ratio tends to zero."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# theory/g1_tower/L3377_contact_threshold_failure/_proof

***

## Actual word and complete contacted family

Let a,eta be one of (3,1),(3,-1),(5,1), and fix g>=2. Since a is odd,
choose the odd positive residue m satisfying

    a^3*m+(a-4)*eta=2^(g+2) mod 2^(g+3).

For a=5, add one of 0,2^(g+3),2*2^(g+3) to impose 4m=eta mod 3.
Set Y=4m and x_0=(Y-eta)/(a-2). This is a positive integer. In the chart
R=(a-2)x+eta its first two odd steps reach a^2*m, the next zero reaches
(a^2*m+eta)/2, and the next odd step reaches
(a^3*m+a*eta)/4. The congruence is equivalent to

    (a^3*m+a*eta)/4-eta = 2^g mod 2^(g+1).

Thus the next g steps are even and the following one is odd: the full
word begins 11 0 1 0^g 1. In particular v2(Y)=2. Its complete odd-index
source begins

    f_0=f_1=0, f_2=eta, f_3=eta*t, t=2(2^g-1).

At degree two take P(s)=p_0+p_1*s+p_2*s^2. Its sole full contact is
p_1+t*p_0=0. The weighted coefficients, image and price are

    z=(4p_2,2a*p_1,a^2*p_0),
    u=z_0+z_1+z_2, v=delta*z_2, delta=4eta/a^2,
    Pi=Y+|delta|, D=sum|z_j|.

Equivalently the image rows are (1,0),(1,0),(1,delta), and the contact
normal is (0,eta/(2a),eta*t/a^2). This explicitly defined full contact
kernel is distinct from the adjacent-block mixed family.

## Exact metric and unbounded potential

Put c=2t/a. The unique lift of image (u,v) is

    z=(u+(c-1)v/delta, -c*v/delta, v/delta).

Its squared Euclidean coefficient norm is (u,v)Q(u,v)^t, with

    Q=((1,(c-1)/delta),
       ((c-1)/delta,((c-1)^2+c^2+1)/delta^2)),
    detQ=(c^2+1)/delta^2>0.

Hence the contact retains rank two for every g. Define the root metric
alpha=(1,-Y)Q(1,-Y)^t and chi=alpha^2/detQ. With

    A0=(delta-(c-1)Y)^2+c^2*Y^2+Y^2,

direct substitution gives

    chi=A0^2/[delta^2*(c^2+1)].

Without the contact, the image Gram matrix is T^t*T for the three
stated image rows. Its inverse gives

    chi_0=[2Y^2+(Y+delta)^2]^2/(2delta^2).

Here c>=1, |Y+delta|<=2Y and c^2+1<=2c^2. Therefore
A0>=c^2*Y^2, while 2Y^2+(Y+delta)^2<=6Y^2, and so

    chi/chi_0>=c^2/36, chi_0>=2Y^4/delta^2>=Y^2.

As g increases c tends to infinity. The integer m also tends to infinity:
the nonzero integer a^3*m+(a-4)*eta has valuation exactly g+2 and
therefore absolute value at least 2^(g+2). This proves the asserted
unboundedness on the chosen actual integer banks.

## Complete integer image and primitive payment

The entire integer polynomial kernel has basis (1,-t,0),(0,0,1).
Their images are

    (a^2-2at,4eta), (4,0),

whose determinant is -16eta. Both are in
Gamma_4={(u,v): Yu+v=0 mod 16}. For example the defining congruence
implies m=-eta mod 4, so Y*(a^2-2at)+4eta=0 mod 16.
Since this congruence lattice also has index 16, the two bases generate
the same integer image; no hidden odd index remains.

The vector (4,0) is nonroot and has cost four. Conversely if D<4, then
|v|<=|delta|*D<2, whereas every integer polynomial image has 4 dividing v.
Thus v=0. Since Y has valuation two, Gamma_4 membership forces 4 dividing
u, contradicting D>=|u| for a nonzero image. The complete nonroot
minimum is therefore four.

Its gcd is four, primitive image (1,0) and effective precision two.
The paid primitive ratio is 4/(Y+|delta|), tending to zero. An unbounded
potential has not paid the source price or the complete image arithmetic.

These prefixes are actual positive integers for all three controls.
They do not satisfy a deep H1 selection hypothesis: the first depths
are two and one. A threshold depending on Y, or conditioned on one
hypothetical H1 orbit, is not contradicted. The generic implication
from exceeding a fixed absolute or relative metric threshold to a
paid ratio above one is contradicted by this full rank-two family.


## Verification standing

This is an author-recorded argument. The exact finite checks test the
specified identities and witnesses; the universal deductions are the
written proof. No independent review or unexamined external theorem
is used as a warrant. The evidence page gives the reproducible scope.
