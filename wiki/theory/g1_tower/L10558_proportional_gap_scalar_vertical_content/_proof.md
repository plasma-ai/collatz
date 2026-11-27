---
name: theory/g1_tower/L10558_proportional_gap_scalar_vertical_content/_proof
desc: "Paid cyclic jets and scalar determinant content bound the full vertical ideal at every prime."
tags: []
sources: []
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T02:00:00Z
---

# theory/g1_tower/L10558_proportional_gap_scalar_vertical_content/_proof

[[theory/g1_tower/L10558_proportional_gap_scalar_vertical_content/_index|Claim and standing]]

***

The definitions, safe normalization, original metric and constants are those of
[[theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_index|L10557]]. In particular $\nu=111761/9000$,
$x=(187/25)\alpha$, $\epsilon=(\alpha-13/10)8597/900$,
$\kappa=32/25$, $b=\nu-x$, and $\alpha=\log_2a$.
The conclusion uses the actual full integer source image at every prime.

Write r=h-floor(h/6), n0=r, n1=r-1, alpha=log2(a), a in {3,5}.
The symbols x, nu, epsilon, b, kappa, H, g_h and s_h have the meanings
in L10557: H has HNF (g_h,b_h),(0,s_h), and its metric is
the quotient of the ORIGINAL weighted real-input norm. In particular
METRIC2 of L10557 applies. The proof below improves the integer index part;
it does not replace that metric by a coefficient-space norm.

The additional fixed-base gcd application is the single fixed pair
(a^10,2). It uses the same general theorem and author reconstruction
relative to the rational finite-place Subspace Theorem retained in
L3680. This is an explicit additional application, not an unstated
shifted-base theorem. L10542/L10546/L3699 keep their existing premises.

## 1. Exact counterexamples to pure dyadic saturation

The guess that s_h is a pure power of two is FALSE. Exact full safe-source
HNF calculations give, at a=3,

    h=18: g=3^696,       s=2^5112 (3^10-2^13),
    h=30: g=475*3^1666,  s=2^13151 * (35/19) * (3^10-2^13)(3^20-2^26).

Here 3^10-2^13=50857 and the odd factor in the second line is the integer
320368703025385. At a=5,h=6, s=3*2^815. The sum of the individually
descended window images already has the same vertical step as the complete
image in these tests. This last observation is finite, not a general
decomposition theorem. At a3,h12 several individual windows have odd
vertical factors even though their combined vertical step is 2^2563.

L3673 had already identified regularized cyclic odd-place congruences for
the equal-window construction. The following argument transfers that
mechanism to the actual asymmetric sources, pays its resonant denominators,
and combines it with a upper bound on scalar determinant content.
The cyclic mechanism itself is not a new independent irrationality principle.

## 2. A paid cyclic-jet congruence for every actual source

Fix j>=1, ell=10j, and E>=1 with ell E<=n1. Put

    f_j=a^(10j)-2^(13j),   u=q^ell-1=-f_j/a^(10j),
    k_s=q^[ell(ell-1)/2] z_s^ell in Q,
    P_(s,v)=q^[v(v-1)/2] z_s^v, 0<=v<ell,
    R_(ell,v,e)(k)=sum_(n>=0) binom(ell*n*(n-1)/2+v*n,e) k^n.

The last line denotes its rational generating function, not a series
evaluated outside its convergence disk. If Delta denotes forward difference,

    R_(ell,v,e)(k)=sum_(i=0..2e)
       Delta^i[binom(ell*n*(n-1)/2+v*n,e)]_(n=0)
       k^i/(1-k)^(i+1).

All Newton coefficients are integers. Define the finite field element

    Theta_(s,E)=sum_(v=0..ell-1) P_(s,v)
                       sum_(e=0..E-1) u^e R_(ell,v,e)(k_s),
    X_(j,E)=eta/a^10 [Theta_(0,E)-beta^10 Theta_(1,E)+beta^10],
    rho_(j,E)=pi(X_(j,E)).

These are rational functions in the actual algebraic parameters. They are
not identified with the ordinary or dyadic bank. The exponents of t in each
P_(s,v) lie in E_support={0,3,8,11,15,16}; k_s and u are rational. Thus
X_(j,E) lies in the same six-dimensional field subspace that K5 descends.

