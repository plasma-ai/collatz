---
name: theory/g1_tower/L3692_proportional_gap_hp_cofactor_normal_form/_proof
desc: "Neighboring type-I cofactors are the type-II node products; their field value and complete coordinate height do not guarantee projected escape. Proof and scope."
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T04:05:30Z
---

# theory/g1_tower/L3692_proportional_gap_hp_cofactor_normal_form/_proof

***

All statements have author standing, tier 0. The target remains the one tape
$d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. All other words and the full
L527 obligation remain open.

## Explicit type-I / type-II duality

Work over a characteristic-zero field with r,w_0,w_1 nonzero, and require all
nodes w_s r^(-j) used below to be distinct. This holds for the actual field
points: w_1/w_0=a/2 cannot be a power of r=t^26/a, t^20=2. The a-adic order
would force exponent -1, while r(a/2)=t^6 is not 1. It also holds for the
rational model r=2^13/a^10, w_0=1,w_1=8.

Write f_s(z)=sum_(k>=0) r^(k(k-1)/2) w_s^k z^k. Fix nonnegative n_0,n_1,n_2,
with n_0>=max(n_1,n_2). Put

    L=n_1+n_2+2, N=n_0+L,
    x_(s,j)=w_s r^(-j), 0<=j<=n_s,
    P(v)=product_(s,j)(v-x_(s,j)).

The type-I polynomials of degree vector (n_0,n_1,n_2) have the explicit
normalization

    a_(s,j) = w_s^j r^(-j(j+1)/2) /
              [x_(s,j)^(n_0+1) P'(x_(s,j))],
    A_(s+1)(z)=sum_j a_(s,j) z^j,
    A_0(z)=-[A_1 f_0+A_2 f_1]_(<=n_0).

For k>n_0 the remainder coefficient divided by r^(k(k-1)/2) is
sum_x x^(k-n_0-1)/P'(x). The elementary Vandermonde identity makes this zero
for k<N and one for k=N. Thus

    R_A=A_0+A_1 f_0+A_2 f_1,
    [z^N]R_A=r^(N(N-1)/2) !=0.

This is an all-order identity, not an inference from the observed valuations.

Let B be the type-I neighbor with one degree increased by one. Take the
polynomial cross product

    Q=A_1 B_2-A_2 B_1,
    P_0=A_2 B_0-A_0 B_2,
    P_1=A_0 B_1-A_1 B_0.

Then Q f_s-P_s=O(z^N). The degree bounds and the exact node polynomial are:

| increased degree | deg Q | cutoff m_0 for P_0 | cutoff m_1 for P_1 |
| --- | ---: | ---: | ---: |
| n_0 | n_1+n_2 | n_0+n_2+1 | n_0+n_1+1 |
| n_1 | n_1+n_2+1 | n_0+n_2 | n_0+n_1+1 |
| n_2 | n_1+n_2+1 | n_0+n_2+1 | n_0+n_1 |

For H_Q(v)=sum_j [z^j]Q r^(j(j+1)/2) v^j, the coefficient identity is

    [z^k](Q f_s) = r^(k(k-1)/2) w_s^k H_Q(r^(-k)/w_s),
    k>=deg Q.

Therefore H_Q vanishes at every r^(-k)/w_s with m_s<k<N. The number of these
roots equals deg Q. The leading cross coefficient is nonzero: for the n_0
neighbor it contains the nonzero difference of the reciprocals of the two top
nodes; for either other neighbor only one top product occurs. Consequently

    H_Q(v)=scalar * product_(s=0,1; m_s<k<N)(v-r^(-k)/w_s).       (D)

The source numerators are exactly the indicated truncations. This proves the
factorization including the numerator cofactors, not merely the denominator.

For the bank combination xi=f_0(1)-beta f_1(1), the eliminated relation
is proportional to

    Q(1) xi - (P_0(1)-beta P_1(1)).

In the rational model the proportionality scalar is rational and disappears
from the primitive integer pair. At balanced source degrees n_1=n_2=h,
put m=n_0+h+1. The n_0-neighbor polynomial in (D) is exactly

    H(v)=product_(s=0,1; k=m+1..m+h)(v-r^(-k)/w_s),

the node-killer of [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]] and [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]] with U=1. Hence the successful unrounded
finite tests are not evidence for a different auxiliary family.

