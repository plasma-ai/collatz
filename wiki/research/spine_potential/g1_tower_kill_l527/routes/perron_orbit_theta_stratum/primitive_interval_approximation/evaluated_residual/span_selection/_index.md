---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection
title: Moment constraints separate short pairs from positive rows
desc: |
  Affordable formally independent pairs can have a sign-changing
  shifted span even after cancellation at the actual evaluation point.
  An explicit inflated family illustrates the remaining adaptive choice.
tags: []
sources: []
created: 2026-10-21T06:26:04Z
updated: 2026-10-21T06:26:04Z
---

# Moment constraints separate short pairs from positive rows

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence/_index|evidence/]]: Exact moment separation after evaluation-factor cancellation,
finite price bounds, and an endpoint-factor inflation family.
All witness inputs and reconstruction code are retained here.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/inflation|inflation]]: A cancellable endpoint factor gives a positive full-contact row
after inserting ones. A decorated binary family has degree ratio
thirteen twenty-seconds and linear logarithmic height.

***

This author-recorded argument by Plasma AI decides a particular use of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|small-span
price theorem]]. A short formally independent pair cannot be chosen
arbitrarily and then guaranteed a positive denominator by small polynomial
multipliers. The obstruction below persists after cancelling every common
factor at the actual rational evaluation point. It does not obstruct a
different, adaptively selected pair, the full contact cone, or the general
literal nonvanishing supplier.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/inflation|inflation
construction]] supplies positive rows for one cofinal family that was a
candidate obstruction to adaptive selection. Neither result supplies the
arbitrary-word construction in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated-residual
sketch]]. All proofs here have author standing, with no independent review.

## The precise pair assertion that fails

Let k=2^n, d=n+6, M=ceil(16k/d), L_0=floor(5M/8), and put

```text
alpha=log_2 3, a=floor(alpha d)-2,
D=3^d, x=2^a, q=x/D, R(z)=Dz-x.
```

Thus 1/8<q<1/4 and gcd(D,x)=1. For an arbitrary binary word, let
c_0=1, c_(i+1)=2^b_i c_i and H_M=sum_(i<M)c_i z^i. An integer
row (P,Q) has contact M when QH_M-P is divisible by z^M.
Its degree is max(deg P,deg Q), and its height is the maximum absolute
coefficient of its two entries.

Suppose the reduced degrees of the contact module satisfy
lambda_0<=lambda_1<=L_0. Define

```text
tau=ceil(sqrt(d)), delta=ceil(M/tau),
ell=L_0+delta, m=floor(delta/4), s=floor(delta/16).       (1)
```

For all sufficiently large n, there exist two formally independent
integer contact rows of degree at most ell and height C with

```text
log_2 C <= (3/32+o(1)) M sqrt(d).                       (2)
```

Cancel the maximal common power of R from each row separately, obtaining
rows (P_i^*,Q_i^*) for i=0,1. Every nonzero combination

```text
f_0(P_0^*,Q_0^*)+f_1(P_1^*,Q_1^*),
f_i in R[z], deg f_i<=s,                               (3)
```

has a denominator taking both signs on (0,1/2). In particular, the span
in (3) contains no nonzero denominator with nonnegative Bernstein
coordinates at any degree. The conclusion holds after arbitrary nonzero
constant rescaling of either row as well.

This is an existence statement about bad choices of a pair for every
word in the stated reduced-degree branch. It does not say that every
short pair is bad. It includes shifts through s of order M/sqrt(d),
which is much larger than the o(sqrt(d)) shifts covered by the
small-span price implication. It does not assert polynomial coprimality
of the constructed rows or persistence under cancellation of arbitrary
common polynomial factors. Cancellation of a common power of z would
also change contact; it is not part of (3).

The degree branch is nonempty at every sufficiently large M. For example,
put p=floor(M/2) and take c_i=1 for i<p and c_i=2 for i>=p.
This is a binary word with just one doubling, and its series agrees
with (1+z^p)/(1-z) through order M. This coprime model row has
degree p. A contact row of degree below p would have determinant
against it of degree below 2p<=M and order at least M, so the
determinant would vanish; coprimality then contradicts its smaller
degree. Thus lambda_0=p and lambda_1=M-p<=L_0 eventually.

