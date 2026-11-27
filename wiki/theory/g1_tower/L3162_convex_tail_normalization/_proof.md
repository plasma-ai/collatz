---
name: theory/g1_tower/L3162_convex_tail_normalization/_proof
desc: |
  Exact nonvanishing, primitive dyadic precision, and original-bank restart accounting for convex sampled reset tails.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-31T21:28:12Z
---

# theory/g1_tower/L3162_convex_tail_normalization/_proof

***

### Exact arbitrary-tape coordinates

For positive depths d_j and gaps g_j, put

    A_j=2^g_j-1,
    S_0=T_0=E_0=0,
    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=3^d_j E_j+A_j 2^T_j.

Then

    m_j(M)=(3^S_j M+E_j)/2^T_j,
    u_j=E_j/3^S_j,
    f_j(M)=M+u_j=2^T_j m_j(M)/3^S_j,
    u_(j+1)-u_j=A_j 2^T_j/3^S_(j+1).

T_j strictly increases, every A_j is odd, and all denominators of u_j
are odd. The compatible dyadic bank is

    rho=-sum_(j>=0) A_j 2^T_j/3^S_(j+1).

This series converges in Q_2 and rho is odd. At rho,

    f_j(rho)=-sum_(l>=j) A_l 2^T_l/3^S_(l+1),
    v2(f_j(rho))=T_j.                                (1)

The first term has uniquely least valuation. This does not identify
rho with the real value of a series. If a single integer realizes the
whole tape, its bank equals rho in Q_2; otherwise no such equality
with a positive integer is assumed.

### Convex sampling is always available

Choose reset indices t_0<t_1<... and put W_l=T_(t_l). Require

    W_(l+1)-W_l > W_l-W_(l-1)   (l>=1).               (2)

One can take t_0=0,t_1=1 and choose each next t minimally until its
clock increment exceeds the preceding increment. T_j tends to
infinity, so this construction never stops. Its possible height cost
is not ignored. H1 is not needed for this selection fact.

For n>=2 define

    H_n(M)=det(f_(t_(i+j))(M))_(0<=i,j<n)=a_n M+b_n. (3)

The degree is at most one: every entry has the same M coefficient,
so the M part is rank one. This is a different pencil from L1464.

### Exact nonvanishing and exact dyadic coefficient content

For every sample satisfying (2),

    v2(H_n(rho))=n W_(n-1),
    v2(a_n)=v2(b_n)=(n-1)W_(n-2).                   (4)

In particular a_n and H_n(rho) are nonzero. To see the first equality,
a permutation term at rho has valuation

    sum_(i=0..n-1) W_(i+pi(i)).

The arguments have sum n(n-1). Strict discrete convexity makes the
minimum n W_(n-1), attained only by the anti-diagonal permutation
pi(i)=n-1-i. The least term is unique, so no dyadic cancellation
occurs at that valuation.

For the coefficient a_n subtract each preceding row from the next,
working bottom to top. The first row is f_(t_j); the remaining entries
are delta_(i+j)=u_(t_(i+j+1))-u_(t_(i+j)), with i=0,...,n-2.
Each delta_l is a nonempty consecutive sum of the increments above,
so v2(delta_l)=W_l. The M coefficient is now the determinant with
first row all ones and these n-1 rows below it.

Among its terms, the bottom rows have uniquely least valuation when
the first row chooses column n-1, leaving columns 0,...,n-2, paired
in reverse order with rows 0,...,n-2. The value is
(n-1)W_(n-2). Indeed, any other retained column set has its sorted
entries componentwise at least 0,...,n-2 with one strict inequality;
W is increasing. On the smallest set, strict convexity gives the
unique reverse pairing. Thus v2(a_n) has the value in (4).
Since rho is odd and nW_(n-1)>(n-1)W_(n-2), the identity
b_n=H_n(rho)-a_n rho gives the same valuation for b_n.

Clear any common odd denominator D_n and divide the COMPLETE integer
coefficient gcd g_n of (D_n a_n,D_n b_n). The resulting primitive
polynomial is P_n(M)=A_n M+B_n. Both A_n and B_n are odd, and

    v2(g_n)=(n-1)W_(n-2),
    V_n:=v2(P_n(rho))
        =nW_(n-1)-(n-1)W_(n-2).                    (5)

The raw high valuation is therefore not all usable primitive precision.
The common factor also reduces the norm: (5) alone is not a proof of
negative margin or failure of the whole supplier. The exact identity is

    V_n-log2(|A_n|+|B_n|)
      =nW_(n-1)-log2 D_n-log2(|a_n|+|b_n|)
                        +log2 odd(g_n).             (6)

