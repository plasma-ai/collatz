---
name: theory/models_computation/sparse_transport/L8082_signed_window_propagation/_proof
title: "Signed window propagation and finite-height stopping \u2014 proof"
desc: "Complete author argument with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Signed window propagation and finite-height stopping — proof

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

Put rho=A/B. For an integer vector c=(c_0,...,c_D), define

    Z_j=sum_(m=0)^D c_m Y_(t+j+m),
    b_j=sum_(m=0)^D c_m epsilon_(t+j+m),
    H_+=sum max(c_m,0), H_-=sum max(-c_m,0).

Every available shift satisfies

    B Z_(j+1)=A Z_j+Md b_j.                         (2.1)

**Proved.** If Z_0=0 and H_+<B and H_-<B, all subsequent available Z_j
and b_j vanish. Md is odd, so integrality forces B|b_j at a zero Z_j.
But -H_-<=b_j<=H_+, leaving only b_j=0. Induct.

On an infinite path this gives an exact rational linear recurrence on the
binary code. Its highest nonzero coefficient determines the next digit from
a finite binary state, so the code is eventually periodic. Its 2-adic tail
sum is then the same rational as its real geometric sum, giving

    Y_tail=-(Md/A) sum_(j>=0) epsilon_(tail+j) (B/A)^j <= 0,

contrary to positivity. Thus no such small-mass form annihilates an infinite
positive path.

The condition H=||c||_1<B is sufficient but not sharp. An annihilator of
positive Y has both signs, so H<=B already gives H_+,H_-<=B-1. A
coefficient-sum-zero form propagates whenever H<2B. The example of norm
2(A+B) only gives a scale for some source-independent zeros, not sharpness
at B.

The converse is correctly one-directional without the norm bound: if every
b_j=0 on an infinite integral path, (2.1) gives B^j|Z0 for all j and thus
Z0=0. The reverse implication is proved only with the signed-mass condition.
Dropping that condition would exclude an infinite native path merely by
taking the always-available annihilator (Y_(t+1),-Y_t); that is the unproved
leap, not an established native theorem.

A literal binary coefficient control refutes the unrestricted GENERAL
lemma. Take A=3,B=2,Md=1, Y0=1, epsilon_j=Y_j mod2, and
Y_(j+1)=(3Y_j+epsilon_j)/2. This is an infinite positive integer sequence.
For c=(2,-1), Z0=0, b0=2, Z1=1, and the affine image is nonzero.
Its code does not obey c. This is a different-ratio arithmetic control,
not a native-constant or Collatz counterexample.

## Finite stopping from binary closure

The binary symmetric-square construction in L8064 supplies a finite stopping bound without an external source theorem.

Suppose a finite actual path supplies c with Z0=0 and H_+,H_-<B. Remove
trailing zero coefficients and let D>=1 be its degree. Signed propagation gives

    sum_(m=0)^D c_m epsilon_(t+j+m)=0

for every available shift. Extend this rational recurrence from its first
D digits. Its output a_j comes from a D-dimensional rational companion
system. The output a_j^2-a_j comes from its symmetric square plus itself,
of dimension

    m(D)=D(D+3)/2.

If m(D) actual consecutive digits are available, its first m(D) outputs
vanish; Cayley-Hamilton makes all later outputs vanish. The extension is
binary forever. This does NOT presume future actual orbit digits. Its
rational generating function is eventually periodic by the finite-state
argument.

There is no rational-root loophole. C(X)=sum c_m X^m cannot vanish at A/B:
its nonzero leading coefficient would be divisible by B, but has absolute
value less than B. Define the rational particular solution

    V_j=-(Md/A) sum_(r>=0) a_(j+r) (B/A)^r.

The recurrence gives sum c_m V_m=0 and V0<=0. The first D actual transitions
give Y_(t+m)-V_m=rho^m(Y_t-V0), hence

    0=Z0=C(rho)(Y_t-V0),

a contradiction. Thus a path with this annihilator cannot supply m(D)
digits. D=0 already contradicts positivity at once.

An explicit equal-cardinality collision strengthens the coefficient budget.
For even n>=2 and k=n/2, consider the k-element subset sums of
Y0,...,Y_(n-1). If

    binom(n,k) > k rho^(n-1)(Y0+d)+1,              (3.1)
    k<B,                                         (3.2)

two subsets have the same integer sum. Their difference has coefficient
sum zero and H_+=H_-<=k. Consequently the successful pair count is less than

    m(n-1)=(n-1)(n+2)/2.                          (3.3)

An exact integer version of the count is

    (binom(n,k)-1) B^(n-1) > k A^(n-1)(Y0+d).

Since binom(n,n/2)>=2^n/(n+1) and rho<2, the necessary n is
O(log(Y0+d)) while n<=2B-2. Thus (3.3) is a quadratic logarithmic
stopping bound within that finite range. The largest n=2B-2 gives the
exact ceiling

    Y0+d < (binom(2B-2,B-1)-1)/((B-1)rho^(2B-3)).  (3.4)

Its leading log2 term is (1-log2 rho)(2B-2), about 1.10957*10^19, with
logarithmic corrections. This is still a fixed ceiling. The comparison
Y0+d<7MR must also be paid when stating a sufficient range in R. No finite
enumeration of the huge range is claimed: the proof is (2.1), counting,
and finite-dimensional rational algebra.

Stopped cost is summable against alpha_n and alpha_n^2 on covered sources,
as in L8064. Every larger source stays at entry with its full atom, and
each covered source keeps its actual exit. A tiny fixed tail mass is a
fixed possible surviving diagonal, not o(N).

## Verification scope

The argument is author-recorded. The linked finite evidence checks its retained arithmetic witnesses and controls; it does not establish the missing all-height selector or the full occupation estimate.