For completeness, the coefficient identity is

    q^binom(ell*n+v,2) z_s^(ell*n+v)
      =P_(s,v) k_s^n (1+u)^[ell*n*(n-1)/2+v*n].

Truncating the last binomial expansion proves coefficientwise congruence
modulo u^E. Among every actual source's consecutive roots, at least E
match any given coefficient index modulo ell. Therefore each omitted
coefficient of T(H_delta)(z)Theta(z_s z) is divisible by u^E.
This uses the actual n_s>=ell E and m_s>=deg H_delta, not a homogeneous
moment recurrence beyond its valid boundary.

Clear the denominator (1-k_s z^ell)^(2E-1) before evaluating z=1.
This turns the coefficientwise identity into a polynomial identity, so
there is no invalid evaluation of an infinite formal tail. If d_j is the
absolute product of the reduced numerators of 1-k_0 and 1-k_1, it follows
in O[1/(2a)] that

    d_j^(2E-1) [C-A X_(j,E)] is divisible by f_j^E.

For descended scalar outputs this gives the SAME actual source congruence

    d_j^(2E-1) [c0-rho_(j,E)c1] in f_j^E Z[1/(2a)].       (CJ)

In particular f_j^E divides d_j^(2E-1) s_h. This statement retains bad
denominator primes; it does not invert them in the actual image.

Modulo f_j, k_0 and k_1 reduce respectively to 2^(11j)/a^(5j) and
2^(14j)/a^(5j). Consequently

    gcd(f_j,d_j)=gcd(f_j,(a^(5j)-2^(11j))(a^(5j)-2^(14j))).

The two gcd factors on the right divide, respectively,

    gcd(a^(90j)-1,2^(9j)-1),
    gcd(a^(150j)-1,2^(15j)-1).                         (BAD)

For example, the first two defining congruences imply 2^(9j)=1 and then
a^(90j)=1 at their common valuation. The second case similarly gives
2^(15j)=a^(150j)=1. All divisions used here are by 2a units.
The fixed-base theorem with (a^10,2) makes each logarithmic gcd o(j).

Put N=floor(n1/10), E_j=floor(N/j), and

    D_N=lcm_(1<=j<=N) f_j^E_j,
    G_N=product_(1<=j<=N) gcd(f_j,d_j)^E_j.

Valuation by valuation, (CJ) implies D_N divides s_h G_N^2. Also

    D_N divides product_(j=1..N) f_j,
    product_(j=1..N) f_j divides D_N N!.

For the second assertion take the residue order L of 2^13/a^10 at an
odd prime p: the product's valuation is floor(N/L)v_p(f_L) plus
v_p(floor(N/L)!), whereas D_N supplies at least the first term.
There are no factors at 2 or a. Thus

    log2 D_N=5 alpha N^2+O(N log N),  log2 G_N=o(N^2).

Together with the dyadic precision, this proves the cyclic lower bound

    log2 s_h >= [nu+(5/144)alpha]h^2-o(h^2).           (S-LOW-CYC)

This is a lower divisibility. It is not an upper index estimate or common
content of c1 and c0.

## 3. The determinant-content upper bound

Let N_* be the common three-moment source module of L3699, with determinant
J_*. Its actual residual module has away-2a integer index R_h satisfying
log R_h=o(h^2), with all the qualifications of L3699's residual_index proof.
That same proof gives R_h N_* subset N locally away from 2a.

Away from 2a, J_* is a unit monomial times

    J=Pi_r Pi_(r-1) product_(k=1-r..r)(1-beta q^k),
    Pi_n=product_(i=1..n)(a^i-t^(26i)).

The adjugate identity gives J_* O^3 subset N_*. Hence the vertical scalar
image contains R_h pi(J_* O), locally away from 2a: take A=0, B1=0 and
B0=a^10 R_h J_* w. Let c(J) denote the rational coefficient content of J,
ignoring its 2a denominator. The fixed matrix

    P_ij=pi(t^(i+j)), 0<=i,j<20,
    det(P)=-14683144192,

