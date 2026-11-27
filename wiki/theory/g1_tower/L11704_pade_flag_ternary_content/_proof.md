---
name: theory/g1_tower/L11704_pade_flag_ternary_content/_proof
desc: |
  Exact image ideals from unique extremal minors, with a paid integer nonroot extraction.
tags: []
sources: []
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T16:10:00Z
---

# theory/g1_tower/L11704_pade_flag_ternary_content/_proof

***

Verification: author-recorded, tier 0; no independent review or Lean
verification. This proof concerns the specified nonlinear unit-gap
grammar. It is not an acquisition theorem for actual H1 carries.

## Complete notation

Fix r>=1, m=3r, n=2r, L=m+n+1, q=2/3 and z=2^18/3^17.
Write alpha=log2(3).
All indices in sums start at zero. Set

    c_i=i(i-1)/2+sum_(v=0)^i floor(sqrt(v)),
    h_j=j(m+n-j),    E=m(m+1)/2+mn+18L,
    F(X)=sum_(i>=0) q^c_i X^i,
    Q_a(X)=sum_(j=0)^n 2^(mj)a_j X^j/3^h_j,
    P_a(X)=[Q_a(X)F(X)]_(degree<=m),
    t_k(a)=[X^k]Q_a F,
    Lambda_bin={a in Z^(n+1): v2(t_k(a))+18k>=E for all k>m},
    H_j=h_j+c_(m-j)+17m,    H=max_j H_j,
    H_Q=n(m+17)-16,    G=H-H_Q,
    ell(a)=3^H P_a(z),
    Araw(a)=3^(H+16)Q_a(z),    Braw(a)=ell(a),
    w_j=2^((m+18)j)/3^(h_j+17j),    W(a)=sum_j |a_j|w_j.

Here v2(0)=+infinity. The coefficient obligations for k>=L are
automatic, since min_j[mj+c_(L-j)]+18L>=E and c is increasing.
Consequently Lambda_bin has finite power-of-two index in Z^(n+1).
Both raw columns are integers, with 3^G dividing Araw. These are the
complete denominator and precision conventions of
[[theory/g1_tower/L11696_modular_source_image/_index|L11696]] and
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697]].
For one positive ordinary source realizing every native prefix,
v2(Araw*u_0+Braw)>=E, with both full residuals retained.

## Statement

Put m=3r, n=2r, c_i=i(i-1)/2+B_i, B_i=sum_(j<=i)floor(sqrt j),
h_j=j(m+n-j), H_j=h_j+c_(m-j)+17m and H=max H_j. Let j_star be the
largest maximizing index. For 0<=S<=n let

    V_S={a in Q^(n+1): t_(m+1)(a)=...=t_(m+S)(a)=0},
    F_S=V_S cap Lambda_bin,
    ell(a)=3^H P(z),
    nu_S=v3(gcd{ell(a):a in F_S}).

Then F_S has rank n+1-S and

    nu_S=H-max_(S<=j<=n) H_j.                         (TK1)

In particular ell(F_S) contains a ternary unit exactly when S<=j_star.
For S>j_star the exact mandatory order is H-H_S, not zero. This is also
the ternary order of the image ideal; it is not a size estimate.

For every S<=n, nu_S<G, because

    G-nu_S=max_(j>=S)H_j-H_Q
       >=H_n-H_Q=c_(m-n)+17(m-n)+16>0.

Consequently the full exact-Pade line V_n already has an integer nonroot
guard at every order. Its primitive integer generator has B of ternary
order H-H_n before primitive division and A of order at least G. Every
nonzero rational rescaling gives the same primitive pair up to sign, with
3|A and 3 not|B. In particular its evaluated pair is nonzero. The exact
adaptive-Pade route still owes the height of all its outside cofactors;
it no longer owes integer nonvanishing for this particular grammar.

## Rank and removal of binary congruences at three

Strict convexity of c gives a unique minimum binary valuation in every
square tail minor with distinct increasing row and column indices. Hence
the first S tail rows have rank S. Their rational kernel has dimension
n+1-S and its intersection with Z^(n+1) is a saturated lattice of that
rank. Lambda_bin has power-of-two index in Z^(n+1). Its intersection with
this kernel consequently has power-of-two index in the saturated kernel.
Thus the two ell image ideals have the same valuation at three. No odd
denominator is discarded: this step is a statement only about localization
at three, and says nothing about the ordinary size of a representative.

## Determinantal-divisor calculation

The tail matrix has entries

    T_(s,j)=2^(mj+c_(m+s-j))/3^(h_j+c_(m+s-j)),
    1<=s<=S, 0<=j<=n.

Clear each row by a power of three. For any selected columns
j_1<...<j_S, its determinant has a unique term of least ternary valuation:
the reverse matching of increasing row and column indices. Strict
convexity of c makes every inversion swap strict. Row and column powers
are common to all permutation terms. Put

    M_S=max_(j_1<...<j_S) sum_(i=1)^S
          [h_(j_i)+c_(m+S+1-i-j_i)].

For the augmented matrix with the ell row, its last partial-sum term,
at index m, has strictly largest ternary denominator in each column.
The unique reverse matching pairs this smallest row index m with the
largest selected column t. If M_S(t) denotes the same maximum with every
j_i<t, the augmented maximum denominator is

    max_(t>=S) [H_t+M_S(t)].