It explicitly leaves the ordinary determinant size and odd content.
Comparing nW_(n-1) directly with a primitive norm would be invalid.

If an integer M realizes the entire tape, (4) proves P_n(M)!=0, so

    2^V_n <= |A_n M+B_n| <= M(|A_n|+|B_n|).          (7)

There is no omitted positive root: the exact valuation proves that
rho cannot be a root. The finite version uses any prefix determining
rho modulo 2^(V_n+1), because A_n is odd. A root that survives a
shorter prefix is not silently rejected.

### Moving origins and the exact absence of a free prefix dividend

There is a stronger exact statement when g_j=1 for every j>=0.
Suppose local samples start at index zero and both their dyadic clock
W_l and their odd clock J_l=S_(t_l) are strictly convex. Put

    D=sum_(i=0..n-1) J_(2i).

Then 3^D H_n is an integer polynomial, its M coefficient is a 3-adic
unit, and its constant coefficient is divisible by 3.

Proof. For j>0, E_j is a 3-adic unit on g=1, so v3(u_j)=-S_j,
and u_0=0. Strict convexity makes the identity permutation the unique
MAXIMIZER of sum J_(i+pi(i)), with maximum D. In the M coefficient,
the identity product with M taken from position (0,0) contributes
valuation -D uniquely. Every other permutation has smaller sum, and
omitting an additional positive J only lowers it. In the constant
coefficient the identity term is zero because u_0=0, so every
remaining term has valuation at least -D+1. This proves the assertion.
After full primitive division its coefficients A,B therefore satisfy

    A odd, B odd, 3 does not divide A, 3 divides B.   (9)

Now restart at reset s>=1, but keep the original bank M:

    m_s=(3^S_s M+E_s)/2^T_s.

Pull a local primitive polynomial A m_s+B back to

    F(M)=A 3^S_s M+(A E_s+B 2^T_s).                 (10)

This polynomial is already primitive: gcd of its two coefficients
is exactly one. No prime other than 3 can divide both, because A is
odd and gcd(A,B)=1; and 3 cannot divide the second coefficient,
since E_s is congruent to A_(s-1) 2^T_(s-1) modulo 3, a 3-adic unit
because g_(s-1)=1, and (9) holds. The two coefficients are also odd.
Its exact evaluation precision and necessary norm cost are

    V_original=T_s+V_local,
    ||F||_1 >= 3^S_s |A|,
    V_original-log2 ||F||_1
       <=V_local-log2|A|-log2(3^S_s/2^T_s).         (11)

The factor in the last term is the complete prefix multiplier, not a
new freely chosen initial bank. Equations (10)-(11) are also obtained
by computing the globally shifted determinant directly; the scalar
between the local and global unprimitive determinants cancels exactly
on primitive division. This makes the repair's accounting explicit.

All local h=3 samples t_l=3l, at any restart s, meet the hypotheses.
The exact test covers s=1,3,10,30 and n=2,3,4,6,8,10. All 24 pullbacks
have content one and match the direct global determinant. For s=30,
n=10 the local pair is (V,H)=(1026,1840); the original-seed pair is
(1251,2134). This calculation rules out a free prefix-content gain in
this family, not all benefits of choosing a later sample window.

### Primitive cofactor projection: an exact projection formula

The ordinary size in (6) can be attacked without repeatedly expanding
an affine determinant. Let D=3^S_(t_(2n-2)) and put

    Z_ij=D*u_(t_(i+j)),
    C_ij=Z_ij-Z_i0   (j=1,...,n-1).

Let c_i=(-1)^i det(C with row i deleted), k=gcd_i c_i, and z_i=c_i/k.
The nonzero derivative in (4) guarantees that this cofactor vector is
not zero. It is the primitive integer kernel vector of C^transpose.
Column subtraction and cofactor expansion give exactly

    det(D*M+Z_ij)=k*(D*sum_i z_i*M+sum_i z_i Z_i0).   (12)

Thus the primitive polynomial is obtained by dividing the FULL gcd of
the two projected integers in parentheses. This formula separates the
common determinantal divisor, which cancels, from the primitive
kernel's projected size and its extra numeric gcd. The first test
checks the primitive kernel equation and equality with the independent
direct determinant at 12 h=3/irregular samples through n=10 (66 checks).

A bound on the primitive projected pair, after this final gcd, is the
concrete next estimate. Small rank, the existence of an integer kernel,
or the size of a shortest unprojected kernel basis does not prove it.
The h=3 and irregular examples already test the exact projection; its
finite negative margins remain. This gives an explicit nonperiodic projection object; its primitive size
is still an open estimate, separate from the finished index calculation.
