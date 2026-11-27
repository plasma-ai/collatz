---
name: theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_proof
desc: "Exact values, complete scales and rank-three source connections for asymmetric proportional-gap windows. Proof."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_proof

***

Use [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663's field representation]] and [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667's descent map]]:

```text
F=Q(t), t^20=2, O=Z[t], r=t^26/a,
z0=t^295/a^11, z1=t^275/a^10, b=(a/2)^10,
Theta(z)=sum_(n>=0) r^(n(n-1)/2) z^n,
X=eta/a^10 (Theta(z0)-b Theta(z1)+b), rho=pi(X).
```

These series are in the dyadic completion, with v2(t)=1/20. The projection has weights
1,1,2,2,2,2 on E={0,3,8,11,15,16}. X is supported on E. The five
equations defining K5 are pi(A t^e)=pi(t^e)pi(A), e in E minus {0}.
They give pi(AX)=pi(A)rho term by term; they do not make pi multiplicative
on F. The pairing pi(uv) is nondegenerate and the five t^e-pi(t^e) are
independent, so K5 has dimension 15. This is the descent property used below.

## Exact asymmetric field value

Let h>=2, |delta|<=h-1, m-|delta|>=2h. Put

```text
m0=m-delta, m1=m+delta, M=m+h, N=2h,
H_delta(v)=prod_(K=m0+1..M)(v-r^-K/z0)
           prod_(K=m1+1..M)(v-r^-K/z1).
```

Its degree is N. For H_delta=sum H_i v^i define

```text
A(z)=sum_i H_i r^(-i(i+1)/2) z^i,
B_s(z)=[A(z)Theta(z_s z)]_(<=m_s),
A=A(1), C=eta/a^10 (B_0(1)-bB_1(1)+bA), R=AX-C.
```

For k>=N the coefficient identity is

```text
[z^k](A(z)Theta(z_s z))
  =r^(k(k-1)/2) z_s^k H_delta(r^-k/z_s).
```

The roots kill all terms m_s<k<=M. At k=M+1 the z1 evaluation point
has smaller dyadic valuation than every root, with closest separation
6/20. Thus H's monic term is uniquely least. After including b, this
source is below the z0 source by k-2h+10>0. Later tail terms increase
strictly, their successive twentyfold orders differing by at least
26k+275-52h>0. Consequently, **independently of delta**, with k=M+1,

```text
20 v2(R)=26(binomial(k,2)-2hk)+275(k-2h)-200.          (V)
```

This is an exact valuation before projection. It is not a projected
nonvanishing assertion. Both signs eta and every odd a>=3 obey (V).

## Complete scale and ordinary height

Write L=m-2h, u=max(-delta,delta-1), alpha_N=h(2h+1), and

```text
D_delta=52hm+26h^2+596h+20delta-26delta^2,
P_delta=2hm+h^2+22h+delta-delta^2,
beta_delta=alpha_N-L(L+21)/2-10
           -[u(2L+23)+5u^2]/2,
S_delta=2^ceil(D_delta/20) a^(-beta_delta).
```

The exact constant term is H_delta(0)=a^P_delta/t^D_delta.
It is the uniquely least dyadic term in A. The field bank has valuation
zero and (V) is strictly above v2(A), so

```text
20 v2(A)=20 v2(C)=-D_delta.
```

The same constant term is uniquely least in each B_s(1): all nonconstant
terms of each theta series have positive dyadic valuation, and all other
transformed coefficients of H have larger valuation. Thus
20v2(B_0)=20v2(B_1)=-D_delta as well.

Here v_a of a field element means the minimum rational a-adic order of
its twenty power-basis coordinates. The following orders are exact for
a=3 or5; they are not assertions about an unspecified valuation above5:

```text
v_a(A)=alpha_N,
b0:=v_a(B_0)=alpha_N-(L-delta)(L-delta+21)/2
            - 1_(delta<=0) delta(2delta-1),
b1:=v_a(B_1)=alpha_N-(L+delta)(L+delta+19)/2
            - 1_(delta>=1) (delta-1)(2delta-1),
v_a(C)=min(b0-10,b1)=beta_delta.                       (A)
```

