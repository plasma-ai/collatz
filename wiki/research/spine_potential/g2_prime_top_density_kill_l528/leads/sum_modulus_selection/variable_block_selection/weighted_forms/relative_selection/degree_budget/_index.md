---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget
title: Simultaneous selection with the actual pair degree
desc: |
  Actual-degree clearing enlarges the weighted forcing budget. A
  simultaneous polynomial repair avoids a large primitive constant
  relation, but its required scalar coordinates are not supplied for
  the actual bounded span. Uniform integral selection remains open.
tags: []
sources: []
created: 2026-10-21T12:18:19Z
updated: 2026-10-21T12:18:19Z
---

# Simultaneous selection with the actual pair degree

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evaluation_content|evaluation_content]]: A literal normal 63-bit prefix forces an extra factor five in the
full seed-line evaluation lattice. This defeats prime-support-only
denominator clearing; it does not refute a bounded simultaneous
lift for an actual infinite positive source.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evidence/_index|evidence/]]: Checks actual-degree integer clearing, prime-three relative division,
primitive constant relations and their polynomial repair, the failed
physical-denominator substitution, and an exceptional-prime literal
normal prefix.

***

**Standing.** Author investigation by Plasma AI. The consumer, modular
inverse identity, and scoped operation results below are proved. They
do not construct the uniformly short escaping form. No independent
examination, additional source exclusion, or solution of P5 is claimed.

The target is the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|actual simultaneous quotient selection]].
The change in the consumer is useful because a joint root quotient has
lower degree. Its denominator need not be cleared at the original
maximum degree. The resulting allowance is larger, including for the
retained three-jet control, while the decisive integral construction
remains missing.

## Fixed source and the enlarged consumer

Fix one hypothetical infinite positive literal source, with
0 mapped to 222, 1 mapped to 322, anchor Z=y+1, each prescribed
individual depth equal to the actual valuation, and one even shortcut
step after each depth. Put

~~~text
S_j=sum_(i<j)eta_i, b_j=(2/3)^S_j, F=sum b_j X^j,
x=512/729, C=729X-512, A=217-128Z_0, F_2(x)=A/217.
~~~

The source and A remain fixed as the level varies. The real and
2-adic sums are not identified. At an aligned normal index s, use

~~~text
r=ceil((2s-1)/3), N=3r+1, d=2r, n=d+1,
a=d+ceil(r/2), m=min_(0<=k<=d)(S_(a-k)-S_(d-k)),
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m],
Q_u=sum L_k u_k X^k, P_u=trunc_d(Q_u F),
Lambda={u in Z^n:ord(Q_u F-P_u)>=N},
H_p=n^(4p)3^(pr),
U_p=span_Q{R(u):u in Lambda, ||u||_infinity<=H_p},
R(u)=(Q_u,P_u).                                      (1)
~~~

Each U_p uses all bounded integral generators.
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777
provides unbounded normal indices for the fixed actual source]].
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778
provides the centered integer lift, numerator clearing and valuation]].
[[theory/g2_divergence/L783_weighted_root_division/_index|L783
provides joint integral division by C with norm contraction 217]].
These inputs retain author tier 0.

Let a nonzero pair in (1) have actual degree
D=max(deg Q_u,deg P_u)<=d. Keep the same center and factors L_k,
padding the coordinates by zeros. Define

~~~text
I_D(u)=729^D[AQ_u(x)-217P_u(x)] in Z.
~~~

The centered remainder has valuation at least 9N+S_a. Since 729
is odd, the proof is unchanged when its power is D. If I_D is
nonzero, J_D=I_D/2^S_a is an integer and

~~~text
v_2(J_D)>=27r+9,
|J_D| <= (|A|+217)n(n+1)729^D
                [3^(S_a-m)/2^S_a] ||u||_infinity,
3^(S_a-m)/2^S_a <= (3/2)^(2r).                       (2)
~~~

