---
name: theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/_proof
desc: "Distinct arithmetic roots and uniform infinite-tail bounds exclude the discounted closure."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/_proof

***

## 1. Candidate and why the repair is natural

For 1<lambda<=2, set kappa=lambda/3 and

    F_lambda(n)=(n+1) kappa^v3(n+1).

Writing n+1=3^v u with 3 not dividing u gives F=(n+1)^alpha u^(1-alpha),
where alpha=log_3(lambda), so F>=(n+1)^alpha. On an odd edge
C(n)+1=3(n+1)/2, giving F(C(n))=(lambda/2)F(n). Its unweighted doubling infimum fails at
13->20. Introduce a discount:

    M_(lambda,delta)(n)=inf_(j>=0) delta^j F_lambda(2^j n),
    0<delta<=1.

Every even comparison is automatic, in the extended nonnegative reals:

    M(2n)=delta^-1 inf_(j>=1) delta^j F_lambda(2^j n)
          >=delta^-1 M(n)>=M(n).

The terms are finite and nonnegative, so the infimum always exists and
is finite. Whether it is positive or proper is a separate issue. For
delta=1/lambda the particular cheap terms at 13 and 20 have the same
cost; discounting can thus repair that previous numerical obstruction.
It does not establish the full odd comparison.

If alpha=log_3(lambda), the lower bound

    delta^j F_lambda(2^j n)
       >= (delta 2^alpha)^j (n+2^-j)^alpha

proves uniform properness when delta 2^alpha>=1. The region below that
curve cannot be discarded solely because this sufficient bound fails.
The argument below deals with every delta, without assuming properness
in that region.

## 2. The whole parameter family is excluded

**Statement.** For every 1<lambda<=2 and every 0<delta<=1, the candidate
above fails to be both proper and weak on all positive Collatz edges
outside the bounded 1,2 tail. More precisely:

* If delta<1/2, M(n)=0 for every n.
* If delta=1/2, M(n)=0 whenever 3 does not divide n.
* If delta>1/2, some actual odd edge x->2^k has M(x)<M(2^k).

The last conclusion in fact holds for any finite delta>1/2, whether or
not delta<=1 and whether or not properness has been proved.

### Small discounts destroy properness

For delta<1/2, F_lambda(m)<=m+1 gives

    0<=M(n)<=delta^j(2^j n+1)->0.

For delta=1/2 and 3 not dividing n, 2 generates the unit group modulo
3^h. Consequently some j satisfies 2^j n=-1 modulo 3^h. At that j,

    2^-j F_lambda(2^j n)
       =(n+2^-j) kappa^v3(2^j n+1)<=(n+1) kappa^h.

Let h grow. This proves M(n)=0, on an unbounded set of positive integers.
The elementary primitive-root fact follows from
v3(2^(2*3^r)-1)=r+1, proved by the binomial expansion of (1+3a)^3;
the order modulo 3^h is therefore exactly 2*3^(h-1).

### Larger discounts fail at a power-of-two target

Fix delta>1/2 and write

    r=2delta>1,  beta=log_3(3/lambda)>0,  A=8delta^2/3.

For a positive integer v, take

    k=2*3^v-3,
    x=(2^(k+1)-1)/3,
    y=2^k.

Here k and x are odd, x is a positive integer, and C(x)=y exactly.
For v large this edge lies entirely above the bounded tail. The j=2
term in the source infimum has

    4x+1=(2^(k+3)-1)/3,
    v3(4x+1)=v,

since k+3=2*3^v and v3(2^(2*3^v)-1)=v+1. Therefore

    M(x)<=delta^2 lambda^v (2^(k+3)-1)/3^(v+1)
         < A kappa^v 2^k.                                    (1)

For the power-of-two target, every term is explicitly controlled:

    T_j=delta^j F_lambda(2^(k+j))
       =delta^j(2^(k+j)+1) kappa^h(k+j),

