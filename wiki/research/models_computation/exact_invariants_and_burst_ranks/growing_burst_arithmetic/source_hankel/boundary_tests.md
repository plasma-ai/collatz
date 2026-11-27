---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/boundary_tests
title: "Native boundary repairs and their exact failure points"
desc: "Native boundary models, repeat charges, decoder counterexamples and the limits of positive products."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T19:52:10Z
---

# Native boundary repairs and their exact failure points

***

These tests concern the bounded class e_i=1, k_i in {2,3}, unless an
arbitrary conductor or another affine constant is explicitly named. They
locate failures of particular implications, not a refutation of native
positive-source separation. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|full sketch]]
keeps that gap distinct from its finite calibrations.

## The two-place recipient and its missing second action

Let a_j=sum_{i=1}^j(k_i+1), K_j=sum_{i<j}k_i. The inverse value is

\[
v(w)=-\sum_{j\ge0}2^{a_j}3^{-K_{j+1}}\quad\hbox{in }\mathbb Q_2.
\]

Its value is odd. It realizes one infinite native positive orbit precisely
when it is one positive ordinary integer: the recurrence then yields positive
odd cofactors at all levels and all exact conductors. Finite integral residues
at each level are insufficient.

The same positive summands define a real tail rho_0 with
1/11<=rho_0<=1. In (R x Q_2)/diagonal Z[1/2], consider
P(w)=[(rho_0,-v(w))]. If v(w) is an ordinary integer, its representative
on the leaf with second coordinate zero is (v(w)+rho_0,0).
Conversely, such a representative forces v(w) in Z[1/2] intersect Z_2=Z.
Positivity is essential: the desired leaf has first coordinate positive;
negative integers and nonintegral rationals are not the target.

For the periodic all-three tape rho=1/11 and v=-1/11, so P is a
nonzero torsion point of order eleven. It is not the origin. A diagonal
rational is killed in this quotient only if it is dyadic. The negative
all-two integer point v=-1, rho=1 does give the origin.

In original coordinates the completion c=1+2^{k_0}rho lies in
I=[19/11,5] and its inverse branches are

\[
f_2(c)=(5+8c)/9,\qquad f_3(c)=(19+16c)/27.
\]

Their images [23/11,5] and [19/11,11/3] overlap and cover I. Thus
the real attractor is an interval, and no real Cantor gap supplies separation.
The matching two-adic itinerary is the restriction still needing proof.

Global invariance under a second fixed scalar fails. For the all-three
point, multiplication by two fails membership, multiplication by three
passes, and multiplication by nine fails. Multiplication by three fails on
the periodic (2,3) point with rho=43/115. Exact periodic tests also refute
global invariance under 1/2, 9/8, 27/16, 9/16 and 27/8.
The membership check follows the rational native recurrence with its exact
valuations in the bounded interval; fixed odd denominator makes exit or
repetition decisive. These are rational torsion counterexamples to graph
invariance, not positive integer counterexamples to separation.

Deleting an initial odd step of a k=3 burst gives a legal partial branch;
it is still label-dependent. A k=2 burst does not allow the same move.
Commuting scalar maps in the ambient quotient therefore do not give legal
interchanges of native branches. The source-conditioned second action that
would justify a rigidity argument remains unknown.

## Repetition pays every fixed number of runs

[[theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_index|L8174]]
proves the exact repeated-word charge. For a literal word with denominator
Q=2^s, odd multiplier p, and native carry cB, t repetitions force
Q^t to divide (p-Q)x+cB. A nonzero defect therefore pays ts<=log_2
|(p-Q)x+cB|. This does not force enough occurrences or allow different
defects to be charged once to the original without an amortization theorem.
The identity of individual collision charges does not prove equivalence
of every possible occurrence theorem to a complexity bound.

Let A=OOE and B=OOOE. Their positive ternary defects are x+5 and
11x+19. Set H=log_2(x+5) and g=(3log_2 3-4)/4>0. A constant-symbol
run of literal length ell obeys ell<=H+log_2 11. During the run
H_next<=H+g ell: the A growth is slower, and the B recurrence for x+5
has a negative constant. Geometric summation therefore gives, for every
fixed number J of such runs,

\[
m\le(\log_2(n_0+5)+\log_2 11)\frac{(1+g)^J-1}{g}.
\tag{1}
\]

No assumption Jg<1 is needed. A bound on growing J is still missing.
Fixed J is a calibration, not the unrestricted original-source estimate.

## Arbitrarily large native recharge at one switch

After a class-C burst whose successor stays in the class, x+5 is divisible
by 36. In z=(x+5)/36 the guarded maps become

\[
A:z\mapsto9z/8\ (z\equiv0\bmod8),\qquad
B:z\mapsto(27z-1)/16\ (z\equiv3\bmod16).
\]

For any r>=1 choose odd s in [1,197] with s congruent to -16^{-r}
modulo 99, and put t=(1+16^r s)/99, z_0=8t, n_0=288t-5.
Then t is a positive odd integer. The original makes one A burst followed
by r B bursts, with every intermediate valuation exact. At the switch,

\[
v_2(z_0)=3,\qquad v_2(11z_1-1)=v_2(99t-1)=4r.
\]

