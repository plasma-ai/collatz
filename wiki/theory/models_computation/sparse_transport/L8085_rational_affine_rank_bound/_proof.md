---
name: theory/models_computation/sparse_transport/L8085_rational_affine_rank_bound/_proof
title: "Quadratic rational affine-rank saturation bound \u2014 proof"
desc: "Complete author argument with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Quadratic rational affine-rank saturation bound — proof

## Conventions

Use A=3^40, B=2^63, M=A-B, d=3^19, c0=8d+2^33,
rho=A/B and q=B/A. The native balanced pair orders are (10,9) and
(9,10), with B y_next=A y+c0+d epsilon and epsilon in {0,1}.
Put Y=M y+c0. An actual source retains n, R=n+1, companion
m=(3n+11)/4 and weight 4/R^2. Its actual guards give positive integers
Y_i, Y_i+d<=rho^i(Y0+d), and Y0+d<7MR. An abstract recurrence is
not asserted to have a complete original-source lift. For an actual
native source and t>=1 set v_t=Y_t/d; this is an integer coprime to M. Indeed d divides A,
gcd(B,d)=1, Y_t=M y_t+c0 and gcd(c0,M)=gcd(d,M)=1.

For c=(c_0,...,c_D), write Z_t=sum c_i Y_(t+i), H=sum |c_i| and
H_+=sum max(c_i,0), H_-=sum max(-c_i,0). K(N,w,t) consists of
integer vectors with N coefficients satisfying sum c_i epsilon_(t+i+j)=0
for 0<=j<w. All specified digits and states must be available. Degree
bounds may use zero padding, but all displayed affine images use the same
declared D. No result here pays a fresh source atom at a later section.
Identify c with C(X)=sum c_i X^i. Its affine image is Phi(c)=(U,V),
where U=sum c_i A^i B^(D-i) and
V=sum c_i sum_(j<i) A^(i-1-j)B^(D-i+j)epsilon_(t+j).
It satisfies B^D Z_t=U Y_t+Md V by finite iteration of the recurrence.

The binary symmetric-square argument supplies a rational-rank bound. It does not replace L8076's full integer-lattice saturation bound.

**PROVED at author scope.** Suppose a positive integral pair path is known
through the first N width-w windows at offset t. Let their augmented rows be

    (epsilon_(t+j),...,epsilon_(t+j+w-1),1),  0<=j<N.

Set

    m(w)=w(w+3)/2,  h_w=(w+1)w^ceil(w/2),
    S_w(Y_t)=2 A^w h_w (A Y_t+Md w).

If these rows have rational rank less than w+1 and N>=m(w), then

    B^N <= S_w(Y_t).                              (9.1)

Consequently every proper rational-span prefix has

    N <= max(m(w)-1, floor(log_B S_w(Y_t))).       (9.2)

In particular, its length is O(w^2+w log w+log(Y_t+1)), with the displayed
constants fixed. The bound is about the original positive integer path;
it is not a bounded-index or a short-lift assertion.

Here is the full proof. Select r independent columns and rows of the
augmented binary matrix, where r<=w, and one additional column. Signed
minors give a nonzero integer relation

    sum_(i=0)^e a_i epsilon_(t+j+i)+b=0,
    e<=w-1, a_e!=0, sum |a_i|+|b|<=h_w.           (9.3)

The digit coefficients cannot all vanish, because the constant column
is one. Hadamard bounds each r-minor by r^(r/2), giving the stated norm.
Subtract consecutive equations. The polynomial C(X)=(X-1)sum a_i X^i
defines an exact rational forward recurrence of degree D=e+1<=w and norm
at most 2h_w. Its extension agrees with the known binary code for
L=N+e digits. For N>=m(w), the first m(D) outputs are binary. The direct
sum of the companion system and its symmetric square has dimension
m(D); applying its characteristic polynomial to a_j^2-a_j shows that
the entire rational extension is binary.

Its generating function is P/Q, where Q is the reversed C,
deg Q<=w, deg P<w, ||Q||_1<=2h_w and ||P||_1<=2w h_w.
If Q(q)=0, analyticity of the bounded binary series at q=B/A implies
that P also has that zero. Cancel their common primitive integer factor
AX-B until Q(q)!=0. Gauss's lemma keeps the quotients integral, and

    ||(AX-B)H||_1 >= (A-B)||H||_1

