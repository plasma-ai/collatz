---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division
title: Division at one completes the kernel or forces an exact prefix
desc: |
  Dividing short sum-zero relations by 1-X gives a full rational
  kernel span at rate c=9/2 unless their space is one interval of
  shifts. At an actual low-score jump its primitive generator has
  a unit constant coefficient at the same prime. Short-space supply
  and the later first-discrepancy budget remain open.
tags: []
sources: []
created: 2026-10-21T03:58:33Z
updated: 2026-10-21T03:58:33Z
---

# Division at one completes the kernel or forces an exact prefix

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/evidence/_index|evidence/]]: Exact dense controls and two fully qualified literal windows test
division by 1-X, full rational completion, the principal alternative
and the same-prime constant unit. Every displayed kernel equation
and the full projection certificate are checked.

***

**Standing.** Elementary author arguments and finite exact controls by
Plasma AI. These are conditional constructions, with no independent
verification. The universal occurrence theorem is not proved. No external
height or recurrence-update theorem is a premise.

## Target and the link advanced

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|main
sketch's]] conventions

```text
M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
F=sum_(j>=0) a_j X^j, a_j in {-1,1}, Lambda_r=ker_Z M_r,
S0={Q in ker_Q M_r:Q(1)=0}.
```

The target is one fixed c<5 and, for each remaining aperiodic source
with eventually E_r<r/10, unbounded actual qualifying jump levels
over5 or23 carrying an integral escape or a full rational integral span
of height at most2^(cr). All ranks, heights and modular tests must use
the same selected level and prime. Here c=9/2 throughout.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/prefix_lifting_and_shift_completion|shift
argument]] leaves a specific question: can a genuinely bad level have
a short sum-zero space with two independent shift boundary forms?
The answer below is **no**, provided a short full rational span of S0
has actually been supplied. Integral division by1-X either constructs
the missing direction or reduces the space to one interval of shifts.
The latter gives a long exact prefix, and the actual jump and signed
score supply its previously missing constant-unit condition.

This removes the two-boundary alternative under that hypothesis. It
does not supply r short directions, and the first later discrepancy
still needs a unit and the quantitative budget of
[[theory/g2_divergence/L805_long_prefix_first_failure_selector/_index|L805]].

## An integral last-direction construction

Assume r>=2 and that M_r and A_r=[M_r;ones] have rational ranks r
and r+1. Supply independent integral q_1,...,q_r spanning S0, each
of coefficient height at most H, where H>=1. Write

```text
q_i=(1-X)p_i, c_i=[p_i F]_(2r), e_i=p_i(1).                 (1)
```

Each p_i is integral. Indeed its coefficient at j is the partial sum
of q_i through j. Since q_i(1)=0, it is also the negative remaining
sum. For0<=j<2r,

```text
|[X^j]p_i|<=min(j+1,2r-j)H<=rH.
```

The original order equations say that consecutive coefficients of
p_i F agree throughout[2r,3r]. Consequently

```text
M_r p_i=c_i ones, |c_i|<=2r^2 H, |e_i|<=2r^2 H.           (2)
```

There are two constructive cases:

- If every c_i is zero and some e_i is nonzero, p_i belongs to
  Lambda_r and has nonzero value at1.
- If the two rows c and e are independent, choose i,j with
  c_j e_i-c_i e_j nonzero and put Q=c_j p_i-c_i p_j.
  Equations(2) give M_r Q=0 and Q(1)=c_j e_i-c_i e_j.

In both cases Q is integral and, together with the supplied q_i,
spans the entire rational kernel. Its height is at most

```text
4r^3 H^2.                                                 (3)
```

No denominator clearing, lattice basis or saturation estimate is
left to perform. The construction uses at most two displayed
relations. The nonzero integer Q(1) is not asserted to be a unit
at either prime; full rational spanning suffices for SM(b).

If H<=2^r, the whole family has height at most2^((9/2)r).
The exact inequality needed is