The first inequality is the original order estimate applied to the
same centered integer vector. The second follows from the separate
coefficient bounds for Q and its truncated numerator. In particular,
for any fixed constants K>0 and c>=0, every pair satisfying

~~~text
||u||_infinity <= K n^c 729^(d-D) H_4                (3)
~~~

has I_D=0 for all sufficiently large r, uniformly over D and all
such pairs. Indeed, the upper bound for |J_D| divided by its required
nonzero lower bound is at most

~~~text
(|A|+217)K n^(17+c)(n+1)/512 * (3^18/2^29)^r -> 0.  (4)
~~~

The exact strict comparison is 3^18=387420489<536870912=2^29.
The threshold depends on the fixed A,K,c. It is not uniform over
changing positive finite-cylinder anchors.

Under the hypothetical forcing line, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/_index|first-useful-jet argument]]
gives 1<=e<r/8 and rational escape after e joint divisions inside
U_2. A sufficient integral supplier can now have the form

~~~text
u in Lambda, R(u) in U_2, C^e divides both entries of R(u),
||u|| <= K n^c H_2^2 kappa^e,
A(Q_u/C^e)(x)-217(P_u/C^e)(x) != 0,                 (5)
~~~

where any fixed 1<=kappa<=217*729=158193 is permitted. L783 gives an
integer quotient v in the same centered lattice, of degree D<=d-e,
and norm at most K n^c H_4(kappa/217)^e. Equations (2)--(4)
then pay this norm because

~~~text
729^D (kappa/217)^e <= 729^d.                       (6)
~~~

Thus (5) at unbounded aligned normal levels of this fixed actual
source would close the local exclusion. The candidate kappa=3211
fits (6). This is a sufficient bound, not an estimate proved for
fraction-free elimination, a chosen basis, or the full U_2.

This consumer does not require the quotient to lie in the original
H_4 box or its rational span. Its actual integer, degree and
valuation are paid directly. It uses no original SM hypothesis:
the actual full, untrapped 5-or-23 jumps and E_r<r/10 remain
necessary whenever that different consumer is invoked. The
implication to the remaining full P5 decomposition is additional work.

## Prime-three relative division spends the same degree allowance

There is an exact integral operation behind a proposed relative
division. Write Y=2X and K(Y)=729Y-1024=2C(X). For ell>=1,
q=3^ell and h=ceil(ell/6), take integer residues

~~~text
B_j=(-1)^e binom(e+j-1,j)729^j1024^(-e-j) mod q,
B(Y)=sum_(j=0..h-1) B_j Y^j.
~~~

The inverse of 1024 is taken modulo q. The omitted inverse
coefficients are divisible by 3^(6h). Consequently

~~~text
B(Y)K(Y)^e+qD(Y)=1, D in Z[Y],
deg B<=h-1, deg D<=h+e-1.                           (7)
~~~

Suppose V is an integral centered order-N pair of degree at most
D_0-e, and K^e V is in the rational span of integral pairs R_i
of degree at most D_0 and coordinate norms at most H. Assume each
R_i evaluates on the fixed line and D_0+h-1<=d. Multiplication
by Y is integral in the same centered coordinates and has norm at
most three. By (7), D(Y)V is an integral lift of V/q modulo the
span of Y^j R_i, 0<=j<h. If k independent such generators span
that correction space, rounding their real coefficients as in the
relative quotient proof supplies an integral order-N pair W with

~~~text
I_d(W)=I_d(V)/q,
||W|| <= ||V||/q+(k/2)3^(h-1)H.                    (8)
~~~

The assumption about degree-D_0 generators is substantive: a
low-degree combination of higher-degree generators does not supply
it. The identity proves class membership before rounding.

However, the possible division gain satisfies

~~~text
q<=729^h<=729^(h-1+e)<=729^(d-D_0+e).                (9)
~~~