## Contact rows with many vanishing moments

The following explicit finite bound proves (2). Put

```text
r=M-ell-1, u=ell+1, N=ell+m+1,
E=r(r-1)/2+(r+m+1)log_2(2u)+4N(m+1),
h=floor(E/(delta-m))+1, H=2^h,
C=u 2^(ell+1) H.                                      (4)
```

Assume 0<=m<delta and M/2<ell<M-1. There are two formally
independent integer rows of degree at most ell and height at most C
whose denominators satisfy

```text
integral_0^(1/2) z^j Q_i(z) dz=0,  0<=j<=m.            (5)
```

Here is the complete counting argument. In the contact equations set

```text
Q_i=[c_(ell+1)/c_(ell+1-i)] W_i,  0<=i<=ell,
A_(t,i)=c_(ell+1+t-i)/c_(ell+1-i),  0<=t<r.
```

Here Q_i denotes a coefficient of one denominator, not the index of
the selected pair. The matrix A is integral, and its row t has entries
between 1 and 2^t.
An integer vector W in its kernel gives Q and then
P=(QH_M)_(<=ell). Both have height at most u c_(ell+1)||W||.
For P this follows from c_(j-i)<=c_(ell+1-i) when i<=j<=ell.

The moment equations are also integer equations after multiplication
by 2^N Lambda, where Lambda=lcm(1,...,N). Their entries are

```text
B_(j,i)=2^N Lambda c_(ell+1)
          /[(i+j+1)2^(i+j+1)c_(ell+1-i)].              (6)
```

All are positive integers at most 2^(4N). For completeness,
Lambda<=2^(3N): if K=ceil(N/2), then
lcm(1,...,N)/lcm(1,...,K) divides binom(N,floor(N/2)). A new prime
power is larger than both denominator arguments of this binomial,
so its prime divides the binomial. At most one new power occurs for
each prime. Induction gives log_2 Lambda<=N+3ceil(N/2)<=3N for
N>=3; the cases N=1,2 are immediate. In (6) the remaining power
of two is at most 2^N, since c_(ell+1)/c_(ell+1-i)<=2^i.

The module of rational polynomial contact rows has a reduced basis
of degrees lambda_0,lambda_1 with lambda_0+lambda_1=M. One can obtain
it from (z^M,0),(H_M,1) by polynomial row reduction. Cancellation of
dependent leading coefficient vectors decreases a row degree; at
termination the two leading vectors are independent. The determinant
is a nonzero constant times z^M, so its degree is the sum of the
two row degrees. This also proves the predictable-degree formula.

Any one-dimensional Q(z)-space of contact rows has coefficient-span
dimension at most s_0=ell-lambda_0+1 at degree at most ell. Indeed,
take a coprime polynomial generator of that line. The contact condition
requires a power of z in its scalar multiplier and no other factor;
the resulting module generator has degree at least lambda_0. Its
multiples of degree at most ell have the asserted dimension.

For any rational subspace F of the augmented kernel of dimension at
most s_0, map the integer cube [0,H]^u through A and B. Its image
has at most

```text
2^E (H+1)^(r+m+1)
```

points, by the row bounds above. If every kernel difference of norm
at most H belonged to F, each fiber would lie in a translate of F,
which contains at most (H+1)^s_0 cube points: projection onto a
suitable set of coordinates is injective on that translate. This
would imply

```text
(H+1)^(u-r-m-1-s_0)<=2^E,
u-r-m-1-s_0=ell-lambda_1-m>=delta-m,
```

contradicting (4). Repeating outside the span already obtained gives
s_0+1 independent coefficient vectors of norm at most H. They cannot
all lie on one Q(z)-line, so two of their contact rows are formally
independent. The row reconstruction and c_(ell+1)<=2^(ell+1) give
(4), and the added equations give (5).

## The obstruction survives evaluation-factor cancellation

Let v_i be the common R-adic order of the two entries of row i.
Gauss's lemma gives integral quotients. Since R(0) is nonzero,
division preserves contact M. If R divides a nonzero integer
polynomial F, backward coefficient division gives

```text
||F/R|| <= ||F||/(D-x).
```

Consequently, with

```text
U=floor(log C/log(D-x)),
```

