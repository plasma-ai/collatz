---
name: research/spine_potential/g1_tower_kill_l527/positive_source/moments
desc: Positive finite-source Gram projections exclude positive roots but need an arithmetic bound on their primitive height.
tags: []
sources: []
created: 2026-10-27T08:16:24Z
updated: 2026-12-04T02:12:50Z
---

# research/spine_potential/g1_tower_kill_l527/positive_source/moments

All results here are author-derived. L527 remains open, with tending
depth at every sufficiently late pd time. Fix one original positive
chart bank Y=x_0+1 throughout. Group every complete even run, including
shallow stretches, to write

    f(q)=sum_(i>=0) c_i q^(s_i),
    c_i=2^e_i (2^g_i-1),   0<=s_0<s_1<...,
    f(2/3)=-Y in Q_2.

Here e_i counts the earlier even letters. The dyadic orders
T_i=e_i+s_i strictly increase. No real convergence is needed for the
finite construction below. A formal tape supplies only the two-adic
source; its varying finite positive realizers are never one infinite
integer trajectory.

## Root-free construction on every finite source

For L>=n+1, n>=1, put t_i=(2/3)^s_i, w_i=c_i t_i for i<L, and
F_L=sum w_i. Choose a rational center a. With indices 0<=j,k<n define

    B_jk(a)=sum_i w_i (t_i-a)^2 t_i^(j+k),
    v_j(a)=sum_i w_i (t_i-a) t_i^j,
    r(a)=v(a)^t B(a)^(-1) v(a),   R(a)=F_L-r(a).

Except for the explicit interpolation case discussed below, B is positive
definite: a polynomial of degree at most n-1 cannot vanish at all the
at least n surviving distinct nodes. Completing the square gives

    R(a)=min_(deg p<=n-1) sum_i w_i [1-(t_i-a)p(t_i)]^2,
    0<=r(a)<=F_L.

For a away from the nodes, R>0. If a is a node and L=n+1, polynomial
interpolation gives R=w_at_a exactly; B is still positive definite.
Write r=A/B0 in lowest terms, with B0>0 and A>=0. Then

    P(Z)=B0 Z+A

is primitive and has no positive real root. In particular P(Y)>0 at
every positive integer bank, independently of a prime-character guard.
This is a useful nonvanishing construction, not a useful-height theorem.

The complete source supplies

    v_2(Y+F_L)=T_L,
    Y+r(a)=(Y+F_L)-R(a).

Thus a certified primitive order is

    V=v_2(B0)+min(T_L,v_2(R(a))).

It is exact when the two orders differ. At equality, extend the *same*
source prefix to certify any extra cancellation; do not credit it for
free. The closing certificate is

    Y >= 2^V/(A+B0).

Every moment, full rational inverse, denominator and image gcd is
included in A+B0. No coefficient norm is silently replaced by an image
norm from another construction.

## Exact zero-center obstruction

[[theory/g1_tower/L3595_positive_zero_center_cost/_index|L3595 computes the primitive order and the surviving ternary denominator]].
For power-of-two source coefficients, the primitive order is e_n+s_n,
the denominator contains 3^s_(L-1), and the gain tends to zero on every
tending gap-one source, uniformly over L>=n+1. The conclusion does not
cover nonzero centers, arbitrary functionals or coefficients divisible by 3.

## Center repairs, including their complete arithmetic price

Let A_n be the full moment matrix. The center's Gram determinant is

    det B(a)=det A_n * u(a)^t A_n^(-1) u(a),
    u(a)=(1,a,...,a^n)^t.

Moving a to a dyadic unit can increase v_2(R), but the original-prefix
tail T_L still caps the order unless it cancels with R. At a node and
L=n+1, r=F_L-w_at_a, so the apparent cheap case is simply a partial
source sum. Such a case creates no new acceleration.

The first test uses n=1,2,3,4,6 and L=n+1 or 2n+2, six centers
0,1,-1,t_last,1+t_last,1-t_last, and complete sources from the ramp,
the retained curved H1 word with shallow bursts, plus seeds 27 and 7,
the minus-map seed 5 and multiplier-five seed 7. All 360 exact Schur
residual, complete-source, primitive-order and control checks pass.
The least costly positive gains in these tests are node interpolation
and hence old partial sums. For the ramp at (n,L)=(6,14), center -1
has order 131 but height about 5798.11 bits; its gain is about -5667.11.
These displayed logarithms are diagnostics of exact rational rows,
not certified asymptotic estimates.

The odd-content repair uses primes dividing 3^(s_j-s_i)-2^(s_j-s_i).
At each prime it chooses an actual colliding node residue, combines the
congruences with a=3 modulo 4, and reconstructs rational centers by an
exact two-dimensional lattice reduction. Both integer representatives
and short rational representatives are evaluated with full clearing and
gcd. All 288 tested centers on n=2,3,4 ramp and curved cuts have negative
gain. The best tested ramp n=2 center is -953/1157: precision 9, height
about 67.41 bits. Local collision divisors do not pay the reconstruction
height in this test. This finite failure does not refute every CRT choice.