The last quantity is already a lower bound for the degree allowance
of the original V in (3). In particular, if the bound (8) certifies
that W lies in H_4,
then V itself was already in the corresponding budget (3).
The operation is valid but gives no additional forcing power here.
Keeping degree fixed while increasing ell would violate the
explicit degree condition in (7).

On the retained e=3,h_0=32 Hermite control, using the determinant
functional of B_1, relative division by 3^186 gives a 313-bit
output. Its 608-bit input has actual degree
109, and the direct budget (3) has 879 bits. The input is already
admitted. Four-jet controls still fail that enlarged norm budget:

| e | h_0 | r | actual degree | primitive norm bits | budget (3), K=1,c=0, bits |
|---|---|---|---|---|---|
| 3 | 32 | 71 | 109 | 608 | 879 |
| 3 | 64 | 135 | 205 | 1216 | 1604 |
| 4 | 32 | 73 | 113 | 914 | 892 |
| 4 | 64 | 137 | 209 | 1826 | 1617 |
| 4 | 128 | 265 | 401 | 3652 | 3052 |
| 8 | 32 | 81 | 129 | 2140 | 945 |

These are the specified primitive rays, not minima over all forms.
They do not disprove (3), (5), or a different consumer.

## All constant relations can fail while a polynomial shift repairs them

This control tests simultaneous cancellation before trying to bound it.
Take odd r, s=(3r+1)/2, and a source whose only one is at s-1.
The relevant prefix has F=(3-X^s)/(3(1-X)). Its normal pair is

~~~text
B_1=(3(1-X),3-X^s),
B_2=(2X^s-3,-3 sum_(j=0..s-1)X^j),
det(B_1,B_2)=2X^(2s).                               (10)
~~~

The centered factors are three through k=r and two afterwards.
All degree-admissible shifts of B_1 and B_2 have centered norm
one and span the full order space. In particular, the actual U_2
on this prefix is full. The following selected constant span is an
operation control, not that U_2 under an actual seed.

Let e>=3, 8e<r, H=H_2 and
M=floor(H/(4*3211^e)). Write K=2C and set

~~~text
alpha_0=M,
alpha_i=M K^i-K^(i-1),             1<=i<e,
alpha_e=-K^(e-1),
R_i=alpha_i B_1+K^e X^i B_2,       0<=i<=e.          (11)
~~~

For sufficiently large r at fixed e, these and their first K
shifts have degree at most d and centered norm at most H.
Indeed, multiplication by K costs at most 3211; the unshifted
norms are at most (M+1)3211^(e-1)+3211^e. The sufficient
condition H>=8*3211^(e+1) bounds that by H/(2*3211).
Their orders are N. At x they lie on the line of B_1.

For a constant rational combination sum c_i R_i to be a joint
C^e root, it is necessary and sufficient that
sum c_i alpha_i=0. The latter polynomial has degree below e,
and Q_(B_1)(x) is nonzero, so congruence modulo C^e is equality.
Its coefficients in powers of K give

~~~text
c_i=M^i c_0,                  0<=i<=e.              (12)
~~~

Thus every nonzero constant relation is on the same rational ray.
Its primitive centered quotient after joint division and full
scalar normalization is

~~~text
G(X)B_2, G(X)=sum_(i=0..e) M^i X^i,
degree=s+e, norm=M^e.                               (13)
~~~

The isolated high denominator coordinates are exactly the
coefficients of G, including its constant one. Hence the vector
is primitive and its norm cannot be reduced by scalar division.
It escapes the line of B_1 because G(x)>0.

For fixed e=4 the ratio of M^4 to the budget
729^(d-s-4)H_4 tends to infinity along odd r. Once M>=H_2/
(8*3211^4), that ratio is bounded below by a positive fixed
constant times n^16 3^r. Exact finite checks give

| r | e | largest input norm bits | primitive quotient bits | actual-degree budget bits |
|---|---|---|---|---|
| 65 | 4 | 248 | 855 | 791 |
| 129 | 4 | 458 | 1698 | 1517 |

