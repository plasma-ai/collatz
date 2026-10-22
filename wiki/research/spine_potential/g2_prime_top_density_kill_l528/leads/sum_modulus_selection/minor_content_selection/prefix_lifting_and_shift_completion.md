---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/prefix_lifting_and_shift_completion
title: Prefix lifting and completion by a shifted relation
desc: |
  A qualifying jump separates modular and exact prefix recurrences.
  Two boundary equations give a quantitative full-span completion, and
  one boundary gives a long exact prefix. Two-boundary closure survives
  on a qualifying short space. An evaluation-image content ratio states
  the remaining integral cost explicitly.
tags: []
sources: []
created: 2026-10-21T02:58:17Z
updated: 2026-10-21T02:58:17Z
---

# Prefix lifting and completion by a shifted relation

***

**Standing.** Elementary author arguments and exact finite tests by
Plasma AI. The quantitative completion and prefix extraction below are
conditional constructions. They do not prove unbounded occurrence of
their inputs. The universal height link remains open.

## Target and proof map

Keep the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|main
sketch's]] sign convention

```text
M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
Lambda_r=ker_Z M_r, F=sum_(j>=0) a_j X^j, a_j in {-1,1}.
```

The target is one fixed c<5 and, for each source in the remaining
aperiodic, eventually low-signed-score class, unbounded actual
difference-complexity jump levels over p in {5,23} carrying an integral
escape or a full rational integral span at height at most2^(cr).
Fullness, nontrapping, height and escape must concern the same level
and prime. The fixed rate in this account is c=9/2.

Three candidate chains have different missing steps:

| Chain | Held construction | Deciding missing step |
| --- | --- | --- |
| Integer anchors | L802, author tier0, completes an image-generating anchor span by integer rounding. | Generate the actual integer image and control its last anchor direction at unbounded levels. A prefix rank defect modulo p does not supply these bounds. |
| Exact prefixes | L805, author tier0, turns a long exact prefix and its controlled first unit failure into a selector. | Obtain the exact integer pair and its complete budget. The direct lift of a preceding field recurrence fails in the literal test below. |
| Shift completion | The boundary construction below completes r short directions if an admissible shift leaves their rational span. | Force such an exit, or control the closed space. One boundary extracts an exact prefix; two boundaries do not. |

The last chain is a construction from a supplied short space, not a
count of short vectors. It uses at most three of its displayed vectors
to construct each tested shift. No assertion that every bad level has
r vectors of the required height is made.

## A field recurrence can have no exact lift at its order

For a difference prefix b_0,...,b_(m-1), an order-L exact recurrence
with nonzero constant coefficient is an integer solution

```text
C_0 b_j+C_1 b_(j-1)+...+C_L b_(j-L)=0, L<=j<m,
C_0 != 0.
```

A normalized recurrence over F_p need not give such a solution over Q.
This is a rank question before it is a coefficient-height question.

The literal sign word retained by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|primitive
order-basis investigation]] has, at r=570 over5,

```text
N_1=1139, L_g(1139)=569, L_g(1140)=571,
rank M_570=570, rank [M_570;ones]=571,
E_570<14035/250<570/10.
```

On its first1139 differences, let A be the570-by569 recurrence
coefficient matrix and append the negative current term as its last
column. Exact field ranks are

```text
over5:  rank A=569, rank [A|-b]=569;
over23: rank A=569, rank [A|-b]=570.                 (1)
```

The second augmented matrix is square and nonsingular modulo23,
hence nonsingular over Q. There is no nonzero rational pair of order
at most569 on that prefix, even before imposing a unit constant or
a height bound. This is stronger than a failure to clear a particular
chosen denominator. The full actual jump, both window ranks, complete
signed scan and retained integer order-basis identities are checked
before (1).

**Post-mortem.** The attempted supplier used the preceding field
recurrence as the exact pair required by L805. Equation (1) defeats
that supplier. It does not defeat lifting on a prefix whose rational
rank agrees, nor a larger order allowance with enough exact prefix
length. It is not an all-witness height lower bound. In particular,
the test does not satisfy a separately imposed failure of AC: no such
failure is asserted at570. A proposed bad-level inverse must still use
its badness hypothesis; (1) cannot refute it by dropping that hypothesis.

## Two boundary equations produce a bounded missing direction

Assume rank_Q M_r=r, r>=4. Supply r independent integer kernel
polynomials q_1,...,q_r of height at most H, and put
S=span_Q{q_i}. Define two integer linear forms on polynomials of degree
at most2r:

```text
l(q)=[X^(2r)]q,
b(q)=sum_(k=0)^(2r-1) q_k a_(2r-k),
T={q in S:l(q)=b(q)=0}.                              (2)
```

