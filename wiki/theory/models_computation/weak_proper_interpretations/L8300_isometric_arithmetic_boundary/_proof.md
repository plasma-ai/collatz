---
name: theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/_proof
desc: "Reverse Fourier moments give the exact arithmetic boundary with a uniform post-limit constant."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/_proof

Standing: author-derived conditional theorem and an exact nonempty class test.
This supplies the arithmetic side of the drifting-isometry AST argument. It
does not prove parity-gain decorrelation or exclude every orthogonal pair.

## 1. The condition and its first test

Let R_0,R_1 be real orthogonal matrices. For theta in R put

    H(theta)=(R_0^T+exp(i theta)R_1^T)/2.

Assume that for some h>=1 and eta<1,

    ||H(theta_h)...H(theta_1)|| <= eta

for every h-tuple of phases. Products of arbitrary length then decay
exponentially, uniformly in their phases. In particular rho((R_0+R_1)/2)<1.

This condition is not empty or only numerical. In dimension three let
S_0=R_0^T, S_1=R_1^T and U=S_0^(-1)S_1=R_0 R_1^T. Suppose U is a rotation
whose angle is neither zero nor pi, with axis u, and S_0 u is not parallel
to u. Then h=2 works. Equality in ||H(theta)v||<=||v|| requires
S_0 v=exp(i theta)S_1 v, so v is an eigenvector of U. After one equality
step the image is S_0 v. Two consecutive equalities would make both v and
S_0 v eigenvectors of U. U has three distinct complex eigenlines: its real
axis and two conjugate lines spanning the perpendicular plane. A real
orthogonal matrix can carry one such line to another only if it preserves
the axis up to sign. This contradicts the hypothesis. Compactness of the
two phase circles and the unit sphere now gives a strict uniform bound.

An exact example is R_0 a rotation about x with cosine 3/5 and sine 4/5,
and R_1 a rotation about y with cosine 5/13 and sine 12/13. Then

    trace U=79/65,  u=(-3/2,2,1),  S_0 u=(-3/2,2,-1),
    u cross S_0 u=(-4,-3,0).

Thus the condition is proved for this rational pair. A phase-grid computation
is unnecessary for its warrant. Some monomial/permutation pairs fail this
condition; it is not silently imposed on all orthogonal representations.

## 2. Centering and the reverse walk

For affine digit maps G_b(z)=R_b z+c_b define
mu=(I-(R_0+R_1)/2)^(-1)(c_0+c_1)/2 and center at mu. The new translations
v_b=R_b mu+c_b-mu have mean zero, so v_0=-v_1. Put

    sigma^2=(||v_0||^2+||v_1||^2)/2,
    Sbar=(R_0^T+R_1^T)/2,
    dbar=(R_0^T v_0+R_1^T v_1)/2,
    ybar=(I-Sbar)^(-1)dbar.

Let u_w be the translation of the centered affine word, and let R_w be its
orthogonal linear part, with w read least significant digit first as the
operator product. The reverse variable y_w=R_w^T u_w obeys, when appending
a more significant bit b,

    y_new=R_b^T y_old+R_b^T v_b.                              (1)

On a uniform K-bit word, E||u_w||^2=K sigma^2 exactly and E y_w -> ybar.

Fix an odd modulus C and a nonzero Fourier frequency k modulo C. For the
first i low bits put phi_i=E exp(2 pi i k w/ C). Independence gives the exact
geometric-sum bound

    |phi_i| <= min(1, 2/[2^i |1-exp(2 pi i k/C)|]).           (2)

The Fourier first moment m_i=E[y_w exp(2 pi i k w/C)] obeys

    m_(i+1)=H(2 pi k 2^i/C)m_i + (R_0^T v_0+exp(2 pi i k 2^i/C)R_1^T v_1)phi_i/2. (3)

Uniform contraction of the H products, combined with (2), makes m_K tend
to zero exponentially, with a possible polynomial K factor. Constants may
depend on the fixed C. Fourier inversion therefore proves

    E[y_w | w=r mod C] -> ybar

uniformly over the finitely many residues r. The same argument without the
inhomogeneous term makes E[R_w | w=r mod C] tend to zero. No spectral-gap
constant uniform in C is needed: K tends to infinity first.

## 3. Exact limit for the far end

Let a(n)=z(n)-mu be the centered actual state, initialized by a(1)=s-mu.
For fixed odd C and d>=0, decompose n'=Cm+d, m uniform in [2^K,2^(K+1)), as

    n'=(C+h)2^K+w.

The K-bit w is exactly uniform. Except O_(C,d)(1) boundary inputs, h is the
unique integer in [0,C) determined by

    h=(d-w)2^(-K) mod C.

Its distribution tends to uniform on that interval. The exceptions have
vanishing contribution because ||y_w||=O(K), while the finite top states
a(C+h) are fixed when C,d are fixed.

Now a(n')=R_w a(C+h)+u_w. The residue-conditioned limits above give

    E||a(n')||^2-K sigma^2
       -> (1/C) sum_(t=C)^(2C-1) [||a(t)||^2+2<ybar,a(t)>], (4)
    E a(n') -> 0.                                          (5)

The limit is independent of d. This identifies the arithmetic boundary constant without assuming independence of the residue and the reverse walk.

## 4. Uniform size of the arithmetic boundary constant

Define J(x)=||x||^2+2<ybar,x>. Directly from the equation for ybar,

    (J(R_0 x+v_0)+J(R_1 x+v_1))/2=J(x)+sigma^2.             (6)

Decompose [C,2C) into maximal aligned dyadic blocks. A block with k free
bottom bits has a fixed top prefix after the leading one of length at most
floor(log2 C)+1-k; at most two blocks have any given k. By (6), its average
J equals J at that actual prefix plus k sigma^2. Every prefix of length h
has norm at most ||s-mu||+h max_b||v_b||, so its corrected energy differs
from J(s-mu)+h sigma^2 by O(1+h^2). Weighting by the geometric block sizes
gives, uniformly in C,

    (1/C)sum_(t=C)^(2C-1) J(a(t))
        = sigma^2 log2 C+J(s-mu)+O(1).                     (7)

This proves a genuine uniform O(1) after the K-limit; it is not inferred
from pairwise digit independence. The reverse Fourier contraction is the
additional ingredient needed for (4).

## 5. Repaired AST necessity

For a fixed j-bit suffix B, let u_B be its centered affine translation. The
source average has centered mean u_B and second moment
K sigma^2+J(s-mu)+||u_B||^2+o(1). The original readout is
||a+mu||^2, so define

    gain(B)=||u_B+mu||^2-||mu||^2.

Using (4)--(7) in the native averaged inequality, whose multiplier is C=3^o,
gives a constant M independent of B and j such that every weak certificate
in this class must satisfy

    gain(B)+j-(1+sigma^2)o(B)log2 3 >= -M.                  (8)

Thus the suffix functional has a justified arithmetic boundary for this explicit Fourier-contracting class. The class-wide contradiction still needs a suffix
family with gain below its parity climb cost. A long-period numerical scan
or parity-tilt sample does not prove that missing assertion.


## Integrality and scope

The comparison is obtained by telescoping the first j native steps of the
positive integers 2^j m+B, with K>=2 and their actual leading one. A rational
parity pattern only chooses a residue B. No density statement substitutes for
a comparison along one finite integer orbit. Changing the arithmetic rule
changes its multiplier, suffix map and carry; no conclusion for 3x-1 or 5x+1
is obtained without proving those interfaces. Bounded control cycles remain
consistent with weak properness.