we have v_i<=U. The two normalized rows remain formally independent,
and each has nonzero evaluation as a row at q.

Whenever 2U+s<=m, the denominator Q of (3) satisfies

```text
integral_0^(1/2) R(z)^(2U) Q(z) dz
 =sum_i integral_0^(1/2) f_i(z)R(z)^(2U-v_i)Q_i(z) dz
 =0.                                                   (7)
```

Every multiplier on the right has degree at most m, so (5) applies.
The weight on the left is nonnegative and positive except possibly
at q. If ell+s<M, a nonzero combination (3) has Q nonzero:
otherwise contact makes P divisible by z^M, hence P=0, contradicting
formal independence. A nonzero polynomial of one sign on (0,1/2)
has a nonzero integral against this weight. Therefore (7) forces
both signs. Every nonzero nonnegative Bernstein polynomial is
positive throughout this interval, so it is excluded.

With the parameters (1), r/M tends to 3/8 and delta is asymptotic
to M/sqrt(d). The leading term in E/(delta-m) is

```text
[r(r-1)/2]/(delta-m)=(3/32+o(1)) M sqrt(d).
```

The moment-row contribution is O(M), and the logarithmic factor
contributes O(d^(3/2)), which is o(M sqrt(d)) on this family.
The reconstruction cost is O(M). This proves (2). Moreover

```text
log_2(D-x)=alpha d+O(1),
2U/delta <= 3/(16 alpha)+o(1) < 1/8+o(1),
m/delta -> 1/4, s/delta -> 1/16.
```

Here alpha>3/2, since 3^2>2^3. Thus 2U+s<=m and ell+s<M
eventually. All estimates are uniform over the binary word in the
assumed branch. This completes the stated asymptotic construction.

## A collapsed variant at one additional degree

Write A and B for the two normalized rows, and replace them by

```text
A, A+R B.                                             (8)
```

They are formally independent, have identical nonzero evaluations at q,
and have no common R factor in either row. Their degrees are at most
ell+1 and their heights at most (1+D+x)C. Thus the degree order and
leading height bound (2) are unchanged. Their shifts through degree s
still have sign-changing denominators: the multipliers of A,B now have
degrees at most s+1, and both 2U+s+1<=m and ell+s+1<M hold
eventually in (7).

If the denominator of A is nonzero at q, the two rows have the same
finite rational value there. If it is zero, their nonzero numerator
evaluations already give a literal nonvanishing exit. This construction
does not prove that the finite-value case always occurs for the selected
pair. Nor does it obstruct arithmetic correction: subtracting the two
rows in (8) and dividing by R simply recovers B, whose evaluation relation
to A is whatever it was before. No lower bound on a local multiplier,
no exclusion of another row, and no relative-width obstruction at the
single point q follows from the interval moment separator.

## Consequence and next obligation

The failed recipe was to take any affordable formal pair, cancel its
actual evaluation factors, and force interval positivity by a few
shifts. The added moments consume only a fixed fraction of the
available degree slack and retain the same logarithmic height order.
Their positive separating functional survives the prescribed
normalization. Small multiplicity at q cannot remove that obstruction.

The replacement must select rows with positivity in view, use additional
properties of a specified pair, or establish a different arithmetic or
literal-value alternative. The small-span theorem still prices any
feasible span that is actually found. The full Bernstein contact cone
and its simultaneous integer price remain unresolved; neither the
moment construction nor the explicit inflated family decides them.

A direct alternative is the contact row

```text
(P_0 Q_0+P_1 Q_1, Q_0^2+Q_1^2).
```

Its denominator is positive wherever the two denominators do not
vanish together, but its available degree bound is 2ell, exceeding
M at the parameters (1). The coefficient logarithm is still O(M sqrt(d)).
The literal precision-minus-size estimate, however, contains
(M-2ell)log_2 D-3k+o(Md), which is negative. Increasing M with the
same degree ratio does not fix this. Additional cancellation or another
degree-saving mechanism would need a separate proof. Thus this direct
sum-of-squares formula supplies neither the required degree nor the
Bernstein width bound; its failure is a failure of this certified
estimate, not a lower bound on every positive row.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence/_index|exact
evidence]] checks a fixed contact pair with moments and actual factor
cancellation, the finite bounds, and the positive family formulas.
