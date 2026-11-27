---
name: theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound/_proof
title: 'Finite-height paired-return bound: proof'
desc: The eleven-bit endpoint loss, small-coefficient noncancellation and exact binary recurrence determine the finite range.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: '2026-10-27T00:00:00Z'
---

# Finite-height paired-return bound: proof

***

Use the native maps and guards supplied by
[[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|L5294]].
Put a=4782969, N=4194304, d=588665, Delta=18432=2^11*9,
q=N/a, and F_L(X)=sum_(j<L)e_j X^j. Finite affine summation gives

    beta=-a*(d*m_0+B0)/(Delta*d),
    F_L(q)-beta=(a/Delta)*q^L*(m_L+B0/d).          (1)

Its 2-adic valuation is at least22L-11. That loss is attained by a
retained native example; it cannot be replaced by 22L on arbitrary
exits. If m_L has another allowed guard, d*m_L+B0 is divisible by
2^11 and full 22L precision follows, but the theorem does not assume it.

At the initial allowed guard h=(d*m_0+B0)/2^11 is an integer and
beta=-3^12*h/d is negative with odd reduced denominator. Write
beta=-U_beta/V_beta in lowest terms with U_beta,V_beta>0 and
K=max(U_beta,V_beta). Since3^12,d<2^20 and B0<2^23,

    K<2^29*(m_0+8).

For an original R in the statement, U=3^i*w<=R^(log2 3),
m_0<R^(log2 3), and m_0+8<2R^(log2 3), since R>=8. Therefore

    K<2^30*R^(log2 3).                           (2)

## Short forms and noncancellation

Fix r>=1, D=2r, J=3r+1 and H=4r+3. Every binary prefix of length
at least J has integer P,Q, Q nonzero, of degrees at most D, with

    QF-P=O(X^J),
    ||Q||_1<=(2r+1)(4r+3),
    ||P||_1+||Q||_1<=S_r=(2r+1)(2r+2)(4r+3).      (3)

Map each vector in {0,...,H}^(D+1) to its r convolution coefficients
at D+1,...,D+r. There are at most((D+1)H+1)^r<=H^(2r) outputs,
fewer than the input vectors. Their difference supplies a nonzero Q;
let P be the degree-D truncation of QF. Each coefficient of Q is at
most H in absolute value, and each coefficient of P is at most||Q||_1,
proving (3).

If||Q||_1<N, then Q(q) is nonzero. Remove any initial power of X;
an integer polynomial vanishing at N/a has constant coefficient
divisible by N, since a and N are coprime. The nonzero constant
coefficient here has absolute value below N. For the coefficients c_j
of QF-P above D, |c_j|<N. If the first nonzero one is at j, then

    v2(c_j*q^j)=22j+v2(c_j)<22(j+1),

while every later term has valuation at least22(j+1). The first term
therefore cannot cancel, for a finite remainder as well as a convergent
2-adic binary series.

## Finite prefixes, without assuming an infinite native tail

It suffices to rule out L>=D(D+3)/2+2; this implies L>=J+1.
Form the ordinary integer

    I=a^D*(U_beta*Q(q)+V_beta*P(q)).

Equations (1) and (3) give v2(I)>=22J if I is nonzero. Also
|I|<=K*a^D*S_r, since 0<q<1. The strict height inequality in the
statement is below N^J, so I=0. Consequently
P(q)/Q(q)=beta<0. Equation (1) now gives precision at least22L-11
for Q(q)F_L(q)-P(q). Noncancellation forces its coefficients through
L-2 to vanish. The coefficient at L-1 need not vanish.

Strip a common initial power X^s from Q and P. It divides P because
P consists of the initial coefficients of QF. Put D'=D-s. The
binary prefix obeys the resulting exact rational recurrence through
index L-s-2, and Q/X^s has nonzero constant coefficient. Extend that
recurrence rationally without initially asserting that its later values
are binary. For j>=1 the extension a_j is an output of a D'-dimensional
companion system: subtract the constant term from P/Q and divide by
X to obtain a strictly proper numerator. The output a_j^2-a_j is an
output of the direct sum of its symmetric square and itself, of dimension

    M(D')=D'(D'+1)/2+D'=D'(D'+3)/2.

Its characteristic polynomial gives a monic forward recurrence of order
at most M(D'). Its first M(D') zero outputs force all later outputs
to be zero. The original prefix contains those outputs because
s+M(D-s)<=M(D) and L>=M(D)+2. Hence the rational extension is
binary forever. If D'=0 the extension has zero tail and the same
conclusion follows directly.

Its real series converges at 0<q<1, so P(q)/Q(q)>=0, contradicting
the negative beta. No actual native orbit after the given finite prefix
was presumed. This proves L<2r^2+3r+2 under the stated inequalities.

## Exact finite calibration and scope

The universal coefficient bound is below N through r=723:

    4189065<N<4200651,
    2^30*3^9837*a^1446*S_723 < N^2170.

The second is a direct integer comparison. Together with (2) it gives
L<1047629 for R<=2^9837. At r=724 the guaranteed norm bound
crosses N. That does not rule out better actual-source forms; it is the
exact limit of this certificate, not an all-height obstruction theorem.

The proof uses positivity to obtain beta<0, ordinary rational height of
this same initial integer, and the literal binary alphabet. It does not
identify real and 2-adic sums. A generic full binary alphabet at q=2/3
can encode a negative rational 2-adic number: starting from b=-1, choose
e=b mod 2 and replace b by 3(b-e)/2. Thus 2-adic contraction alone is
not a positivity exclusion. Native sign/multiplier controls are retained
with the return data; no positive-exit or global convergence estimate
is inferred from this finite language theorem.

## Verification scope

This is an author-recorded complete proof of the stated finite-height
implication. Finite contact tests check identities, not the unbounded
quantifiers. No independent review or formal verification is claimed.