The asymmetric correction in (A) must be paid. For example h=6,m=18,
delta=-1,a=3 gives v3(C)=-33; retaining just the monic coefficient at
the source-zero cutoff would give -30. That uncorrected first-term
formula is false.

Proof of (A). At the last coefficient of B_s, factor H at its actual
evaluation point. Each source-zero root contributes the minimum of the
orders k+11 and K+11; each source-one root uses K+10. For B_0 and
delta<=0 the first 1-2delta roots of the other string have K+10<=m0+11.
Replacing the monic minimum by their actual minima subtracts
delta(2delta-1). For B_1 and delta>=1 the analogous count is 2delta-1
and subtracts (delta-1)(2delta-1). At most one factor has equal orders;
its leading factor is a monomial times 1-t^6 or 1-t^-6. Their norms are
49 and49/64, respectively, so both are units at3 and5. The other leading
factors are monomial units.
For each fixed coefficient index i of A, increasing the theta index to
its last allowed value strictly decreases multiplier order. The factorized
last coefficient has exactly the minimum order of its individual terms:
each factor of equal order has the unit leading factor just identified,
so multiplication cannot raise that minimum at3 or5. At an earlier total
degree, every term present also occurs at the last cutoff with the same i
and a strictly smaller order. Since m_s>=N, this comparison also controls
the coefficients below degree N. Thus the last cutoff dominates the whole
truncation. Finally b0-10<b1 for delta<=0 and b1<b0-10 for delta>=1,
and both are below alpha_N, proving the C formula. Without requiring
unit leading factors these computations still give the divisibilities
needed for the safe scale for every odd a>=3.

All forty coordinates of S_delta(A,C) are integers. The formulas for B_s
also show that S_delta(A,B_0,B_1) has integral coordinates, since
beta_delta<=b_0,b_1 and the same dyadic clearing applies. No other
denominator primes occur. Put

```text
E_delta=h^2+m(m+21)/2+10
         +[u(2L+21)+3u^2]/2.
```

Then

```text
sum_e (|[t^e]S_delta A|+|[t^e]S_delta C|)
   <=2^(h+2) a^E_delta.                               (H)
```

For the proof use the submultiplicative power-basis norm weighted by
2^(e/20). Removing i roots from H(0) and applying the quadratic twist
costs at most [z1 r^(m-|delta|+1-(N+1)/2)]^i. The bracket is below
z1<1/3. Hence ||A||<=|H(0)|(4/3)^(2h)<2^h|H(0)|.
The two partial theta sums are at most 1/(1-z1); the full multiplier
a^-10[(1+b)/(1-z1)+b] is less than one. The dyadic ceiling costs less
than two and P_delta-beta_delta=E_delta. This proves (H), paying both
coefficients and every embedding through the coefficient norm.

For a=3,5 the extra full coordinate gcd g_delta of S_delta(A,C) is
coprime to 2a by (A) and the least dyadic term. The primitive field
presentation is S_delta(A,C)/g_delta. We do not assume g_delta=1 or
that it has subquadratic height.

If m/h->c and delta/h->theta, the safe presentation has leading rates

```text
V_delta/h^2 -> 13c^2/20+13c/10-13/20-13theta^2/10,
H_delta/h^2 -> alpha[c^2/2+1+(c-2)|theta|+3theta^2/2],
alpha=log2(a).                                       (rates)
```

The height equality (not just its upper bound) follows because
A/H(0)->1 in coefficient norm on any closed subrange with
m-|delta|>=2h: the omitted-root bracket decays exponentially in h.
For delta=o(h) this is uniform. Endpoint rounding and replacing delta
by u alter only O(h) terms. At a=3 the field surplus for an outer
macroscopic window is therefore