```text
(4r^3)^2<=2^(5r), r>=2.
```

It is equality at r=2, and its left-side ratio on incrementing r
is at most(3/2)^6<32. This is a fixed rate, independent of the
source, level and chosen short spanning family.

## Failure of this construction forces one generator

Suppose neither constructive case applies. Let P be the rational
span of the p_i; it has dimension r. If both c and e vanished on P,
then P would be contained in S0, hence P=S0, while
(1-X)P=S0. A nonzero finite polynomial space cannot be invariant
under multiplication by1-X: a maximal degree increases by one.
Thus this case is impossible.

The only remaining possibility is that c is nonzero on P and e
is a rational multiple of c. Put U=P intersect ker c. Then
dim U=r-1, every member of U belongs to S0 by(2), and
(1-X)U is contained in S0 by(1). Hence XU is contained in S0.
Every nonzero k-dimensional polynomial space grows by at least one
under addition of its shift, so

```text
U+XU=S0, dim(U+XU)=r.                                    (4)
```

The elementary minimal-growth lemma gives

```text
S0=G Q[X]_(degree<=r-1),                                  (5)
```

where G is primitive integral, G(1)=0 and1<=deg G<=r+1.
For completeness, if a k-dimensional space V has
dim(V+XV)=k+1, then W=V intersect X^(-1)V has dimension k-1
and W+XW=V. Induction, starting at k=1, makes V an interval
of shifts of one polynomial. Apply this to U in(4); when r=2,
U is already one-dimensional. Primitive normalization fixes G
up to sign.

Every shift in(5) satisfies the original kernel equations. Their
union is the complete exact interval

```text
[GF]_j=0, r+2<=j<=3r.                                    (6)
```

Thus if no full integral rational span has height at most(3),
the principal form(5) and exact prefix(6) follow. This is an
inverse statement using failure of **all** spans within that
height, not excessive height of a chosen pivot or generator.

In particular the two shift boundary forms

```text
l(q)=[X^(2r)]q, b(q)=sum_(k<2r) q_k a_(2r-k)
```

cannot be independent in this case. The first r-1 shifts of G
have l=b=0 by(6), so their combined rank on S0 is at most one.
The previous two-boundary control is consistent with this result:
its division construction exits S0 and its full kernel is short.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/prefix_lifting_and_shift_completion|evaluation-image
comparison]] also gives, in the constructive cases,

```text
R(M_r)<=4r^3(r+1)H^2,
R(M)=(D_M/g_M)/(D_[M;ones]/g_[M;ones]).                    (7)
```

Here its converse bound is applied to the actual nonzero-evaluation
integer Q; its evaluation is a nonzero integer multiple of the
evaluation-image generator. Equation(7) supplies a bound without
enumerating minors. It leaves the principal case and short-space
supply untouched.

## The actual jump forces the constant unit

Suppose now that the level is an actual jump over p in{5,23}:

```text
L_g(N1+1)>L_g(N1), r=ceil((N1+1)/2),
g_j=a_j-a_(j-1), j>=2, E_r<r/10,
E_r=max(7R-beta(i+k)), beta=log_2(243/128).
```

The score includes all signed agreeing intervals in[1,3r].
If(5) holds, then

```text
p does not divide G(0).                                  (8)
```

We first prove the needed jump bound without an update theorem.
Write n=N1, L=L_g(n), h=L_g(n+1). If L>=r, then h>L
already gives h>=r. Otherwise L<=r-1. Let B contain the first
n+1 differences in zero-based order. Choose a normalized order-L
recurrence C on the first n, with numerator P of degree at most L-1.
Because the complexity increases, its next discrepancy delta is nonzero:

```text
CB-P=delta X^n modulo X^(n+1), C(0)=1.
```

For a normalized order-h recurrence E on all n+1 terms, with
numerator J of degree at most h-1, subtraction gives

```text
CJ-EP=delta X^n modulo X^(n+1).
```