This rules out the proposed constant-relation supplier on this
selected family even after all its constant generators and all
scalar content are used. It does not rule out polynomial shifts.
In fact the same inputs have the exact simultaneous repair

~~~text
M R_1+R_0-M K R_0=K^e[1+M(X-K)]B_2.                 (14)
~~~

All three input rows R_1,R_0,K R_0 are within H_2. Joint
division by C^e and the explicitly common factor 2^e gives
[1+M(X-K)]B_2. Its norm is 1457M, its degree is s+1, and
its value escapes since 1+M(x-K(x))=1+Mx>0. At the two
displayed levels its norms have 225 and 435 bits, respectively,
within H_4.

The polynomial module generated by (11) has precisely C^e as
its extra determinant factor, up to units. For example the scalar
minors from rows 0,1 and 0,2 are

~~~text
g_1=1+M(X-K), g_2=(X+K)g_1-X.
~~~

They are coprime because g_1(0)=1+1024M is nonzero. Combining
this with (10) proves the assertion. This algebraic fact does not
identify the selected constant span with a full degree slice.

## Where the bilinear repair still fails on the actual problem

Formula (14) uses small scalar coordinates alpha_i in a known
normal pair. More generally, a representation
R_i=alpha_i B_1+C^e beta_i B_2 gives

~~~text
(alpha_0 R_1-alpha_1 R_0)/C^e
       =(alpha_0 beta_1-alpha_1 beta_0)B_2.          (15)
~~~

This would be a useful simultaneous supplier if the same construction
paid integral alpha_i, their degrees, their norms, and a nonzero
right-hand evaluation. No such coordinate theorem is proved for
the actual all-bounded U_2. Rational row reduction does not supply
it, and compressing to two minimal rows can encounter the retained
normal-plane height obstruction.

Substituting the physical denominators Q_i for these unknown
coordinates is an exact but unusable repair. It gives

~~~text
Q_0 R_1-Q_1 R_0=(0,det(R_0,R_1)).                   (16)
~~~

On (11), its quotient by C^e is
(0,2^(e+1)X^N g_1), of degree N+1>d-e. A nonzero pair
with first component zero and order N necessarily has degree at
least N. Dividing away X^N removes its order. Thus the attempted
replacement fails the degree/order interface before asymptotic
height is considered. This is not a failure of the rational
first-useful-jet argument.

The alternative
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evaluation_content|common-evaluation-divisor attempt]]
tests whether simultaneous integral normalization could remove the
large inverse denominators. Its source-only prime-support shortcut
fails on a literal normal prefix. A prime-aware bounded integral
lift remains unproved; a finite-field image alone is not that lift.

## Remaining implication and post-mortem

The actual-degree consumer is proved and admits some forms previously
outside the fixed H_4 box. Prime-three relative division does not
add a separate gain. Constant cancellation has an explicit primitive
four-jet cost failure; a simultaneous polynomial shift repairs the
same family. The attempted general bilinear construction then stops
at its scalar coordinates: using physical denominators loses degree,
while obtaining suitable coordinates by elimination has no paid
uniform integral height.

Accordingly (5), or another escaping pair satisfying (3), remains
the deciding construction at unbounded normal levels of the same
fixed actual source. The useful unresolved alternative is an
integral simultaneous factorization that keeps the degree freedom
and charges ambient height globally. It must supply the scalar
coordinates in (15), or avoid them, with every denominator and
the nonzero quotient value controlled. No credible bound for that
operation is asserted here. The full-kernel height route remains
an alternative at its stated open step.

The [evidence](evidence/_index.md) retains the identities, actual
degrees, scalar contents, finite literal realizers and wrong-relation
controls. The unbounded consumer and the constant-relation
counterfamily follow from the displayed proofs, not from finite
extrapolation.