where h(E)=0 for E even and h(E)=1+v3(E) for E odd. The latter identity
is again elementary LTE: for E odd, v3(2^E+1)=1+v3(E).
In particular h(E)<=1+log_3(E). Hence

    T_j >= kappa 2^k r^j/(k+j)^beta
         >= 2^k kappa^v [kappa r^j/(2+j)^beta],                 (2)

using k+j<=3^v(2+j).

As r>1, choose a fixed J such that the bracket in (2) is at least 2A
for every j>=J. This gives a uniform bound for the *whole infinite tail*.
For each of the finitely many j<J, take v>v3(j-3) when j is even.
There is no zero j-3 in that case. Then

    h(k+j)=0                         if j is odd,
    h(k+j)=1+v3(j-3)                 if j is even,

independently of v. The finite positive constant

    c=min_(0<=j<J) r^j kappa^h(k+j)

does not depend on v once those inequalities hold. Taking v still
larger makes A kappa^v<c/2, so each head term T_j is greater than
2A kappa^v 2^k too. Equations (1) and (2) now give

    M(y)>=2A kappa^v 2^k>M(x).

Thus this is an actual failure of the infinite infimum, for every larger
discount, not a failure of a truncated approximation. No assertion of
divergence follows from this family of finite odd edges.

## 3. Exact executable witness method

For rational lambda<3 and delta>1/2, the target infimum can be evaluated
with rational arithmetic and a certified stopping rule. With r=2delta,

    T_j >= 2^k r^j/[3(k+j)],                               (3)

because lambda>=1 and 3^h(k+j)<=3(k+j). Once

    (r-1)(k+j)>=1

holds, the lower bound (3) is nondecreasing in j: its consecutive ratio
is r(k+j)/(k+j+1)>=1. If (3) exceeds the best already evaluated target
term, every unevaluated term is excluded. This is an exact rational
stopping certificate. The source needs only its j=2 upper bound.

The exact evidence evaluates this genuine target infimum and its cutoff
certificate. The source needs only a single evaluated upper bound. These
finite witnesses check the interfaces; the all-parameter proof is above.

## 4. Why the two-sign repair needs a separate argument

This excludes the geometric discount repair of the doubling
envelope, including the region where its properness was unknown. The
failure arises because a cheap factorization at a doubled source uses
2^E-1, whereas the power-of-two target uses 2^E+1. Their large 3-adic
valuations occur at incompatible exponents. An actual arithmetic value
must couple these two signs, rather than propagating only the n+1
valuation along doublings.

Both signs fall outside section 2's conclusion alone. The next argument
covers them without assuming that the same witness survives the repair.

## 5. Repair with both signs, then any finite set of dyadic offsets

The preceding bad edge suggests allowing F of both 2^j n+1 and
2^j n-1. The latter expression detects the large valuation in the source
family at the target too. For delta=1/lambda, its j=3 term exactly matches
the preceding source's j=2 cost, so that witness does not refute the
repair. A different arithmetic root supplies the required obstruction.

More generally let Q be any finite nonempty subset of

    {+2^s,-2^s : s is a nonnegative integer},

put f(m)=|m| kappa^v3(|m|) for m!=0 and f(0)=0, and set

    M_Q(n)=inf_(j>=0, q in Q) delta^j f(2^j n+q).

**Statement.** Every such finite-offset repair fails to be a proper weak
value, for every 1<lambda<=2 and 0<delta<=1. For delta>1/2 its odd
weakness fails at an actual x->2^k edge. For delta<=1/2 it is not proper.
The conclusions about small discounts follow as before: every q is a
3-adic unit, so the congruences used at delta=1/2 remain solvable.

Here is the proof for delta>1/2. Fix q=epsilon*2^s in Q and choose

    h=s+3,
    D=2^h-3q=(8-3epsilon)2^s.

The odd part of D is 5 or 11. In particular D is positive and is not a
power of two. For each large r choose an exponent E_r with

    2^E_r=D modulo 3^r,
    h+2<=E_r<2*ord_(3^r)(2)=4*3^(r-1).

