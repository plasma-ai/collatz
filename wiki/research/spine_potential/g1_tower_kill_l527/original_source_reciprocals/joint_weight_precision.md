---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/joint_weight_precision
desc: Exact local content of two prefix powers and the joint positive-weight price for ternary content and actual binary source precision.
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/joint_weight_precision

These are author deductions about the positive-weight repair in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]]. They do not supply a cofinal H1 estimate.

## Exact primewise content

Let U=aX+b and V=cX+d be primitive integer linear forms with
Delta=ad-bc nonzero. Let e>=1 and let A,B be coprime positive integers.
Write t=content(AU^e+BV^e). For a prime p put h=v_p(Delta).

If h=0, then v_p(t)=0. Indeed evaluating the homogeneous polynomial on
the two primitive vectors (-b,a) and (-d,c), modulo p, would force both
weights to vanish modulo p if all coefficients vanished. If h>0 but one
weight is divisible by p, the other weight and its primitive power remain
nonzero modulo p, so again v_p(t)=0.

Suppose h>0 and both weights are p-adic units. If a is a unit, c is also
a unit, and

\[
v_p(t)=\min\{v_p(Aa^e+Bc^e),\ h+v_p(e)\}.                 \tag{1}
\]

If a is not a unit, b,d are units, and instead

\[
v_p(t)=\min\{v_p(Ab^e+Bd^e),\ h+v_p(e)\}.                 \tag{2}
\]

For (1), change variable over the local integer ring to Y=X+b/a and
write V=c(Y+delta), where delta=Delta/(ac). This invertible translation
preserves the coefficient ideal. The coefficient of Y^e is
Aa^e+Bc^e; the other coefficient orders have minimum

\[
\min_{1\le j\le e}\bigl(v_p\binom ej+jh\bigr)=h+v_p(e).
\]

The j=1 term attains the right side. For every j, the identity
j binom(e,j)=e binom(e-1,j-1) gives
v_p binom(e,j)>=v_p(e)-v_p(j), and (j-1)h>=v_p(j).
This proves the reverse inequality. Swapping the two homogeneous
coordinates gives (2).

Consequently t is supported only at primes dividing Delta, with
v_p(t)<=v_p(Delta)+v_p(e) there. Equivalently,

\[
t\mid |\Delta|\prod_{p\mid\Delta}p^{v_p(e)}.              \tag{3}
\]

For noncoprime weights, first divide A,B by their gcd and multiply the
resulting content by that gcd. This gives the full content, not merely
the weaker directional-derivative divisor e Delta.

## One fixed integer and both congruences

Use adjacent complete original prefixes as in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]]:

\[
U(M)=2^N n,\qquad V(M)=2^{N+K}m,
\]

where M,n,m are positive integers, n,m are odd, K>0, and the coefficients
of U,V are nonnegative. Let e>=2 be even, put
u=U(1)^e, v=V(1)^e, and choose

\[
q=3^L,\quad 0\le L\le\min(v_3(a),v_3(c)).
\]

When L>0 the constants b,d are units at three. The condition that
q divides the entire polynomial is

\[
A\equiv xB\pmod q,\qquad x=-d^e(b^e)^{-1}\pmod q.        \tag{4}
\]

To demand r additional binary source bits, impose

\[
A\equiv yB\pmod {2^r},\qquad
y=-2^{eK}m^e(n^e)^{-1}\pmod {2^r}.                       \tag{5}
\]

This uses the actual quotients of the same integer M. It does not follow
from a formal or rational envelope. The Chinese remainder theorem turns
(4)-(5) into A=zB modulo Q=q 2^r. The exact raw norm minimum is

\[
\mathcal H(Q,z;u,v)=
\min_{A,B\ge1,\ A\equiv zB\ (Q)}(uA+vB),                \tag{6}
\]

computed by the signed floor-sum formula in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]].
For any feasible pair, with H=uA+vB, t the full coefficient content and
G=(AU^e+BV^e)/t, the guaranteed gain is

\[
\gamma=N+\frac{\log_2 Q-\log_2 H}{e}\le
\eta(G)=\frac{v_2(G(M))-\log_2\|G\|_1}{e}.                \tag{7}
\]

To check (7), binary content cancels exactly between valuation and norm:
e eta=v_2((AU^e+BV^e)(M))+log2(out_2(t))-log2 H.
The first term is at least eN+r and out_2(t) is divisible by q.
Neither the minimum (6) nor the requested congruences assert equality:
extra content and extra source precision are measured afterward.

## The exact positive coin identity

Put h=gcd(n,m) and

\[
\alpha=(n/h)^e,\qquad \beta=2^{eK}(m/h)^e.
\]

Then gcd(alpha,beta)=gcd(alpha,Q)=1. For L>0, n and m are units at
three, which proves the second assertion; for L=0 only their oddness
is needed. The combined congruence is exactly

\[
\alpha A+\beta B=Q\ell,\qquad \ell\in\mathbb Z_{\ge1}.  \tag{8}
\]

Indeed n^e A+2^(eK)m^e B is the raw source value divided by 2^(eN).
Modulo q it vanishes precisely when the constant coefficient in (4)
does, since 2 is invertible there. Dividing by h^e is valid modulo Q.
Positivity, rather than a density or a lattice-volume estimate, gives
ell>=1.