shows that the gcd of pi(J_* O) divides det(P)c(J). Therefore

    v_p(s_h)<=v_p(R_h)+v_p(det P)+v_p(c(J)), p not dividing 2a. (SC)

Only membership and an integer index are used in (SC). No small integral
preimage, inverse norm, or full field-line saturation is being asserted.

### Local comparison, including prime powers

Take p not dividing 10a and work in a splitting unramified extension.
Write c=q^10=2^13/a^10, L=ord_p(c), e=v_p(c^L-1), and B=floor(2r/L).
The ten conjugate q values are q0*zeta^i. There is one of residue order
10L. Furthermore the subset with order at least 5L distinguishes every
character k not divisible by 10: for any such k at least one of these
roots has 1-beta q^k a unit. To verify this directly, take q0 primitive
of order 10L. The exponents of the ten roots are 1+Li. Those of order
at least 5L are exactly the ones not divisible by 5. Their index
differences generate Z/10Z, so their k-th powers cannot all be equal
unless 10 divides k.

At a root of order 10L the two pure strings have exactly the valuation of

    P_(floor(r/10)) P_(floor((r-1)/10)),
    P_n=product_(j=1..n)(a^(10j)-2^(13j)).

At any of the selected roots of order at least 5L, their additional
valuation is at most 2B e+2v_p((2r)!). This follows from ordinary odd-prime
LTE and floor counts; the selected orders are 5L or 10L.

Remove the rational mixed factors whose k is divisible by 10. Their
numerator product is

    M_r=(a-2)
        product_(j=1..floor(r/10))(a^(10j-1)-2^(13j-1))
        product_(j=1..floor((r-1)/10))(a^(10j+1)-2^(13j+1)).

For the remaining k put G_k=1-beta^10 c^k, and choose k* maximizing
s=v_p(G_k). Every v_p(1-beta q^k) is at most v_p(G_k).
For k!=k*, maximality gives

    v_p(G_k)<=v_p(1-c^(k-k*)).

If L>2r there is at most one nonunit G_k. Choose a root of order at
least 5L making its F_k a unit; both pure strings are then units too.
There is no nonrational contribution to c(J) at that prime.

If L<=2r, at most 2B of the G_k are nonunits. A primitive-order root
therefore gives the pure baseline plus at most 2B s. Alternatively,
choose a root of order at least 5L making F_(k*) a unit. Summing the
remaining pure-power differences and paying the change in the pure strings
gives the pure baseline plus at most 4B e+4v_p((2r)!). Comparing these
TWO choices, rather than assuming one root has both properties, yields

    v_p(c(J)) <= v_p(P_(floor(r/10)) P_(floor((r-1)/10)) M_r)
                 +4B min(e,s)+4v_p((2r)!).             (LOCAL-CONTENT)

This handles the largest collision without dropping its prime powers.
For u=min(e,s), c^L=1 and beta^10 c^k*=1 modulo valuation u imply
beta^(10L)=1. Since beta^10 c=8, it follows that

    u<=v_p gcd(a^(30L)-1,2^(3L)-1).

Thus, away from 2a5, c(J) divides

$$
P_{\lfloor r/10\rfloor}P_{\lfloor(r-1)/10\rfloor}M_r\,((2r)!)^4
\left(\prod_{L=1}^{2r}\gcd(a^{30L}-1,2^{3L}-1)^{\lfloor2r/L\rfloor}\right)^4.
\tag{CONTENT-UPPER}
$$

The fixed-base theorem for (a^10,2) makes the last logarithm o(h^2).
The factorial costs O(h log h). At a=3 the omitted fixed prime 5 costs
O(h): the norm factorization of J, split into its finitely many exponent
residue classes, is a union of rational geometric binomial sequences.
Choose the largest valuation in each class; the remaining sum is O(h)
by LTE, and the one maximum is O(h) by its nonzero numerator height.
This is the fixed-prime argument already used in L3699, and does not
treat O at 5 as maximal. At a=5 that prime is inverted here.

Each P_n has logarithm 5 alpha n^2+O(n), and the two sides of M_r have
combined logarithm alpha r^2/10+O(r). Hence

    log2 c(J)_(away 2a)<=alpha r^2/5+o(h^2).