Such a representative exists for all large r: take the least residue
exponent modulo the order and add one order if needed to pass h+1.
The exponents tend to infinity. Otherwise a fixed bounded exponent on
an infinite subsequence would give the impossible exact equality 2^E=D.
Their parity is h modulo 2, since D=2^h modulo 3.
Consequently

    k_r=E_r-h-1 is odd,
    x_r=(2^(k_r+1)-1)/3 is an odd positive integer,
    C(x_r)=2^k_r,

and k_r<2*3^r for large r. The source term with index h and offset q is

    2^h x_r+q=(2^E_r-D)/3,

which has valuation at least r-1. Since D>0, this gives

    M_Q(x_r)<A kappa^r 2^k_r,
    A=delta^h 2^(h+1)/(3kappa).                              (4)

At the target, take any q'=epsilon'2^s' in Q. For sufficiently large r,
k_r>max_(q' in Q) s'+1. Factoring 2^s' and using LTE shows

    v3(2^(k_r+j)+q')<=1+log_3(k_r+j),
    2^(k_r+j)+q'>=2^(k_r+j-1).

Writing R=2delta>1 and beta=log_3(3/lambda), every target term therefore
satisfies the uniform tail bound

    delta^j f(2^(k_r+j)+q')
      >=(kappa/2) 2^k_r R^j/(k_r+j)^beta
      >=2^k_r kappa^r [(kappa/2)R^j/(2+j)^beta].             (5)

Choose J such that the bracket in (5) is at least 2A for every j>=J.
This choice is independent of r and q'. For each of the finitely many
j<J and q' in Q, the 3-adic limit of the target argument is the nonzero
rational number

    D*2^(j-h-1)+q'.

It is nonzero because the first summand has odd part 5 or 11 and the
second is a signed power of two. More explicitly, the difference between
the target argument and this rational is

    2^(j-h-1)(2^E_r-D),

of valuation at least r, so the valuation of the target argument is
eventually the fixed finite valuation of that rational. Dividing the
target term by 2^k_r then leaves a positive lower bound depending only on
j,q',lambda,delta. Taking the minimum of those finitely many lower bounds
and then taking r large makes every head term at least 2A kappa^r 2^k_r.
Together with (4) and (5), this gives

    M_Q(2^k_r)>=2A kappa^r 2^k_r>M_Q(x_r).

The proof has not assumed independence of arithmetic valuations or any
valuation estimate for arbitrary rational offsets. It only used exact
congruences of ordinary positive integers and LTE for signed powers of
two. Arbitrary finite integer offsets are outside this proved scope.

### Exact witnesses and a concrete failure

The exact evidence tests Q={1}, Q={-1,1}, and
Q={-4,-2,-1,1,2,4}, at each lambda in {5/4,3/2,7/4,2} and delta in
{3/5,2/3,3/4,1}. All 48 cases have a strict exact witness. Three further
cases use Q={-4}, Q={2,-8}, and Q={-16,4,32}, at lambda=3/2 and delta=2/3,
so neither the chosen positive source offset nor inclusion of +1 is
being assumed by the tests. There are 51 retained witness inputs. For each
one, the script certifies the entire target infimum by (3), with an
extra factor 1/2 to account for negative offsets. The retained parameters
and source exponents reconstruct each witness without storing a giant
numeral. The two native bounded control cycles are also checked.

For example, with lambda=3/2 and delta=2/3, the both-sign repair fails at

    x=349525 -> y=524288=2^19.

Here the source uses j=3, q=1 and

    8x+1=2796201=3^5*11507.

The source upper bound is 103563/4. The exact both-sign target infimum
is 233017, attained at j=2,q=1, with a certified cutoff at j=16.
For the six-offset repair the exact target infimum is 262143/4, attained
at j=0,q=-2, with a certified cutoff at j=11. Thus the same edge defeats
both repairs. These are infinite infima, not truncated minima.
The factor 5 in 2^23-5 explains the new discrepancy:
adding the second sign repaired a root at -1, but does not include this
new root.

Thus both signs and every finite dyadic enlargement are excluded. It does not
exclude a genuinely different arithmetic readout, arbitrary translated
offset systems, or an infinite coupled family with a proved properness
bound; none of those is being asserted to exist.
