---
name: theory/models_computation/sparse_transport/L8087_source_line_gluing/_proof
title: "Source-line covariance and content-aware gluing \u2014 proof"
desc: "Complete author argument with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Source-line covariance and content-aware gluing — proof

## Conventions

Use A=3^40, B=2^63, M=A-B, d=3^19, c0=8d+2^33,
rho=A/B and q=B/A. The native balanced pair orders are (10,9) and
(9,10), with B y_next=A y+c0+d epsilon and epsilon in {0,1}.
Put Y=M y+c0. An actual source retains n, R=n+1, companion
m=(3n+11)/4 and weight 4/R^2. Its actual guards give positive integers
Y_i, Y_i+d<=rho^i(Y0+d), and Y0+d<7MR. An abstract recurrence is
not asserted to have a complete original-source lift. For an actual
native source and t>=1 set v_t=Y_t/d; this is an integer coprime to M. Indeed d divides A,
gcd(B,d)=1, Y_t=M y_t+c0 and gcd(c0,M)=gcd(d,M)=1.

For c=(c_0,...,c_D), write Z_t=sum c_i Y_(t+i), H=sum |c_i| and
H_+=sum max(c_i,0), H_-=sum max(-c_i,0). K(N,w,t) consists of
integer vectors with N coefficients satisfying sum c_i epsilon_(t+i+j)=0
for 0<=j<w. All specified digits and states must be available. Degree
bounds may use zero padding, but all displayed affine images use the same
declared D. No result here pays a fresh source atom at a later section.
Identify c with C(X)=sum c_i X^i. Its affine image is Phi(c)=(U,V),
where U=sum c_i A^i B^(D-i) and
V=sum c_i sum_(j<i) A^(i-1-j)B^(D-i+j)epsilon_(t+j).
It satisfies B^D Z_t=U Y_t+Md V by finite iteration of the recurrence.
At offset t+j write its second component as V_j and put
b_j=sum c_i epsilon_(t+j+i).

Two independent source-line relations give an exact gluing construction. Their full coefficient content and quotient multipliers enter its cost.

First, **PROVED covariance** explains why rotation is not automatic.
For one c with D=N-1, write its images at consecutive offsets as (U,V_j)
and b_j=sum c_m epsilon_(t+j+m). The exact recurrence gives

    B V_(j+1)=A V_j-U epsilon_(t+j)+B^D b_j.      (11.1)

When c has contact w, the last term is zero for j<w. If its first image
is k(M,-v_t), then every available contact shift has image
k(M,-v_(t+j)). Thus the source line itself transports exactly as the
original source does. Adjacent windows alone do not give transversality.

Here is the repaired construction, with its full cost. Suppose c,e are
independent coefficient vectors in K(N,w,t) with nonzero images
k_c(M,-v_t), k_e(M,-v_t). Let g=gcd(k_c,k_e). Then

    f=(k_e/g)c-(k_c/g)e=(BX-A)h,
    h in K(N-1,w+1,t).                           (11.2)

The equality of integer lattices in L8080 proves integer division, and
independence makes h nonzero. If ell is the positive gcd of the coefficients
of h, put h0=h/ell. With H_c=||c||_1 and H_e=||e||_1,

    ||h0||_1 <= (|k_e| H_c+|k_c| H_e)/(g M ell).  (11.3)

This gives one more contact and one less degree. It does NOT itself prove
that h0 detects. It also does not bound its cost without k_c,k_e,g,ell.
Discarding ell can grossly overstate the cost; treating it as a favorable
unspecified factor can grossly understate it.

### Same-original first test and the apparent source-height cancellation

At t=1,w=8,N=16, use three short native kernel rows u,v,z with rank-two
affine images. Form two actual zero relations

    c=primitive(Z_v u-Z_u v),
    e=primitive(Z_z u-Z_u z).

All four retained originals provide independent, non-shift pairs. They
have nonzero primitive images and annihilate the actual Y windows at all
shifts 0,...,8. Equation (11.1) holds at every one of those shifts.
Their initial coefficient norms are large, as the earlier source-line
lower bound requires. The complete gluing costs are:

| Original code | Input norm bitlengths | Reduced multiplier bitlengths | Output before content division | Primitive output norm bitlength |
| --- | --- | --- | --- | --- |
| random | 3436,3436 | 383,383 | 3755 | 323 |
| Thue--Morse | 3373,3371 | 64,66 | 3373 | 195 |
| increasing runs | 3374,3248 | 1,127 | 3312 | 66 |
| negative-2/3 code | 3311,3311 | 192,192 | 3440 | 132 |

Every primitive output detects at contact 9, degree 14. Every full
unchanged-source margin is still negative. The check retains the complete
vectors, source data, primitive content effect and affine images.

The large cancellation has an exact explanation; it is not new evidence
for a source-height saving. Put Delta_uv=U_u V_v-U_v V_u, and similarly
for the other pairs. The three-row relation

    r=Delta_vz u-Delta_uz v+Delta_uv z

has Phi(r)=0. Before primitive normalizations, the cross combination of
the two zero forms is proportional to Z_u r. After division by BX-A
and removal of coefficient content, (11.2) is exactly the primitive
form obtained directly from r. This identity was checked on all four
native cases. The source factor introduced when manufacturing the zeros
is what subsequently cancels. The construction STARTED with two
independent affordable affine images, so these finite tests cannot
establish that independence in the difficult rank-one case.

### The control that prevents automatic escape

Use the already retained enlarged alphabet with exactly the native
A,B,c0,d: start y0=1 and choose
epsilon=-(A y+c0)d^(-1) mod B in {0,...,B-1} at each step.
At t=1,w=8,N=16 take the zero-padded polynomials

    c=1-X^2-X^3+X^4,  e=Xc.

Both have norm four, contact eight and nonzero images on the actual
source line. Reduced cross combination and division in (11.2), followed
by primitive normalization, return c itself, now in a shorter padded
vector. It still vanishes on Y and still has nonzero affine image. The
ninth contact was already encoded by the shifted input; its first
nonzero digit convolution is at shift 9 and its first nonzero Y value
is at shift 10. No infinite contact is claimed. Its correct height cap
is Y0+d(B-1), not Y0+d.

This refutes automatic escape from gluing plus primitive normalization
without binary structure. It also shows why monomial-shift input pairs
cannot be credited as a new relation. The native test above explicitly
excludes such pairs. Neither control refutes an eventual quantitative
binary theorem using genuinely different relations.

**Exact remaining input, OPEN.** In the hard case all affordable forms
have affine images on k(M,-v_t). To use (11.2), one must select distinct
primitive polynomial relations in that case and bound their reduced
quotient multipliers AND integer content/lift so that contact gains
outpace the resulting norm and degree costs. One must then prove that
the iteration detects or reaches a positive-source contradiction.
Qualitative rank two of the full image, line covariance, and the limit
identity supply none of these rates. The tested three-row construction
does not bootstrap rank two from rank one.

## Verification scope

The argument is author-recorded. The linked finite evidence checks its retained arithmetic witnesses and controls; it does not establish the missing all-height selector or the full occupation estimate.