### The two remaining places

At 2, L10546 gives T subset (2^n_h O)^2 with dyadic index exponent
40n_h+O(h). After dividing by 2^n_h its elementary-divisor exponents
are nonnegative and sum to O(h). Thus T contains 2^[n_h+O(h)] O^2
locally. Taking B1=0 and B0=a^10 times a rational scalar proves
v2(s_h)<=n_h+O(h). The common precision proves the reverse leading rate.

At a, the central actual window delta=0 gives v_a(s_h)=0. Here is the
local argument, so this place is not discarded. Put L0=m-2h and
K0=L0(L0+21)/2+10. A'=a^-K0 A is an O tensor Z_a unit: in A its
highest transform term is uniquely smallest at a. In C there are two
smallest terms, the top transform term and the next term using the first
source-1 root. Their ratio is -q^-1 z0/z1=-t^-6. All other terms have
strictly larger a-valuation. Therefore

    C/A' == eta*t^[13L0^2+282L0]*(1-t^-6) modulo a.

The first monomial has exponent in E_support; the second has exponent
outside E_support for every residue class of L0 modulo 10. The fixed
pairing matrix P is invertible modulo both 3 and 5. Hence on the
14-dimensional space W={w:pi(w t^e)=0 for all e in E_support}, the
functional pi(w C/A') is nonzero modulo a. Lift a suitable w and use
the local source multiplier A'^-1 w. It gives A=a^K0 w in W and a unit
vertical output. Localization commutes with the exact integer descent
kernel, so this proves that the actual integer vertical ideal is an a-unit.
It does not treat an a-adic multiplier as a global integer input.

Combining these places with (SC), R_h=o(h^2), and r=(5/6)h+O(1), proves

    log2 s_h <= [nu+(5/36)alpha]h^2+o(h^2).          (S-UPPER-CONTENT)

## 4. Consequence in the original scalar quotient metric

Combining the proved g_h rate, METRIC2, S-LOW-CYC and S-UPPER-CONTENT gives

    -(2947/720)alpha h^2-o(h^2) <= log2 covol(H)
                                <=-(359/90)alpha h^2+o(h^2). (COV2-CONTENT)

The mean interval at a3 is [-3.243669785,-3.161119654] per h^2. The upper mean
uses an actual-source scalar content bound, not a fitted finite coefficient.

It is therefore sufficient for the fixed-tape win to prove cofinally

    log2 lambda2(H)-0.5 log2 covol(H)<= (37/10)h^2+o(h^2). (SHAPE-3.7)

Indeed b+(359/180)log2(3)=3.723489037... . The elementary inequality
3^41<2^65 gives a rigorous slack greater than 2617/123000 over 37/10.
SHAPE-3.7 remains OPEN. This allows a larger shape excess than SHAPE2 in L10557, but no useful upper bound on the actual last minimum is proved.

The upper vertical rate gives the following RECTANGLE condition:
any short pencil covector has, for some integers u and nonzero j,

    |j| <=2^[(epsilon+(5/36)alpha+delta)h^2+o(h^2)],
    |u-j theta_h| <=2^[(kappa alpha-nu+delta)h^2+o(h^2)].

The actual b_h phase still has to be used. Geometry alone still fails:
take g=a^K0, s=2^K D_N and b_h=M g in the abstract integer-root model.
It obeys the stated volume interval but has the same short root dual. This
model need not obey the actual affine cyclic residues (CJ); those residues
are arithmetic input still available to an eventual phase argument.

At a5 the lower mean is -4.751890344 per h^2, above the required
b=-4.950133261. The raw two-independent-vector criterion is cofinally
impossible, with gap 0.198242916. The strict sign does not rely on rounding:
5^10>2^23 gives b+(2947/1440)log2(5)<-1139/14400.
This says nothing about other
constructions or actual 5x+1 orbits. Eta changes negate C and the cyclic
roots, leaving all indices and norms unchanged. The a5 bank chart
2^d M=eta modulo 3 and the bounded-depth control cycles retain their
previous scope.
