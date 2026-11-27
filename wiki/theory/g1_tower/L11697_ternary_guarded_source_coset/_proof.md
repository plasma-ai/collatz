---
name: theory/g1_tower/L11697_ternary_guarded_source_coset/_proof
desc: |
  Binary interpolation, a ternary unit column and full primitive division give the guarded coset.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11697_ternary_guarded_source_coset/_proof

***

All statements here concern the nonlinear unit-gap grammar of
[[theory/g1_tower/L11696_modular_source_image/_proof|the coefficient construction]], not arbitrary H1 carries. Let d=16, m=3r, n=2r,
L=m+n+1, q=2/3, z=2^(d+2)/3^(d+1), and retain

    c_i=i(i-1)/2+B_i,   B_i=sum_(j<=i) floor(sqrt j),
    f_i=q^c_i,
    E=m(m+1)/2+mn+(d+2)L,
    q_j=2^(mj)a_j/3^[j(m+n-j)].

Lambda is the full coefficient lattice satisfying (M1) in that construction. For a in Lambda,
write Q=sum q_j X^j and P=[QF]_(<=m). No evaluated source congruence is
substituted for those coefficient conditions.

## 1. The unit-head coset exists at every order

The exact cancellation matrix with rows k=m+i (1<=i<=n) and columns
j=1,...,n has binary entry valuation mj+c_(m+i-j). Strict convexity of c
makes the diagonal the unique least-valuation permutation. Indeed swapping
an inversion strictly reduces the sum of c-values; c_(t+1)-c_t=t+floor
sqrt(t+1) is strictly increasing. Odd ternary denominators do not affect
this argument. The determinant therefore has exact binary valuation

    m n(n+1)/2+n c_m.

Replacing column j by column 0 and ordering the columns increasingly
changes that valuation by

    j[c_(m+1)-c_m-m]=j floor(sqrt(m+1)) >= 0.

Cramer's rule gives an exact rational solution with a0=1 and

    v2(a_j)=j floor(sqrt(m+1)).

This argument does not ignore its outside odd denominators. It uses them
only as invertible 2-adic units: replace each rational a_j by an ordinary
integer congruent modulo 2^E. The resulting integer vector lies in Lambda
and has head one. Coefficients beyond k=m+n require no constraint by M2.
No small ordinary size is claimed for these representatives.

The determinant argument proves existence at every order. It gives no
bound on the ordinary size of the integer representatives.

## 2. Exact ternary contact and the integer nonroot

Set h_j=j(m+n-j) and define the *actual* common clearing exponent

    H=max_(0<=j<=n) [h_j+c_(m-j)+(d+1)m],
    H_Q=n(m+d+1)-d,
    G=H-H_Q.

The jth column of P(z) has exactly the displayed ternary denominator:
its last term has strictly larger denominator than its preceding terms.
The largest denominator of 3^d Q(z) is exactly 3^H_Q. In particular G>0,
as the j=n column gives

    G >= c_(m-n)+(d+1)(m-n)+d > 0.

Let ell(a)=3^H P(z), an integer linear functional. Its reduction modulo
3 is nonzero on some non-head coordinate. To see this, the j=1 denominator
exceeds the j=0 denominator by n-floor(sqrt m)>0, so a maximizing column
has j>=1 and is a ternary unit after clearing.

The lattice Lambda_0={a in Lambda:a0=0} contains 2^E e_j for each j>=1.
Thus ell(Lambda_0) maps onto Z/(3^G): a non-head unit column multiplied by
2^E is still a unit. Combining this with section 1 proves that the affine
coset

    Xi_r={a in Lambda:a0=1,
          ell(a)=3^(G-1) modulo 3^G}                    (C1)

is nonempty for every r. This is an ordinary integer construction by CRT;
no orbit source enters the selection of Xi_r.

For any member, define the completely cleared original pair

    Araw=3^(H+d)Q(z),  Braw=3^H P(z),  g=gcd(Araw,Braw).

Then v3(Araw)>=G and v3(Braw)=G-1. The head is one, so Araw is odd and
v2(g)=0. After removing the *entire* content, including any outside prime,

    A=Araw/g, B=Braw/g satisfy 3|A and 3 not dividing B. (C2)

Consequently Au+B is nonzero for every ordinary integer u. This is literal
ternary integrality; it need not hold for a rational with denominator
3. It is stronger than a sign test at a positive source, but does not
misidentify the source-zero form (1,-7) as nonzero.

## 3. The full original price

Let W(a)=sum |q_j|z^j. Both original residuals from M6 are retained. The
endpoint has order at least K_L>=E; the coefficientwise carry residual
has order at least E. There is no binary content loss, so

    v2(Au0+B)>=E                                        (C3)

for every ordinary source realizing the complete L-row prefix, including
its endpoint. All odd denominators have been cleared before primitive
division. Since f_i<=1 and z<1/4,

    max(|A|,|B|) <= 3^(H+d-(G-1)) W
                 = 3^[n(m+d+1)+1] W.                  (C4)

The forced ternary content is refunded exactly; further common factors can
only improve this bound. Equations C2--C4 give an original-source gain

    T_r-log2 W,  T_r=E-alpha[n(m+d+1)+1].                (C5)

At m=3r,n=2r,

    T_r=(21/2-6alpha)r^2+O_d(r),
    21/2-6alpha=0.990224995... >0.

An unbounded cofinal gain would contradict one fixed positive integer u0,
since 0<|Au0+B|<=max(|A|,|B|)(u0+1). Existence of Xi_r alone does not
supply its price. The M4 weighted-box vector need not lie in Xi_r.


## Scope

Both original residuals, all coefficient denominators and the entire
primitive content are retained. All original columns are used from the
same bank u_0; there is no unpaid incoming connector or restart.

The source-zero primitive form (1,-7) fails this guard and remains zero
at seven. The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms|control discussion]] also retains
the negative-toll cycle and the multiplier-five native chart. These
identities concern the specified positive ternary grammar. They do not
assert an auxiliary construction for every H1 carry sequence.