The common row-clearings cancel on taking the ratio of the (S+1)st and
Sth determinantal divisors. In Smith coordinates that ratio is precisely
the gcd of ell on the saturated kernel: the first S diagonal factors
multiply every augmented minor, and the other entries of the transformed
ell row are its values on a kernel basis. Therefore

    nu_S=H+M_S-max_(t>=S)[H_t+M_S(t)].               (TK2)

The proof for S=0 is the direct gcd of the ell columns. All determinants
here are exact rational determinants; the powers of two are ternary units.

## Evaluation of the maxima

The functions H_j are concave on integer indices because

    H_(j+1)-H_j=n-j-floor(sqrt(m-j))

is nonincreasing. For the ith column position define

    g_i(j)=h_j+c_(m+S+1-i-j).

Its first difference is

    g_i(j+1)-g_i(j)
      =n-S+i-j-1-floor(sqrt(m+S+1-i-j)),            (TK3)

also nonincreasing. If S<=j_star, cap each chosen j_i at
j_star-S+i-1. These caps are nonnegative and strictly increasing, so the
new chosen columns remain distinct and increasing. At the cap, (TK3) is
at most n-j_star-floor(sqrt(m-j_star)), which is nonpositive (also when
j_star=n). Concavity makes it nonpositive at every larger j. Capping
cannot reduce the objective. A maximizing tail set
therefore exists entirely below j_star, so M_S(j_star)=M_S.

If S>j_star, H_S-H_(S-1)<0. In particular

    floor(sqrt(m-S+1))>=n-S+2.

Equation (TK3) at j=i-1 is at most
n-S-floor(sqrt(m-S+2))<0. By concavity it is negative for every
j>=i-1. Every increasing column set has j_i>=i-1, so the tail maximum
is attained at 0,1,...,S-1. Thus M_S(S)=M_S.

In the first case H_(j_star)=max_(t>=S)H_t; in the second H_S is that
maximum. Since always M_S(t)<=M_S, both cases give

    max_(t>=S)[H_t+M_S(t)] = M_S+max_(t>=S)H_t.

Substituting in (TK2) proves (TK1).

## Explicit unit vector when S<=j_star

Take any maximizing index t for H with t>=S, and the consecutive support
J={t-S,...,t}. Let y be the alternating cofactors of the S tail equations
on these S+1 columns, clear every denominator, and divide their whole gcd.
This is a primitive integer vector in V_S. Put i=t-S. If D_l is the largest
denominator exponent in the cofactor omitting column i+l, reverse matching
gives

    D_l-D_0=h_i-h_(i+l)
             +sum_(v=1)^l Delta_(m+S-i-2v+1),
    Delta_j=c_(j+1)-c_j=j+floor(sqrt(j+1)).

The increments D_(l+1)-D_l=t-n+floor(sqrt(m+S-i-2l)) are nonnegative:
their minimum is t-n+floor(sqrt(m-t+2)), which is nonnegative at a
maximizing t. Hence D_S=max D_l and v3(y_t)=0.

The denominator exponent of the lth summand in ell(y), after including
the cofactor, has increment

    Delta_(m+S-i-2l-1)-Delta_(m-i-l-1)>0, l<S.

Thus the t-column is its unique least-valuation term. Since H_t=H,
ell(y) is a ternary unit. Multiply y by the least power of two satisfying
all remaining binary coefficient obligations. This lands in F_S and
preserves its ternary unit. This last power and every outside cofactor in
y remain ordinary size costs.

The construction alone is not
the price theorem: at (r,S)=(8,7),(16,13), its log2 W is about
172.763 and 762.124, versus useful thresholds 71.612 and 156.875.

## Correct extraction from short independent vectors

Let F be a rank-k lattice with an integer linear functional ell and
v3(ell(F))=nu. Suppose k independent b_i in F have W(b_i)<=L.
There exists a in F with v3(ell(a))=nu and

    W(a)<=max(1,k/2)L.                            (TK4)

If some b_i already has exact order nu, take it. Otherwise take any a of
order nu and reduce its real coordinates in the b_i basis to [-1/2,1/2]
by subtracting integer combinations. All subtracted vectors have ell
divisible by 3^(nu+1); the reduced vector keeps exact order nu and has the
displayed norm. No claim that the b_i form an integral basis is needed.

If nu<G, the original raw A column is divisible by 3^G and the selected
B has exact order nu. Dividing the entire content gives 3|A, 3 not|B,
so the evaluated value at every ordinary integer is nonzero. Its gain is
at least

    E-alpha(H+16-nu)-log2 W(a).                    (TK5)

The sufficient last-minimum estimate is therefore

    log2 lambda_k(F_S;W)+log2 max(1,k/2)
       <= E-alpha(H+16-nu_S)-omega(r),
    omega(r)->infinity.                          (TK6)

The conversion from well-roundedness to a unit vector
needs this rank factor. A statement with an arbitrary omega(r)->infinity
before paying log k is not enough by that argument. A positive quadratic
margin would readily absorb it, but that margin is still unproved.

The ternary-content formula is proved. TK6, or the weaker direct
price of one vector of order below G, remains open. No asymptotic
well-roundedness or useful-vector estimate is inferred from these proofs.