The truncated definition of b uses only a_1,...,a_(2r). When l(q)=0,
it equals [qF]_(2r). Then deg(Xq)<=2r, and

```text
[Xq F]_(2r+1)=b(q),
[Xq F]_j=[qF]_(j-1)=0, 2r+2<=j<=3r.
```

Thus XT is contained in ker_Q M_r. This is a statement in the original
coefficient coordinates, without a rational lift left to perform.

Let B be the2-by-r matrix with columns (l(q_i),b(q_i)). Its entries
in the two rows have absolute values at most H and2rH. A rational
basis of ker B can be chosen with the following integral representatives:

- If B has rank0, use the coordinate vectors.
- If B has rank1, choose a nonzero row and pivot entry. Each other
  column gives a two-coordinate relation, with coefficients bounded
  by2rH.
- If B has rank2, choose two independent columns. Each remaining
  column gives the usual three-coordinate relation formed from their
  two-by-two determinants. Each coefficient has absolute value at
  most4rH^2.

Mapping these relations through the q_i gives an integral basis over Q
of T, each member having height at most12rH^3. A shift changes no
coefficient height. If XT is not contained in S, one member of this
displayed basis has its shift outside S. Together with q_1,...,q_r it
gives r+1 independent integral vectors spanning the whole rational
kernel, of height at most

```text
12rH^3.                                                (3)
```

In particular, if H<=2^r then (3) is at most2^((9/2)r):
(12r)^2<=2^(3r) for r>=4. The inequality starts at r=4 and persists
because ((r+1)/r)^2<8. This is a full-span construction, including
the last direction. It assumes no lattice-basis property of the q_i.

Consequently a level having no full span within2^((9/2)r), but having
the supplied r vectors within2^r, must satisfy

```text
XT contained in S.                                    (4)
```

The conclusion uses failure of the full-span bound, not failure of one
chosen chart or circuit family.

## One boundary extracts a long exact prefix

Suppose (4) holds and B has rank1. Then dim T=r-1, so
dim(S+XS)<=r+1. A nonzero finite-dimensional polynomial space always
grows by at least one under addition of its shift: the shift of a
polynomial of largest degree has a new degree. Therefore

```text
dim(S+XS)=r+1,
S=G Q[X]_(<=r-1)                                    (5)
```

for a unique primitive integer G up to sign.

Here is an elementary proof of the second assertion, valid for any
k-dimensional polynomial space with growth k+1. Put
U=S intersect X^(-1)S. It has dimension k-1, and U+XU is contained
in S. Its dimension is at least k, so U+XU=S. Induction starting
with k=1 gives U=G Q[X]_(<=k-2), hence (5). Primitive integer
normalization is legitimate because S is rational.

The case rank B=0 is impossible under (4), since it would give XS
contained in S. The only alternative left by (4) is rank B=2.

For (5), deg G<=r+1 and the r shifts give the complete interval

```text
[GF]_j=0, r+2<=j<=3r.                                (6)
```

Let t be the order of vanishing of G at0 and put g=X^(-t)G.
The polynomial g is nonconstant: otherwise S contains a monomial,
which cannot belong to the sign-window kernel. Thus0<=t<=r.
If g(1)=0 put K=g and L=max(1,r-t). Otherwise put
K=(1-X)g and L=max(1,r+1-t). Set m=3r-t-1. In either case

```text
K integral, K(1)=0, K(0)!=0, deg K<=L+1,
[KF]_j=0 for L+2<=j<=m+1, m>=2L.                    (7)
```

For the second case, differencing (6) loses its first zero; the
definition of L charges that loss. Raising a zero allowance to1 only
discards an early equation. The length inequality follows directly
from r>=4 and0<=t<=r. Also m>=2r-1, so unbounded input levels give
unbounded prefix lengths.

This extracts the exact pair demanded by L805's algebraic argument.
It does **not** establish its two modular units, primitive weight or
ordered discrepancy budget. Even a height bound for some multiple of
G is not a bound for every primitive coefficient of G. When a supplied
q_i has a coefficient prime to p at its lowest possible position t,
Gauss's lemma does imply p does not divide g(0). No such coefficient
is automatic from rational dimension alone.

## Two-boundary closure is a genuine remaining case

An attempted continuation of (4) was to infer (5) without examining
rank B. It fails on an actual qualifying input with a quantitatively
short space. The example is a control of this implication, not a
counterexample to the universal selector or to an implication that
additionally assumes failure of every short full span.

Use the literal later window of
[[theory/g2_divergence/L803_actual_jump_height_separation/_index|L803]]:

```text
r=12287, N=24574=2r, p=23,
G=(1-X^8144)(1+X^16+X^32+X^48),
[GF]_j=0 for8193<=j<N, [GF]_N=-2.
```

It has an actual jump at N_1=24572, from complexity8191 to at least
16382. Its same-prime window ranks are r and r+1, and the complete
signed scan gives E_r<14630/250<r/10. These qualifications are
replayed from the literal signs. Put D[i,j]=[GF]_(N+i-j)/2 for
i>=j and0 otherwise, and let V have columns X^(1+j)G, 0<=j<r.
The complete convolution certificate gives

```text
M_r V=2D, D lower triangular, D[0,0]=-1.
```

Let d(X) be D's first-column polynomial and let J(X) be its integer
inverse modulo X^r. The full product dJ=1 modulo X^r is checked.
On this input ||J||_1=384. Thus every original column e_k gives

```text
q_k=2e_k-V D^(-1)M_r e_k, 0<=k<=2r,                 (8)
q_k in Lambda_r, q_k(1)=2, ||q_k||_infinity<=3074.
```

The height estimate is2+||G||_1||J||_1=2+8*384.
The operator in (8) is twice a projection onto ker M_r, so its
columns span the whole rational kernel. For

```text
S_0={q in ker_Q M_r:q(1)=0},
```

the differences q_k-q_0 span S_0 and have height at most6148.
Indeed, for any w in S_0, 2w=sum_k w_k(q_k-q_0). Hence S_0
has dimension r and admits an independent integral spanning family
at that height, below2^r.

The two explicit differences q_4-q_0 and q_(2r)-q_0 have

```text
(l,b)(q_4-q_0)=(0,4),
(l,b)(q_(2r)-q_0)=(2,2).                              (9)
```

The determinant is-8, so B has rank2 on S_0. Nevertheless (4) holds:
an admissible shift remains in the kernel by (2), and multiplication
by X preserves evaluation at1. Conversely, q and Xq can both lie in
S_0 only if the degree bound and first kernel equation give l(q)=b(q)=0.
Thus S_0 intersect X^(-1)S_0=T, dim(S_0+XS_0)=r+2, and S_0 is
not a single polynomial times a full interval of shifts.

The two actual polynomials in (9), their complete integer kernel
identities, the whole inverse product and its norm are checked. Formula
(8) certifies every member of the full family without sampling its
kernel equations: its proof is the exact operator identity M_r V=2D.

**Post-mortem.** Shift completion does supply a new last direction
when (4) fails. When (4) holds, the Toeplitz equations give two
boundaries; suppressing one is unjustified. The control (9) rules out
that suppression even with short integral spanning vectors and every
actual-window qualification. Its full kernel also has the small
escape q_0, so it does not show that a genuinely bad level can have
this two-boundary configuration. A successful inverse must use the
large integral quotient in that remaining case.

For S_0 itself, closure is automatic at every level, regardless of
the height of the missing direction. Repeating multiplication by
polynomials cannot leave the exact evaluation-zero space. Thus the
next attempt must construct an integral representative of the
evaluation quotient; more iterations of the same shift operation
cannot supply it.

## The evaluation image identifies an exact arithmetic cost

There is an elementary completion formula when the supplied space is
S_0. It makes the missing integer quantity explicit. For any full
r-by-(2r+1) integer M whose augmentation A=[M;ones] is also full,
let g_M,g_A be the gcds
of their maximal minors and D_M,D_A their largest absolute maximal
minors. Then

```text
{sum q_k:q in ker_Z M} = d Z, d=g_A/g_M.             (10)
```

To prove (10), project the integer column image of A onto the image
of M. This projection is onto, and its kernel is precisely
{0} times the evaluation image of ker_Z M. The indices in Z^(r+1)
and Z^r are g_A and g_M, respectively, by the image-content identity
proved in [[theory/g2_divergence/L802_integral_anchor_completion/_index|L802]].
Taking the quotient indices gives (10). If both matrices are full
modulo p, then p divides neither content, hence p does not divide d.

Suppose b_1,...,b_r are integral and span S_0 over Q, with heights H_i.
Choose a maximal minor of A attaining D_A. Solving on those columns
for right-hand side (0,...,0,d) gives a rational vector s with
Ms=0, sum s_k=d and

```text
||s||_infinity <= d D_M/D_A.
```

An integral vector z with that same sum exists by (10). The difference
z-s lies in S_0. Rounding its rational coordinates in the b_i, exactly
as in L802, gives an integral vector q with sum d and

```text
||q||_infinity <= R(M)+(1/2)sum_i H_i,
R(M)=(D_M/g_M)/(D_A/g_A).                            (11)
```