Thus a constant bound on budget recharge per switch is false on native
positive sources. Its full price is log_2 n_0=4r+O(1), so it does not
refute a once-only original charge. Exact fixtures r=1,2,5,20,100 check
the displayed general construction.

## A growing decoder does not force low entropy

A past word of length ell and a odd letters gives the native congruence
n_t=2^{-ell}B_word modulo 3^a. If 0<n_t<3^a, it determines n_t
and therefore its future. That arithmetic identity is valid. Computability
with ell proportional to t alone gives no factor-complexity upper bound.

For a combinatorial counterexample, concatenate all even-length binary words
in increasing length and lexicographic order, and encode successive bit pairs
b_1b_2 by 0^9 1^9 b_1b_2. The resulting word contains all choices of
k payload pairs in length-20k factors, at aligned positions. Its factor
language has exponential growth. Every length-40 interval contains a full
0^9 1^9 marker, so has no period at most eight.

For ell=ceil(t/8), at most eight positions have that length. Equal suffixes
at two of them would give a period at most seven on their common length,
which is impossible once ell>=40. A single computable decoder reads the
suffix length, searches those eight positions in the computable word, and
returns the next symbol. The finite checker covers the first 9,680 relevant
windows. This example has no asserted infinite Collatz realization; it
refutes only the generic combinatorial implication. Additional arithmetic
structure in the native residue decoder remains a candidate input.

The orientation of a related endpoint inequality matters. From
2^m y=3^a n_0+B, the source lower bound n_0>=2^{delta m} gives

\[
y\ge B/2^m+3^a2^{-(1-\delta)m},
\]

not an upper bound on its least ternary residue. Extra 3^a lifts of y
must also be kept. For A^r the least positive binary source is 2^{3r}-5
and the endpoint residue is 9^r-5, which checks this direction exactly.

## The critical bounded-class rate

If b of r bursts have k=3, then A_r=2r+b, E_r=r, and literal time
m=3r+b. The critical source consumer is

\[
(2-1/(\alpha-1))r+b\le(1+\epsilon)H_0+O(1).
\]

Omitting b weakens this statement and is not an equivalent reformulation.
The largest ratio of the left side to m is (3-1/(alpha-1))/4.
Thus a uniform least-source exponent at least that number divided by
1+epsilon would supply this consumer. Any fixed positive exponent would
exclude an infinite class-C positive source, but a uniform exponential
bound has not been shown to follow from nonuniform extinction. No such
all-tape exponent is proved here.

## Signed differences and positive products

For a constant k=2, e=1 tape the offsets are U_j=8^j9^{h-1-j}.
The signed Pascal row sum_{j<=i}(-1)^j binom(i,j)U_j=9^{h-1-i}
is nonzero. The raw product gain is 8^{h(h-1)/2}, with row-norm product
2^{h(h-1)/2} and determinant absolute value one. The joint height is
not one: at h=2,...,7 its exact values are 2,3,8,20,75,315.
Native finite realizers are V=c8^h-1 with c=2 for even h and c=4
for odd h. Descent gives 8^h(v_h+1)=9^h(V+1), hence the known fixed
source charge 8^h divides V+1. This is periodic repetition payment.

The ordinary Pascal basis fails on mixed tapes. Applying weighted differences
on every other offset repairs period two: for U_j=128^j243^{h-1-j},
the rows sum_{j<=i}(-2)^j binom(i,j)U_j equal
243^{h-1-i}(-13)^i. Their gain, norm product and determinant are
(128/13)^I, 3^I and 2^I. This remains a periodic repair.
[[theory/models_computation/growing_burst_arithmetic/L8175_bezout_burst_basis/_index|L8175's adaptive Bezout recursion]]
handles every mixed tape and states its separate exceptional restriction.

A different nonlinear attempt multiplies all positive prefix forms
F_t(X)=a_tX+b_t, F_t(n_0)=2^t n_t. Each is primitive and has
nonnegative coefficients. Gauss's lemma makes G_d=product_{t=1}^d F_t
primitive, with l1 norm product(a_t+b_t). Its fully paid quality obeys

\[
\frac{2^{v_2(G_d(n_0))}}{\|G_d\|_1n_0^d}
=\prod_{t=1}^d\frac{2^{t+v_2(n_t)}}{(a_t+b_t)n_0}
\le\prod_{t=1}^d\frac{2^{v_2(n_t)}}{n_t}\le1.
\]

Increasing degree this way gives no amplification after the original powers
are paid. This statement does not exclude signed nonlinear combinations;
L8176 uses a different construction with affine source dependence.

## Actual constants in the controls

The native 3x-1 cycles through 5 and 17 have (p,Q,B)=(9,8,5) and
(2187,2048,2363), respectively, with (p-Q)x-B=0. The 5x+1 cycles
through 13 and 17 have p=125, Q=128, B=39 and 51, with
(p-Q)x+B=0. Repetition correctly permits these zero defects. The constant
ternary Pascal cancellation uses 9-8=1; the analogous quinary difference
is 25-8=17. All controls use their native carry, not the ternary positive
carry by substitution. No finite five-map trace is called divergent.
