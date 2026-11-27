---
name: theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_proof
desc: "Fixed rational recipes in the two window parameters have negative quadratic primitive margins. Proof and scope."
tags: []
sources: []
created: '2026-10-28T00:40:00Z'
updated: '2026-10-28T00:40:00Z'
---

# theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_proof

***

Author derivation, conditional only on the standard rational finite-place
Subspace Theorem also used in [[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680]]. No new verification tier is
claimed. This concerns the one growing-depth proportional-gap tape.

## 1. The stronger structure in the boundary matrix

Fix integers h>=2 and odd a>=3, eta in {1,-1}, and let m tend to
infinity through m>=4h+4. Put N=2h and retain F=Q(t), t^20=2, r=t^26/a,
z0=t^295/a^11, z1=t^275/a^10, b=(a/2)^10. Let

    E={0,3,8,11,15,16},
    pi(f)=f_0+f_3+2(f_8+f_11+f_15+f_16),
    Theta_l(z)=sum_(k=0..l) r^[k(k-1)/2]z^k.

The five descent equations are pi(A_U t^e)=pi(A_U)pi(t^e),
e in E except zero. Define

    X_m=eta/a^10 (Theta_m(z0)-b Theta_m(z1)+b),
    a_ij=h_i x^(i-N)r^[-(i+j)(i+j+1)/2],
    C_j=eta/a^10 sum_i a_ij
                    [Theta_(m-i-j)(z0)-b Theta_(m-i-j)(z1)+b],

where h_i and x are specified next. Let

    H_0(v)=product_(s=0,1;k=1..h)(v-r^-k/z_s)=sum h_i v^i.

For the moving window use x=r^m and y=(a/2)^m. Then

    H_(h,m),i=h_i x^(i-N),
    A_j=sum_i h_i r^[-(i+j)(i+j+1)/2] x^(i-N).             (1)

Let X_m be the field source through theta index m, including its +b,
and let R_j=A_j X_m-C_j. With W_m=r^[m(m-1)/2]z0^m,

    R_j/W_m = eta/a^10 sum_(i;0<=delta<i+j)
      h_i r^[-(i+j)(i+j+1)/2+delta(delta+1)/2]
      x^(i-N-delta) [z0^-delta-b y z1^-delta].             (2)

This is a finite Laurent polynomial in x,y, linear in y. Termwise its
x exponents lie in [-N-j+1,0]; those of A_j lie in [-N,0].
The identities follow by putting k=m-delta in the exact boundary sum.
`evidence/util/fixed_window_models.py` checks both field identities, before projection,
at h=2,m=12,22 for (a,eta)=(3,1),(3,-1),(5,1). The boundary ranges
before collecting terms are [-3,0],[-4,0],[-5,0], respectively.

There is an additional exact cancellation. For 0<=t<min(j,h), the
coefficient of x^(-N-j+1+t), separately in each source, is a nonzero
monomial factor times H_0(r^(-t-1)/z_s), hence zero. Thus the actual
range is contained in [-N-j+1+min(j,h),0]. At h>=2 all three rows
have range contained in [-N+1,0]; the h=2 tests, collecting each
field coefficient before evaluation, give exactly [-3,0] in every
row. The fixed-degree obstruction below holds even with this sharper
boundary degree. No ordinary quotient estimate follows from it alone.

Write m=10n+s, 0<=s<10, and

    X=(2^13/a^10)^n, Y=(a^10/2^10)^n,
    x=r^s X, y=(a/2)^s Y,
    W_m=gamma_m t^sigma_s,
    gamma_m=2^floor((13m^2+282m)/20)/a^[m(m+21)/2],
    sigma_s=(13s^2+282s) mod20.

The sigma index really has period ten. The six rows pi(A_U t^e),
e in E, and the normalized last row pi(R_U)/gamma_m are therefore
matrices of FIXED Laurent polynomials over Q in X,Y, with only the
last row linear in Y. Clearing X powers gives a fixed polynomial
matrix for each phase. It supplies the short null vectors proved in
[[theory/g1_tower/L3685_proportional_gap_fixed_window_lift/_index|L3685]], but it does not by itself supply short nonzero output rows.

## 2. A precise class of proposed closed formulas

For each fixed phase s, suppose the three field inputs u_j are fixed
rational functions in x,y with coefficients in F, evaluated at the
above parameters. The functions and their degrees do not change with n.
Common scalar multiples of the inputs are immaterial, since the output
is made primitive. A finite list of such formulas is also allowed.