Its degree is at most L+h-1, so h>=n+1-L>=r since
n is2r-2 or2r-1. A zero order uses the zero numerator.
We have proved L_g(N1+1)>=r by exact field algebra.

Reduce G modulo p and let t be its first nonzero coefficient index.
Primitivity makes this reduction nonzero, and G(1)=0 makes t<=r.
If1<=t<=r-1, divide its reduction by X^t(1-X). Equations(6)
give a normalized difference recurrence of order at most r-t
on the first3r-t-1 differences. This prefix has at least2r
terms, so it includes the post-jump prefix. The complexity there
would be at most r-t<r, contradicting the jump bound.

At the endpoint t=r, the reduction is a nonzero multiple of
X^r(1-X). Equations(6) give a_1=...=a_(2r) modulo p.
The two integer signs are distinct modulo p, so this is a literal
constant run. Its comparison at i=k=1, R=2r-1 gives

```text
E_r>=7(2r-1)-2beta>14r-9>r/10,
```

using beta<1 and r>=2. This is excluded by the score hypothesis.
Therefore t=0, proving(8). In particular G has no initial power
of X over the integers either.

Together(6),(8) give the exact L805 input shape with

```text
L=r, m=3r-1, deg G<=L+1,
G(1)=0, G(0) a p-unit,
[GF]_j=0 for L+2<=j<=m+1, m>=2L.                         (9)
```

The finite order may exceed deg(G/(1-X)); numerator-dominated
transients are allowed. In fact its order on the first3r-1
differences is exactly r, by(9) and the post-jump lower bound.
No equality with the connection degree is used.

## What remains of prefix selection

For an aperiodic continuation, nonzero G(0) makes a first later
integer failure N finite: if the recurrence held forever, its
finite sign states would eventually repeat. Here N>=3r+1.
The prospective new level r'=floor(N/2) is therefore unbounded
with r. The remaining L805 conditions are precisely

```text
p does not divide [GF]_N,
W=||G||_1, d_i=[GF]_(N+i)/2, D0=|d_0|,
either W<=16,
or r'>=4, 1<=D0<=16, W^2<=2^(r'), and every
T_i=16T_(i-1)+|d_i|D0^(i-1)<=16^i-D0^i, 1<=i<r'.       (10)
```

An integer first failure is not automatically a first unit failure.
The constant-unit theorem(8) does not prove the first line of(10).
If the first integer failure is divisible by p, skipping it would
lose the exact zero equations above the triangular pivot. Nor does
primitivity of G imply the magnitude conditions in(10).

The short multiples do give limited quantitative information. By
Gauss's lemma q_i=G f_i with integral f_i spanning all polynomials
of degree at most r-1. Some f_i has a nonzero constant coefficient,
and some has a nonzero coefficient of degree r-1. Therefore the
constant and leading coefficients of G have absolute value at most H.
Put C=G/(1-X). Its product CF is constant, say c_*, on[r+1,3r].
Since c_i=c_* f_i(1) and e_i=C(1) f_i(1), and evaluation is not
zero on the full f_i space, one also obtains

```text
|c_*|<=2r^2H, |C(1)|<=2r^2H.                             (11)
```

These are endpoint and evaluation bounds, not bounds for every
primitive coefficient or future discrepancy.

**Attempt to finish through primitive extraction.** Eliminate the
coefficients of degrees deg G+1,...,deg G+r-1 from the q_i. This
(r-1)-by-r matrix has rank r-1 and entries bounded by H. Its signed
maximal minors produce a nonzero integral scalar multiple of G.
Hadamard's inequality and primitive division give only

```text
||G||_1<=(r+2)r(r-1)^((r-1)/2)H^r.                       (12)
```

At H=2^r its logarithm has order r^2, while the earliest permitted
r' has order r. Even H=1 leaves an r log r estimate. Thus this
bound does not establish(10). It is a failure of that upper-bound
argument, not a lower bound on the actual G and not a qualifying
counterexample. A smaller actual primitive bound would still owe
the first discrepancy unit and every ordered inequality. The useful
next discrimination is that combined budget on the principal space
now extracted by the inverse, rather than another test of closure.