Over F, the scalar in (D) need not be rational. Dividing by it is a choice of
a different integral presentation; it is not justified merely by integer gcd
division. We can construct H directly, with the complete denominator below,
so no uncontrolled inverse is needed for that presentation. A claim about the
original cofactor-scaled integral lattice would require a separate analysis of
its scaling ideals and minima. No equivalence of those integral minima is
asserted here.

Test: `hp_duality.py` verifies 90 exact rational polynomial identities,
for all three neighbors, balanced and unbalanced small degrees, the a=3 and
5 models and an additional rational pair. It checks all vanished contact
coefficients and the first nonzero type-I coefficient. The same file checks
30 exact neighbor syzygies below. These finite tests support the algebraic
proof; they are not its universal warrant.

## Three neighboring forms and their exact syzygy

In the balanced notation above, let x_s=r^(-m)/w_s. After the normalization
(D), the three neighbors have node polynomials

    H, (v-x_0)H, (v-x_1)H.

All source truncations can use cutoff m: the apparently extra term for the
appropriate source vanishes by the additional root. The linearity of the
node-to-source transform gives the exact relation, for the whole triples and
hence for their bank remainders,

    E_1-E_2=(x_1-x_0) E_0.                                    (S)

The coefficient x_1-x_0 has O(m) logarithmic height at fixed a and fixed
source points. Its denominators can be cleared with O(m) logarithmic cost.
For m proportional to h this is a quadratic-height family with a linear-height
zero-remainder relation. Taking arbitrary field multiples gives many such
null input vectors. Higher fixed-degree U extensions also have the exact
order-three source relations of [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664]].

An estimate for the first input minimum alone cannot guarantee a small
useful output: the three basic neighbors have an explicitly small null
direction.
If cofactor scalars are retained to change this integral picture, their cost and
nonzero quotient must be analyzed; counting them as free extra directions is
not a proof. More generally, five descent equations and two rational output
coordinates leave a rational nullspace of dimension at least 20k-7. A first
minimum in the input kernel need not leave that nullspace. This is the same
obligation as the original output/minimum problem, not an escape from it.

## Field value and complete coordinate height

Now use the actual parameters

    F=Q(t), t^20=2, r=t^26/a,
    w_0=t^295/a^11, w_1=t^275/a^10, b=(a/2)^10,
    X=eta/a^10 (Theta(w_0)-b Theta(w_1)+b), rho=pi(X).

The theta series and pi are evaluated in the dyadic completion of F;
v2(t)=1/20. The coefficients of the finite approximants lie in F.
For the balanced H above, take h>=1, m>=2h, and put

    A(z)=sum_i H_i r^(-i(i+1)/2) z^i,
    B_s(z)=[A(z)Theta(w_s z)]_(<=m),
    A=A(1), C=eta/a^10(B_0(1)-bB_1(1)+bA), R=AX-C,
    k=m+h+1.

At the first omitted coefficient, the evaluation point r^(-k)/w_s has
strictly smaller dyadic valuation than every root of H. The closest separation
is 3/10. The monic term in H is uniquely least. Between the two source tails,
the w_1 term including b has smaller valuation, by k-2h+10>0. Subsequent
coefficients have strictly increasing valuation. Consequently

    20 v2(R) = 26(binomial(k,2)-2hk)+275(k-2h)-200.              (V)

This is exact and finite, before projection. It gives the exact value at this field
presentation. Projection can destroy its least term or the entire value.

The exact H constant term is

    H_0 = a^(2hm+h^2+22h) / t^(52hm+26h^2+596h).

Let

    d=ceil((52hm+26h^2+596h)/20),
    beta_0=2h(m+11)-m(m+21)/2-10,
    S=2^d a^(-beta_0).

All twenty coordinates of SA and SC are integers. The odd-prime orders in
[[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]] prove this even when beta_0>0, since

    alpha_0-beta_0 = (m-2h)^2/2 + (21/2)(m-2h)+10 >0,
    alpha_0=h(2h+1).