Together with the b_i it spans the whole rational kernel. This is a
last-direction bound with an integral representative supplied before
rounding. It is not an inference from covolume alone. If r>=4,
H_i<=2^r and R(M)<=2^(4r), the entire family has height at most
2^((9/2)r), and q itself escapes the same prime p.

Conversely, any integral q with Mq=0 and sum q_k=td, t!=0, gives

```text
R(M)<=(r+1)||q||_infinity/|t|.                       (12)
```

Choose r columns I attaining D_M. Multilinearity, applied to the
last column of the augmented matrix on I and one further column,
gives

```text
td det M_I = sum_(j not in I) q_j det [A_I,A_j].
```

There are r+1 summands. Taking absolute values proves (12).
Thus the ratio measures the cost of a nonzero evaluation up to a
polynomial factor and the rounding cost of the supplied sum-zero
space. It is independent of a chosen pivot chart. The short q in
(12) need not itself realize the exact generator d or escape p;
(11) supplies that generator when the sum-zero space is controlled.

**Attempted estimate and failure point.** Fullness modulo p only says
d is a p-unit. It gives no upper bound on d, or on R(M). Since
D_A/g_A>=1, the immediate estimate from (11) is only
R(M)<=D_M/g_M, the original common-minor bound; the failure in
[[theory/g2_divergence/L799_minor_content_height_separation/_index|L799]]
prevents treating that bound as a uniform supplier. Upper bounds for
both determinants do not give the missing lower bound for their
normalized ratio.

The all-witness lower bound in L803 gives a sharper scope check. At
its bad r=8191 level, the r height-one shifts span S_0. Applying (11)
there forces

```text
R(M)>2^(5r)-r/2.
```

Thus an all-level estimate for this exact ratio also fails. At its
later level in (8), every kernel sum is even and q_0 has sum2, so
d=2 exactly. Its checked height385 and (12) give

```text
R(M)<=12288*385=4730880 at r=12287.
```

This is an exact upper bound without enumerating maximal minors.
No assertion that such a drop occurs unboundedly for every source
follows from these two finite levels.

## Same-level consequence and remaining obligations

At an unbounded set of actual qualifying levels, either (3) with
H<=2^r or (11) with its stated budget supplies SM(b) at the single
rate c=9/2. Formula (11) also supplies SM(a). A successful use of (7)
must first check L805's modular units and complete budget at its newly
selected level; the original level is not silently reused.

For each fixed proposed realizer z, put A_z=-27(115z+154). The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|SM
consumer]] eventually has

```text
2^(21r+8)>(|A_z|+230)(2r+1)(2r+2)2^((9/2)r)243^(2r).
```

Indeed243<2^8 leaves an exponential factor2^(r/2+8) against a
fixed quadratic. Fullness and saturation provide the arbitrary-height
same-prime integral escape for SM(b); the displayed spanning members
need not themselves escape. The forcing, seed and realizer interfaces
retain their candidate author standing. Neither L683 nor an outside
height theorem is a premise here.

The universal occurrence implication has not moved. The direct field
lift is refuted, and the replacement completion and extraction steps
are proved from their stated inputs. The remaining deciding questions
are quantitative and must use the actual source:

- Supply the r short independent directions when shift completion is
  used; no product-of-heights theorem has supplied this input.
- At unbounded relevant levels, obtain completion or an exact prefix.
  For a supplied short S0, the division construction linked below
  proves this dichotomy. Mere shift closure alone does not.
- For an extracted prefix, control primitive weight and the first
  discrepancy, including its unit condition and every ordered
  inequality of L805. The constant unit is supplied in the S0 case
  by the division argument; an exact prefix alone does not give it.
- For evaluation-image completion, bound the normalized ratio R(M)
  at selected levels. A modular unit or a good real inverse alone
  does not bound this integer cost.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|division-at-one
argument]] settles the genuine bad two-boundary case when the supplied
space is all of S0: two integral quotients either complete the kernel
at height4r^3H^2, or force S0=G Q[X]_(degree<=r-1). At an actual
low-score jump the same argument proves that G(0) is a unit modulo
the qualifying prime. Thus the closed sum-zero case has an exact
L805 prefix with L=r,m=3r-1 and that constant unit. The short-space
supply, the first later discrepancy unit and its full quantitative
budget remain open. For a supplied space other than S0, the general
shift argument above retains its own scope and gaps.

The next useful discrimination concerns those remaining suppliers,
or a proved inter-level content estimate that supplies a later good
level without them. Another already-good control like(9) cannot
establish their universal occurrence. No new source family exclusion
or asymptotic counterexample follows.