Assume the five descent equations hold on a cofinal set of n. They then
hold as rational-function identities: after clearing denominators,
distinct monomials in X,Y give distinct positive exponential bases,
by multiplicative independence of a and 2. A nonzero sum of finitely
many such bases has an eventually dominant term, so cannot vanish
cofinally. The same observation handles denominator exceptions and
zeros of the leading output P=pi(A_U).

This class includes fixed pivot/cofactor formulas constructed from the
polynomial matrix in section 1, and the inputs u_j=A_j^-1 in one slot.
It DOES NOT include growing degrees, arbitrary n-dependent rational
coefficients, the accumulated source connection, or the Gauss-selected
inputs from the quotient reduction. The latter have no asserted formula of this kind.

## 3. Elementary consequence of the Subspace Theorem

If B>=2 is an integer, p does not divide B, and f is a fixed nonzero
polynomial in Q[Z], then

    v_p(f(B^n))=o(n),                                      (3)

apart from the finitely many zeros. The same holds for a nonzero
rational function. Here is the complete reduction to the external
Subspace Theorem, rather than an assumption about generic residues.

Take the vector (1,B^n,...,B^(dn)), d=deg f. At every place dividing B
and at infinity use the coordinate forms. At p replace one coordinate
whose coefficient in f is nonzero by f, retaining the other coordinates.
The forms are independent at each place. The product of the unnormalized
absolute values of all these forms is |f(B^n)|_p, because the coordinate
products at infinity and primes dividing B cancel exactly. The height
is B^(dn), and the vector is primitive. Thus v_p(f(B^n))>=epsilon*n
infinitely often satisfies the Subspace Theorem inequality for a fixed
positive exponent. Its conclusion puts infinitely many such vectors in
one proper rational subspace. That is f_1(B^n)=0 for a fixed nonzero
polynomial f_1, impossible. Fixed denominators contribute O(1).
The case d=0 is immediate. This proves (3).

We use (3) with B=8 and p dividing a, and with B=a^10 and p=2.
This does not invoke an unproved moving-polynomial version: each
polynomial selected below is fixed before n tends to infinity.

## 4. Reverse expansion: the primitive leading coefficient stays large

Put Z=(a^10/2^13)^n and T=8^n, so X=Z^-1 and Y=ZT.
The reverse finite source, divided by gamma_m, is

    pi(X_m)/gamma_m
      = F_s,<=m(Z)-T Z G_s,<=m(Z)+eta/(2^10 gamma_m),     (4)

where the two formal series have coefficients

    f_(s,k)=eta/a^10 pi(t^sigma_s r^[k(k+1)/2-sk] z0^-k),
    g_(s,k)=eta/a^10 b(a/2)^s
                pi(t^sigma_s r^[k(k+1)/2-sk] z1^-k).

The series in (4) are FORMAL asymptotic expansions at primes dividing
a. Their infinite sums do not converge there. Only their finite
truncations and valuations are used.

F_s is not rational over Q(Z). For k a multiple of ten its projection
is nonzero, and at every p|a its coefficient has valuation

    -v_p(a) k^2/2+O(k).

A rational series satisfies a fixed coefficient recurrence; clearing
its fixed coefficients bounds denominator orders by O(k). This is a
contradiction. Hence F_s(Z)-TZG_s(Z) is not rational over Q(Z,T): if
it were, its coefficient of T^0 would be a rational function of Z.

On descent, pi(C_U)=P*pi(X_m)-pi(R_U), where P=pi(A_U).
By (2), pi(R_U)/gamma_m is rational in Z,T. For P not identically zero,
the formal expression

    P [F_s(Z)-TZG_s(Z)] - pi(R_U)/gamma_m                (5)

is nonzero. Clear the fixed rational-function denominators. Let ell
be the first Z exponent in its Laurent expansion, with nonzero fixed
coefficient polynomial f(T). Formula (3) gives v_p(f(8^n))=o(n).
The next fixed Z powers cost an extra 10n*v_p(a) each.

There is no uncontrolled infinite-tail substitution here. In the actual
finite sums the delta-th terms have valuation at least

    v_p(a)[(m-s)delta-delta^2/2]-O(delta+1).

After multiplication by a fixed Laurent polynomial the offsets are
bounded. For delta between any sufficiently large fixed cutoff and
m+O(1), the displayed bound exceeds the first exponent's linear
valuation for large m. Near the lower cutoff this follows from the
linear coefficient in m; near m it is quadratic and positive. The
extra eta/(2^10 gamma_m) in (4) also has positive quadratic valuation.
Thus the first nonzero mode in (5) survives in the finite expression.
Cleared rational-function denominators have valuation O(m), by the
same first-mode argument. Consequently

    v_p(pi(C_U)/P)=-v_p(a)m^2/2+O(m)  for each p|a.       (6)