The following bound includes every coordinate and both coefficients:

    sum_e (|[t^e]SA|+|[t^e]SC|)
       <= 2^(h+2) a^(h^2+m(m+21)/2+10).                       (H)

To see it, use the positive-root norm ||sum c_e t^e||_t=sum |c_e|2^(e/20).
An i-fold omitted-root product has norm at most (w_1 r^(m+1))^i. After the
quadratic coefficient twist and m>=2h, the sum of coefficient norms of A is
at most |H_0|(1+w_1)^(2h). Here w_1<2^14/a^10<1/3 and
(4/3)^(2h)<2^h. Multiplying by S pays at most a factor two from the ceiling,
and the remaining a exponent is exactly h^2+m(m+21)/2+10. Both partial theta
series in C have norm at most 1/(1-2^14/a^10). The multiplying constant

    a^-10 [(1+b)/(1-2^14/a^10)+b]

is less than one for every odd a>=3, so the extra coefficient C costs at
most another factor two. This proves (H).

Writing m/h -> c>=2 and alpha=log2(a), the resulting field estimates are

    K_field/h^2 -> 13c^2/20+13c/10-13/20,
    log2(H_field)/h^2 <= alpha(c^2/2+1)+o(1),
    Delta_a(c)=(13/20-alpha/2)c^2+13c/10-13/20-alpha.

At a=3 the best difference in this estimate is 0.7303399438... at
c=4.5620037608... . At c=5 it reproduces the [[theory/g1_tower/L3665_proportional_gap_input_height/_index|positive quadratic field budget]]. This is an exact field-height estimate, not a new rational supplier.

The largest ratio of the displayed value coefficient to the displayed height
upper coefficient is

    13(1+sqrt(17))/(40 log2 3)=1.0505039252...,
    at c=(3+sqrt(17))/2.

This displayed estimate gives an asymptotic ratio about 1.05. It is **not** an upper bound on what better
primitive content or another sharper estimate could achieve. In particular,
the finite observed V/H ratios do not establish their limiting value.

`hp_field_rate.py` independently convolves the field approximations and
checks (V), coordinate integrality and the explicit bound (H), for h=1,2,4,8,12,
m=5h, for (a,eta)=(3,1),(3,-1),(5,1), and at the boundary m=2h for
h=1,2,4 in those three controls. At a=3, h=12, the primitive coordinate
norm has bit length 4096 and field valuation 84391/20, margin 123.55. At a=5
the same order has height 6000 and margin -1780.45. These are field coordinate
norms, not norms of rational polynomials in the bank.

## A least field term need not survive projection

The projection has weights 1,1,2,2,2,2 on E={0,3,8,11,15,16}. Directly,

    pi(t^2 t^e)=0 for every e in E.

Indeed (E+2) mod 20 is disjoint from E. Since X is supported on E,

    R=t^2 X !=0, v2(R)=1/10, but pi(R)=0.

The theta-index-zero contribution to X is eta/a^10. Every other theta
term has strictly positive field valuation, so the least term in this
example is unique. Multiplication by t^2 also satisfies all five descent equations,
with pi(t^2)=0. This is an explicit counterexample to projection-nonvanishing
from a unique least field term. The a=3 and a=5 series both have it.

This example does not assert that t^2 X is the remainder of the particular
monic H with U=1. [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|The rank-two field output map]] does, however, allow the
pair (A,C)=(t^2,0) through field source combinations after clearing a rational integer scalar.
The general descent step therefore cannot discard this failure. A useful
coset test must prescribe a **projected** residual character that is nonzero,
and must bound the height of that nonzero coset. A t-unit condition without
this projected character is insufficient.

## Controls and remaining descent

Sign reversal changes the constant coordinates only. The multiplier-five chart
requires $2^dM=\eta\pmod3$. The cycles (a,eta,d,g,M)=(3,-1,2,1,1)
and (5,1,2,3,1) satisfy the bank recurrence and retain root one; in x coordinates
they are 5->7->10->5 and 1->3->8->4->2->1. Their bounded clocks are
outside this construction. A nonzero projected coset with fully paid height
remains separate from the field estimates.
