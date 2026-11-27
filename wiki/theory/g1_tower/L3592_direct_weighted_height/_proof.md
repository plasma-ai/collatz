---
name: theory/g1_tower/L3592_direct_weighted_height/_proof
desc: Keeping the degree weights inside evaluation gives the exact original-prefix inequality and its geometric-series rate.
tags: []
sources: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:29:51Z
---

# theory/g1_tower/L3592_direct_weighted_height/_proof

***

## Exact evaluation of the normalized family


Let beta be odd and positive, x=2/beta, and let w_0,...,w_D be
nonnegative integers. Write actual integral polynomials as

    P(X)=sum_(i=0..D) 2^w_i u_i X^i,
    Q(X)=sum_(i=0..D) 2^w_i v_i X^i,
    max_i(|u_i|,|v_i|)<=H.

The complete evaluation cost is the positive integer

    S_D(beta,w)=sum_(i=0..D) 2^(i+w_i) beta^(D-i).

For A=beta^D P(x), B=beta^D Q(x), the triangle inequality gives
|A|,|B|<=H S_D. Every diagonal weight remains in this computation;
no inverse image or quotient norm is being assigned for free.

Suppose Phi_2(x)=p/q, with integers p,q and q nonzero, and every pair in
an integral family has v2(Q(x)Phi_2(x)-P(x))>=e. If the evaluated family
has rank two, at least one qA-pB is nonzero. It is an integer divisible
by 2^(e+v2(q)). Therefore

    2^(e+v2(q)) <= (|p|+|q|) H S_D.                 (1)

This is a statement about the actual finite family. It does not require
that the family be a primitive basis of the unrestricted integer kernel.

## One original positive bank

For the reset sequence, retain its exact clocks and offset:

    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=3^d_j E_j+(2^g_j-1)2^T_j,
    S_0=T_0=E_0=0.

The starting bank of tail s is

    M_s=(3^S_s M+E_s)/2^T_s,
    Phi_(s,2)(2/3)=-3^d_s M_s.

For a pair with image (A,B), its actual original-bank polynomial is

    W(M)=2^T_s A+3^d_s E_s B+3^(S_s+d_s) B M.

On a compatible fixed M, v2(W(M))>=e+T_s. Rank two ensures some W(M)
is nonzero, without choosing a favorable new source. Since E_s>=0 and
M>=1,

    |W(M)| <= 2^T_s M C_s H S_D(3,w),
    C_s=1+3^d_s(3^S_s+E_s)/2^T_s.

Consequently the exact necessary inequality is

    M >= 2^e/(C_s H S_D(3,w)).                       (2)

The powers of two in the original prefix cancel only after both the
valuation and the full three-term polynomial have been written. The
offset E_s and initial-depth factor 3^d_s are retained. No primitive
content improvement is used. A cofinal sequence whose right side tends
to infinity would exclude that one fixed positive integer.

## Applying the integer weighted kernel

[[theory/g1_tower/L3447_weighted_parameter_norm/_index|L3447 constructs the actual weighted integer sublattice]]. For w_n=floor(sigma*n), its hypothesis is v2(c_n)>=min(w_n,w_L)-K on the entire support. Its normalized unknowns are q_j=2^(K+1+w_j)b_j and a_i=sum_(j<=i)c_(i-j)2^(K+1+w_j-w_i)b_j. The integral constraints for D<i<L impose contact L. This sublattice spans the full rational Pade space and every mapped pair has

    e>=L+w_L.                                        (3)

The normalized coefficient bound H used in (2) includes both a_i and 2^(K+1)b_i. It is not the norm of b alone. No equality with the unrestricted primitive integer kernel is assumed. If |c_n|<=2^(w_n+A_0) below L, the normalized entries are at most 2^(A_0+K+1); this alone does not bound the last useful size.

## The exact geometric sum and the saved height

Write sigma=a/b with nonnegative integer a and positive integer b. Set

    R=2^(a+b)/beta^b,
    U=sum_(r=0..b-1) 2^(r+floor(ar/b))/beta^r,
    U_k=sum_(r=0..k-1) 2^(r+floor(ar/b))/beta^r.

If D+1=mb+k, 0<=k<b, then direct grouping gives

    S_D/beta^D = U(1-R^m)/(1-R)+R^m U_k.             (4)

For R=1 the corresponding expression is mU+U_k. In particular,
when beta=3,

    sigma=1/4: S_D/3^D <= 195/49,
    sigma=1/2: S_D/3^D <= 15.

At slope 1/2, replacing the normalized coefficient bound by
2^floor(D/2)H and then using the unweighted evaluation bound 3^(D+1)
wastes at least floor(D/2)-log2(5) bits. The actual returned mapped
maximum can be smaller than that diagonal bound; the evidence compares
both costs separately.

More generally,

    log2 S_D = max(log2 beta,1+sigma)D+O(log(D+2)).   (5)

For L/D tending to t and beta=3, (2)--(3) therefore give the sufficient
asymptotic rate

    (1+sigma)t-max(log2 3,1+sigma)
        -limsup_D (log2 H+log2 C_s)/D.

At sigma=1/2 and t=19/10 the available rate before the size and prefix
costs is 57/20-log2 3, greater than 5/4 bits per degree, since 3^5<2^8. A subexponential
last minimum is sufficient but unnecessary: any smaller exponential
rate, with the source cost paid and rank at the same indices, suffices.


## Controls and verification scope

The rational cyclic series 1/(1-2X), 1/(1-2X^2), and 7/(1-8X^2), evaluated at 2/3, 2/3 and 2/5, have values -3,9,-25. For a series c/(1-2^g X^d), contact L>D+d forces the polynomial cQ-(1-2^g X^d)P, of degree at most D+d, to vanish identically. Thus the full space consists of multiples of (c,1-2^g X^d), and its evaluation has rank one and preserves the actual bank root. The signed toll and multiplier-five denominator are kept in their own identities. The original-source seed-seven determinant is Delta(u)=9(u-7)/4096. The conditional height theorem neither supplies cofinal rank/size alignment nor excludes these controls. The proof is author-recorded; finite replay is not independent review.