**Attempt to finish by content monotonicity.** Write q=t X^(2r)+(1-X)u.
Then M_r q=t v_r+D_r u, where v_r=(a_1,...,a_r) and D_r has
columns g_(2r+1+i-k),0<=k<2r. The evaluation-image generator d_r
is exactly the order of v_r in Z^r/D_r Z^(2r). This is an integer
image identity; it permits no inference from real conditioning.

In Hankel column order, D_r uses the first2r consecutive length-r
windows of the differences. Increasing the number of columns can
only decrease this order, while extending the rows can only increase
it when the projected column sets agree. Moving r to r+1 does both:
one row and two columns are added. Those opposite comparisons give
no inequality between d_r and d_(r+1), and also do not compare the
normalized determinant ratio R(M_r). The attempted monotonicity
proof stops at this exact incompatibility. It is not a proof that
every inter-level estimate fails. A surviving inter-level argument
must charge the two new column images against the new row; repeating
the two separate divisibility observations cannot force a drop.

## Exact controls and the same-level interface

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/evidence/_index|evidence
entry point]] rechecks L803's literal qualifications at8191 and12287.
The first is a principal-space control; its giant all-witness lower
bound remains the separately retained L803 result and is not freshly
reconstructed here. Its r height-one shifts of G span S0 by their
degrees and the checked full/untrapped ranks. The constant-window
calculation verifies the principal branch directly.

At12287 the complete integral projection supplies the entire S0
at height6148<2^r. For its two columns q_4-q_0 and q_(2r)-q_0,
the new division data are

| Column | Height of q | Height of q/(1-X) | c | e |
| --- | --- | --- | --- | --- |
|4|384|528|-63604|-3713672|
|24574|396|498|-8648|-505212|

The displayed combination has height28163704 and sum-17668592,
which is8 modulo23. Every integral kernel equation is checked.
It illustrates the new algebraic construction; L803 already supplies
a smaller selector on this same input. No improved finite height or
new source exclusion is inferred from this control.

Thirty-five small dense controls check the two algebraic branches,
including the endpoint t=r with an actual jump and an explicitly
large signed score. Those are implementation and boundary controls,
not additional qualifying counterexamples. The general inverse and
constant-unit conclusion rest on the proofs above.

At unbounded qualifying levels where the constructive branch applies
with H<=2^r, formula(3) gives SM(b) at c=9/2. Both ranks over the
same p make reduction of the saturated integer kernel surjective
onto ker_Fp M_r, and nontrapping supplies its arbitrary-height
integral escape. The short spanning family need not contain that
escape. If instead(9),(10) hold at unbounded inputs, L805 constructs
an integral escape and proves the actual jump and both same-prime
ranks at its **new** level r', giving SM(a). That new level must
also satisfy the signed score, automatically so when the source's
score is eventually low at every level.

For each fixed proposed positive realizer z, let
A_z=-27(115z+154). The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|SM
consumer]] eventually has

```text
2^(21r+8)>(|A_z|+230)(2r+1)(2r+2)2^((9/2)r)243^(2r),
```

because243<2^8 leaves2^(r/2+8) against a fixed quadratic.
SM0--SM2 and their U/I.5 seed interface retain candidate author
standing. Full L528 and P5 are not consequences of the conditional
constructions recorded here.

The proof map now has two unresolved suppliers on this route:
r short integral directions spanning S0 at unbounded relevant
levels, and the first-failure budget(10) in the principal branch.
The genuinely bad two-boundary case and the constant-unit gap are
discharged **under the stated short-space hypothesis**. Image-anchor
selection remains an alternative through L802, with its image and
last-direction budgets still open. A theorem about one short vector,
a product of heights, or a finite drop of R does not supply either
missing unbounded input.