Let the prefix poles be Q_i=b/a and Q_j=d/c, so Q_j>Q_i>=0, and set

\[
\xi_i=\frac{U(M)}{U(1)}=\frac{M+Q_i}{1+Q_i},\qquad
\xi_j=\frac{V(M)}{V(1)}=\frac{M+Q_j}{1+Q_j}.
\]

Since M>=1, xi_i>=xi_j. Therefore u/alpha<=v/beta, and (8) gives

\[
\frac H Q\ge\frac u\alpha\ell\ge\frac u\alpha,
\qquad \gamma\le\log_2(\xi_i/h).                         \tag{9}
\]

This ceiling concerns the guaranteed congruence gain. Extra odd content
may raise the actual eta. Independently, positivity gives the exact
full-primitive bound

\[
2^{e\eta(G)}\le\frac{G(M)}{\|G\|_1}
=\frac{A U(M)^e+B V(M)^e}{Au+Bv}\le\xi_i^e.              \tag{10}
\]

The equalities and inequalities retain full content and one fixed source.
They do not exclude H1 by themselves.

## Precision escalation at a fixed pair saturates the ceiling

If Q>alpha beta, choose the unique B in {1,...,alpha} such that
beta B=Q modulo alpha, and set

\[
A=(Q-\beta B)/\alpha.
\]

Then A,B are positive and ell=1 in (8). The exact error in the weighted
price is

\[
\frac H Q-\frac u\alpha
=\frac B Q\left(v-\frac{u\beta}{\alpha}\right)
\in\left[0,\frac\alpha Q
          \left(v-\frac{u\beta}{\alpha}\right)\right].    \tag{11}
\]

Fixing q, e and the prefix pair and letting r tend to infinity makes the
guaranteed gamma tend to log2(xi_i/h). The minimum (6) has the same limit,
by (9) and this explicit upper witness. This is an exact saturation
statement, not just the general bound eta<=log2 M.

If h=1, the raw source value for the explicit ell=1 construction is
2^(eN+r)q. The coefficient content divides this value, and its odd part
is already divisible by q; hence its odd part is exactly q. There are
exactly eN+r raw binary source bits. Thus eta=gamma on this construction,
and the supremum of the full primitive gain over positive weights at
this fixed pair is log2 xi_i. For M>1 and Q_j>Q_i it is approached from
below. For M=1, the construction attains gain zero.

This explains why increasing evaluated precision can produce impressive
finite gains without using H1. The cofinal question is about changing
complete prefixes of the same M and an independent orbit-driven estimate,
not about sending r to infinity at one fixed pair.

## Finite full-source checks

The literal Unit fixture has depths (6,7,8,9), three complete E gaps,
M=497502103, N=(0,8,17,27), S=(0,6,13,21),
B_prefix=(0,1,2443,16159595). The complete Core-one and source-seven data
are retained in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]]. Each finite fixture is replayed
from its one original integer; the source values are not selected anew
for the weight comparisons.

For the last Core-one pair and e=2,L=47, the r=0 minimum is the retained
diagonal polynomial with eta about 2.61954. The exact joint minimum at
r=100 has primitive source valuation 278, eta about 32.88554, and a
largest full-pole residue of 235 bits. The explicit unit-coin construction
at r=588 has eta about 136.900889 and a largest residue of 511 bits;
it is approaching the fixed-source ceiling, not a cofinal gain. Every
tested source-seven candidate satisfies eta<=0 at its actual bank M=1.

The local-content identities were tested for six different primitive
form pairs, e in {1,2,3,4,6,8,9,10}, weights 1 through 8, and primes
2,3,5,7,11, including p dividing e. The joint cone and unit-coin tests
gave 33 complete reciprocal lifts. They checked actual coefficient gcd,
source valuation, both congruences, (8)-(11), and the complete residue
vector by both rational residues and all-prime integer-pole clearing.
There were 18111 direct explicit checks and 81 floor-sum checks; none
is disabled by optimized Python.

For each primitive G and all original poles Q_j, the reproducible lift is

\[
r_j=\frac{G(-Q_j)}{\prod_{h\ne j}(Q_h-Q_j)},\quad
C=\operatorname{lcm}_j\operatorname{den}(r_j),\quad
c_j=Cr_j/\gcd_h(Cr_h).
\]

Its source image is exactly sum_j c_j/(M+Q_j); the common multiplier,
primitive residue gcd, ordinary norm and actual value all remain charged.

The local content identities also hold on the signed and quinary control
fixtures. No positive-bank inequality is transported to the signed bank,
and no H1 conclusion is made for either control cycle. The source-seven
old determinant is still 9(M-1)/512 and has its actual root. These
positive numerators do not alter that old identity. No finite realizers
or two-adic limits have been substituted for one infinite integer orbit.

## Remaining link

Equations (1)-(11) replace separate content and precision guesses by an
exact optimizer and an exact source-conditioned ceiling. What remains
is a cofinal estimate on the literal prefix-dependent congruences and
their paid norms under H1. The finite source-aware constructions do not
give it. Signed cross terms are treated separately in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_quadratics|positive quadratic cross terms]]; they enlarge the coefficient class but
must pay their own conductor and full original-source lift.