```text
Delta(c,theta)=Delta(c,0)-alpha(c-2)|theta|
               -(13/10+3alpha/2)theta^2,
Delta(c,0)=(13/20-alpha/2)c^2+13c/10-13/20-alpha.       (budget)
```

Thus increasing window spread pays a quadratic, rather than a free,
price. At c near 3.56 the safe positive field budget ends near
|theta|=0.185. This decimal is descriptive; (budget) is the condition.

## Source normal form and local relations

For a=3 or5, take a set of at least three distinct delta's, with D=max|delta|<h and
m-D>=2h. All its node polynomials share the root product with parameters

```text
h'=h-D, m'=m+D.
```

Each H_delta=H_common U_delta, where U_delta has degree 2D and its
explicit additional roots are

```text
source 0: K=m-delta+1..m+D,
source 1: K=m+delta+1..m+D.
```

Both source truncations can be moved to m': the inserted coefficients
are zero by the roots. Let E_- have the two roots at K=m', and E_+
the two roots at K=m+h+1. [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664's polynomial source-null identity]], here directly applicable,
is

```text
U_j(v)=v^j E_-(v)-r^(2h'+j+3) v^(j+1) E_+(v),
(A,B_0,B_1)_(H_common U_j)=0.                         (relation)
```

Triangular elimination reduces each U_delta to a unique polynomial
T_delta of degree at most two. There are O(D) elimination steps; each
coefficient has logarithmic numerator/denominator height O(h+D).
The resulting coefficients have height O(hD+D^2+D log(h+D)). Only
2a denominator primes enter the forward reduction.

Three different delta forms have full three-source rank. In (A), b0 is
strictly increasing in delta, b1 strictly decreasing, and the A order
is constant. In the determinant of three rows (A,B_0,B_1), the unique
least multiplier-order assignment gives B_0 to the smallest delta,
B_1 to the largest, and A to the middle. Its leading factors are units
at 3 or 5. Hence the determinant is nonzero. The three corresponding
T_delta's are a basis of F^3. Four columns have their explicit cofactor
relation; after clearing its denominators its coefficient height is
O(hD+D^2+D log(h+D)). Pivoting on three columns gives k-3 such
independent F-relations.

The ranks must be distinguished:

```text
input dimension                         20k,
descent kernel Y                         20k-5,
full (A,B_0,B_1) nullspace                20(k-3),
full (A,C) nullspace                      20(k-2),
projected zero-output space inside Y     20k-7.
```

The explicitly cheap three-source null directions leave rank **55**,
not an increasing rank. Full field pairs leave rank 35, but the extra
twenty relations need not be cheap. Counts of output-zero LLL rows do
not by themselves identify which of these spaces they occupy.

Full three-source rank also proves the rational output rank. Its map to (A,C) is onto F^2.
For arbitrary rational x,y choose an F-input giving A=x,C=y, then
clear its rational denominators. It lies in Y because x is rational
and gives rational output proportional to (x,y). Thus the output map
on the integer descent lattice has rank two at every allowed h,m with
three distinct delta's. Every full-rank spanning set of Y contains
two independent outputs. It need not be a generating basis of Y.

### A local four-window recurrence for the macroscopic repair

The global O(hD) normal-form transport can be replaced by an explicit
sequence of local relations. A useful ordinary norm bound for long products of these connections remains open.

For four consecutive windows delta=d,d+1,d+2,d+3, define

```text
u_j=r^[-(m-d-j+1)]/z0, j=1,2,3,
v_j=r^[-(m+d+j)]/z1,   j=1,2,3,
w_s=r^[-(m+h+1)]/z_s, s=0,1,
U_j(v)=prod_(i<=j)(v-u_i) prod_(i>j)(v-v_i), j=0,1,2,3,
Rloc(v)=(v-u_1)(v-v_3)-r^(2h) v(v-w_0)(v-w_1).
```

The four H_delta's have a common polynomial H_c of degree 2h-3 and these
U_j's as their quotients. To check the full-source null identity also with
unequal cutoffs, set l_0=m-d, l_1=m+d+3 and
V(v)=H_c(v)(v-u_1)(v-v_3). The two root strings of V start at l_s and
end at M, so V(rv)=r^(2h-1)H_c(v)(v-w_0)(v-w_1). Consequently
H_c Rloc=V-rvV(rv), whose coefficient transform is (1-z)T(V).
All four source truncations can be extended to l_s, since the inserted
coefficients vanish at the roots of the corresponding H_delta. The value
at1 of the l_s truncation of (1-z)T(V)Theta(z_s z) is its last boundary
coefficient, proportional to V(r^-l_s/z_s)=0. Also (1-z)T(V) vanishes
at1. This proves the full (A,B_0,B_1) null identity. All indicated nodes
are distinct. Define

```text
gamma0=Rloc(u_1)/U_0(u_1),
gamma3=Rloc(v_3)/U_3(v_3),
gamma1=[Rloc(u_2)-gamma0 U_0(u_2)]/U_1(u_2),
gamma2=-r^(2h)-gamma0-gamma1-gamma3.
```

Equality of the leading coefficient and equality at u_1,u_2,v_3
prove sum_j gamma_j U_j=Rloc: the remaining difference has degree
at most two and three distinct zeros. Therefore

```text
sum_(j=0..3) gamma_j (A,B_0,B_1)_(d+j)=0.             (local)
```

Both endpoint coefficients gamma0,gamma3 are nonzero, so this is a
reversible order-three connection. Only a fixed number of field
operations on monomials of O(h+|d|+m) exponent occur. For m=O(h),
|d|<=h, clearing **all** field coordinate denominators costs O(h)
bits, as do the ordinary coefficients. Conversion to the safe S_delta
presentation also costs O(h) per local step: successive exponents
in S_delta differ by O(h). Conversion to fully primitive field forms
additionally retains the exact g_delta scalars. No inverse field unit
is treated as free.

## Complete transfer determinant

Put q=r, beta=a/2, and F_n=1-beta q^n.
For four successive raw source triples
f_d,...,f_(d+3), where f_delta=(A_delta,B_0,delta,B_1,delta), let

```text
T_d(f_d,f_(d+1),f_(d+2))=(f_(d+1),f_(d+2),f_(d+3)).
```

The local relation of the source-normal-form construction above gives det T_d=-gamma_0/gamma_3. Its complete
factorization is

```text
det T_d = beta q^(2d)
  (1-q^(h+d+1))(1-beta q^(h+d+1))
  / ((1-q^(h-d-2))(1-beta^(-1) q^(h-d-2)))
  * F_(2d+4) F_(2d+5) / (F_(2d+1) F_(2d+2)).             (TD)
```

This is independent of m. To derive it, set U=u_1, V=v_3 in (local).
Then u_j=U q^(j-1), v_j=V q^(3-j), U/V=beta q^(2d+3), and
q^(2h)w_0w_1=qUV. Evaluating the local polynomial at U and V gives

```text
-gamma_0/gamma_3 = (U/V)
  (U-w_0)(U-w_1)/( (V-w_0)(V-w_1) )
  * (V-qU)(V-q^2 U)/( (U-qV)(U-q^2 V) ).
```

Substitution proves (TD), with all signs included. No source value is being
identified with a real theta value. The exact constant-coefficient ratio is
also particularly simple:

```text
H_(delta+1)(0)/H_delta(0)=beta q^(2delta+1).             (HC)
```

For d=-D,...,D-2, the determinant of the full transfer from the first three
windows to the last three telescopes to

```text
beta^(2D-1) q^(-2(2D-1))
* (1-q^(h+D-1))/(1-q^(h-D))
* prod_(n=h-D+1..h+D-1)(1-beta q^n)
  / prod_(n=h-D..h+D-2)(1-beta^(-1)q^n)
* prod_(n=2D-1..2D+1) F_n
  / prod_(n=-2D+1..-2D+3) F_n.                         (TP)
```

The two long mixed products remain. Telescoping the determinant therefore
does not remove the arithmetic denominator of the transfer matrix.