shows that none of the displayed coefficient bounds increases. Cancellation
also keeps the order-L formal contact: AX-B has a nonzero constant term,
so division of an exact polynomial identity does not change its X-order.
This is formal coefficient cancellation, not division of a lone 2-adic
congruence by B.

The actual L-digit identity and the formal contact give

    v2(A Y_t+Md F_L(q)) >= 63L,
    v2(Q(q)F_L(q)-P(q)) >= 63L.

Thus the integer

    I=A^w [A Y_t Q(q)+Md P(q)]

is divisible by B^L. It is nonzero: P(q)/Q(q) is the nonnegative real
value of the binary rational extension, whereas Y_t>0. Finally
|I|<=S_w(Y_t), proving B^L<=S_w(Y_t) and hence (9.1).
At a later offset, Y_t+d<=rho^t(Y0+d)<rho^t 7MR still pays the
UNCHANGED source. No actual continuation beyond the finite input was used.

The native first tests check constant-recurrence intervals already present
in each of the four retained paths, including a three-zero interval in the
random path and a three-one interval in the increasing-run path. Their
nonzero cleared integers have the required divisibility and bound.

### Why the quadratic closure cannot simply be made linear

**FALSE as a general recurrence assertion.** For coprime p,q>=2 put

    a_j=1_(p divides j+1)+1_(q divides j+1).

The norm-four polynomial (X^p-1)(X^q-1) annihilates this sequence.
Its first pq-1 values are binary, and a_(pq-1)=2. For q=p+1, the first
failure is quadratic in its recurrence degree D=p+q. There is no
universal O(D) binary-closure test even with coefficient norm four.
The reduced polynomial (X^p-1)(X^q-1)/(X-1) also annihilates it, so its
binary prefix gives augmented rank-deficient width-(p+q) windows for
N=pq-p-q positions. Exact first tests use (p,q)=(5,6),(10,11),(20,21),
with binary prefix lengths 29,109,419.

These are binary-prefix algebra controls. They do not refute a bound that
uses one fixed native source height. They also do not refute a stronger
positivity argument: the displayed continuation is nonnegative even
after it ceases to be binary. Their exact role is to prevent replacing
the symmetric-square closure length by an unsupported linear one.

### Rational rank is not native modular primitivity

**FALSE inference, with an exact small witness.** The prime 89 divides M.
Take the period-eleven binary word

    10011010000.

The eleven cyclic width-ten windows, augmented by a constant column, have
determinant -89. Their rational rank is eleven and their rank modulo 89
is ten. A modular affine relation has digit coefficients

    (-44,-43,-41,-37,-29,-13,19,-6,33,22)

and constant 2. Its integer values are -89 or 0; it is not an exact
rational affine relation. Thus (9.1) cannot replace L8076's full modular
saturation bound. A symmetric-square recurrence over a finite field does
not supply the rational generating function and real sign used above.

The width-ten cofactor relation is

    (-7,-103,61,33,-23,-135,-3,-95,77,65,41),
    H=643, sum c=-89.

This witness fails the prime-89 detector ONLY. Since M does not divide
89, the complete native residue detector still detects this cofactor
form. It would be false to report this as a counterexample to every
native detector. The periodic binary word is not an infinite positive
native source.

The literal repair was also run: on the SAME four native originals,
choose augmented minors nonsingular modulo 89 and use their cofactors.
At t=1 and w=2,4,8,12 each test has such a minor. The final positions
are w except for the random w=4 case, where D=5. At w=12 the respective
norms are 1868,153,47,653, with sums -132,-1,-1,33. All sixteen forms
are nonzero, have their exact B^w divisibility and retain negative
source-adjusted margins. No extrapolation from this panel is made.

**Remaining failure point.** Even granting modular primitivity at the
rational bound (9.2), a generic D=O(w^2) and H=h_w would give a budget
63w-D log2(rho)-log2 H that eventually becomes negative. The new rank
bound is a proved quantitative repair, not the required detector rate.
Full modular primitivity at affordable positions and affordable lifts
remain OPEN on one actual source.

## Verification scope

The argument is author-recorded. The linked finite evidence checks its retained arithmetic witnesses and controls; it does not establish the missing all-height selector or the full occupation estimate.