The dyadic repair solves, in both projective charts,

    (Y+F_L) det B(a)-det A_n=0 modulo powers of two.

For formal sources Y here denotes its fixed Q_2 value; a sufficiently
long complete prefix fixes every polynomial congruence used after
removing its scalar content. Source stability is checked explicitly.
Singular solutions are represented as whole discs r+2^k Z_2. A disc
is accepted only when *every* coefficient after substitution has the
required order; this avoids exponential enumeration of duplicate lifts.
Both integral a and the reciprocal chart 1/a even are covered.

For all six tested ramp cuts and all six curved cuts (n=1,2,3,
L=n+1 or 2n+2), the projective center equation has no Q_2 solution:
each chart is excluded by a finite congruence of at most 32 bits after
content removal. These are exact fixed-cut conclusions, not a statement
about all growing cuts. On seed 27, the n=2,L=6 equation instead has two
Hensel branches: at order 64 their derivative orders are 6, so ordinary
simple-root lifting after the paid scale applies. Their cheap rational
representatives give primitive orders 84 through 86 but heights above
298 bits. In the whole 91-row reconstruction test, no positive gain is
produced. Lifting the raw numerator must pay the Gram denominator as
well as the rational center; raw polynomial order alone is insufficient.

## Releasing the one-center constraint

A general rational functional beta=(beta_0,...,beta_n), beta_0!=0,
replaces u(a). Define

    D(beta)=beta^t A_n^(-1) beta,
    r(beta)=F_L-beta_0^2/D(beta).

Weighted Cauchy--Schwarz gives D(beta)F_L>=beta_0^2, hence r(beta)>=0.
This keeps the nonpositive-root guard, but the dependence on beta is
quadratic instead of the degree-2n one-center substitution. All clearing
and full gcd are again taken *after* evaluating the complete quadratic
pair. This is a concrete enlargement of the family, not an assertion
that its primitive height is controlled.

The first bounded-functional test uses beta_0=1 and every other entry
in {-1,0,1}, on n=2,3,4 with both cut lengths, and n=6,L=7. It checks
2889 complete pairs on ramp, curved and seed-27 sources, and uses a
longer exact source to pay any extra value order. Every tested gain is
negative. Thus releasing the center restriction alone does not give the
supplier, and the bounded-coordinate guess has failed its first test.

The source-weighted reduction and its full-image repair are developed in
[[research/spine_potential/g1_tower_kill_l527/positive_source/quadratic_image|the quadratic image argument]]. At a full interpolation cut the
metric is exactly sum w_i z_i^2, and the image numerator is the weighted
variance sum w_i w_j(z_i-z_j)^2. Its tested dyadic-congruence reductions
do not control the optimum. In fact, once beta has five coordinates,
Meyer's published theorem gives every rational r in [0,F), with the
endpoint F obtained by admitting beta_0=0. Thus the unrestricted family
has exactly an interval of affine images; growing rank alone supplies
no further restriction. The paid primitive optimization is a
two-dimensional source-congruence problem, with a sharp ceiling Y and
limit Y on one actual positive integer source. The open bound must use
the H1 reset coefficients. This is an exact representation interface,
not an impossibility theorem for the family or a cofinal height bound.

## Whole-target consequence and controls

If, on every one-integer H1 source, the fully paid family supplied
cofinal unbounded 2^V/(A+B0), the displayed integer inequality would
contradict the fixed Y and prove L527. As an H1-only universal supplier
this is equivalent to L527 by contradiction and vacuity; no strictly
weaker K claim or referee confirmation is asserted. The proposed tool
acting on the equivalent form is the explicit positive quadratic Gram
pair with source-dependent local reduction and primitive normalization.

The plus sign is indispensable to the nonpositive-root guard. For 3x-1
the compatible form is B0 Y-A, whose root is nonnegative; its cycles
are not excluded. For multiplier five theta=2/5 and Y=3x+1: all
denominators and the chart congruence are recomputed, and the zero-center
cost uses log2 5. The cyclic controls keep their actual positive seed;
the seed-seven original determinant remains 9(u-7)/4096. No family of
finite realizers, rational poles or compatible two-adic lifts supplies
the one ordinary integer needed for the cofinal contradiction.

The reciprocal route's independent first-face obstruction is
[[research/spine_potential/g1_tower_kill_l527/positive_source/reciprocal_budget|the reciprocal budget argument]]. The
[[research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive-source supplier sketch]]
records the remaining arithmetic bound. These finite moment identities do not
require a normalized-carry ceiling or a comparison with a different coefficient
norm. No new whole-H1 case has been excluded here.