If Q_m=c1 x-c0 is the primitive integer output, (6) implies

    log2(|c1|+|c0|) >= (log2 a)m^2/2-O(m).              (7)

This conclusion pays the FULL coefficient gcd. At a prime dividing a,
the primitive constant is a unit and the leading coefficient has the
order forced by (6); no assumption about other prime content is needed.

## 5. Forward expansion: actual dyadic value has the old quadratic rate

For the forward remainder put U=2^n and V=a^(10n). Then

    x=r^s U^13/V,   y=(a/2)^s V/U^10.

After dividing by gamma_m, pi(X-X_m) is the projected series

    eta/a^10 pi(t^sigma_s [sum_(delta>=1)
          r^[delta(delta-1)/2] z0^delta x^delta -
          b y sum_(delta>=1)
          r^[delta(delta-1)/2] z1^delta x^delta]).         (8)

This series converges dyadically. It is not rational in U,V. If it
were, specialize V to a nonzero rational away from the finitely many
denominator exceptions. The first summands have U exponents 13delta;
the second have exponents 13delta-10. These residue classes are
disjoint. Along delta divisible by ten the first coefficients are
nonzero and have p|a denominator order quadratic in delta. No rational
function of U can have those coefficients. Specialization contributes
only linear denominator order, so cannot repair the contradiction.

Since P is nonzero and the boundary contribution is rational, the
normalized exact value

    [P*rho-pi(C_U)]/gamma_m

is a nonzero Laurent series in U with rational-function coefficients
in V. Clear the fixed denominator and take its first nonzero mode.
By (3) its coefficient at V=a^(10n) has two-order o(n). Subsequent
modes cost at least one extra n in two-order. Their theta coefficients
have positive quadratic two-orders; after a fixed Laurent multiplier
they are bounded below uniformly, so the first mode survives. Thus

    v2(P*rho-pi(C_U))=v2(gamma_m)+O(m).

Moreover all raw A_j and C_j have two-denominators of order O_h(m)
at fixed h: the growing theta coefficients have nonnegative two-orders,
while H and the fixed coefficient transform cost only O_h(m). A fixed
rational input also costs O(m). Hence the primitive c1 has two-order
O(m); removing two-content cannot conceal a quadratic loss or gain.
It follows that the ACTUAL nonzero primitive value satisfies

    v2(Q_m(rho))=(13/20)m^2+O(m).                       (9)

Combining (7),(9),

    v2(Q_m(rho))-log2||Q_m||_1
       <= [13/20-(log2 a)/2]m^2+O(m).                  (10)

The coefficient is -0.142481... for a=3 and -0.510964... for a=5.
Thus every nonzero-leading family in section 2 has eventually NEGATIVE
quadratic primitive margin. If P=0 identically, every nonzero output
is a constant and its primitive form is +/-1, which supplies no margin.
Zero output families supply no certificate.

This is an author proof relative to the explicitly named standard
Subspace Theorem. It rules out a finite rational-function recipe of
fixed degree for the complementary quotient rows. It is NOT an
obstruction to arbitrary source inputs, growing-degree formulas, a
reduced lattice basis, or the desired cofinal output-size bound.

## 6. Counterexample search and consequence

The exact test uses each j=0,1,2 with u_j=A_j^-1 and the other slots
zero, so the full A equals one and all five descent equations hold.
The primitive rational output pi(C_j/A_j) is reconstructed without
LLL, then independently evaluated at the original dyadic bank.
For j=0 the results (m,value,height,margin,leading three-order) are

    (12,331,2926,-2595,126),
    (24,812,4914,-4102,420),
    (48,2347,9574,-7227,1440),
    (80,5553,17207,-11654,3696).

All twelve j,m combinations have negative roots and negative margins.
These finite values test the formulas; they do not prove (10).
The proof uses both asymptotic expansions, (3), and fixed degree.

The tested fixed-degree quotient construction in L3685 is still live:
its Gauss-selected coefficients are not fixed rational functions of
x,y. What is now excluded is replacing that reduction by a bounded
rational expression in the short boundary matrix's parameters.
Any such proposed formula must evade the hypotheses above or it cannot
deliver the win. A growing-degree reverse Padé construction is tested
separately in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|the reverse Padé construction]]; its complete coefficient height remains
the precise new open input.

Eta only changes constant signs. All asymptotic statements assume this
growing tape; the constant-depth 3x-1 and 5x+1 cycles are not in their
domain. A realizing orbit would still require the SAME positive integer
M=rho at every prefix. Neither the real value nor any moving finite
realizer has been substituted for M.
