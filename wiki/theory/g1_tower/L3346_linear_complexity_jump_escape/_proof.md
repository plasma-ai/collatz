---
name: theory/g1_tower/L3346_linear_complexity_jump_escape/_proof
desc: Cross-product degrees at the first failed recurrence prove the Hankel jump and its character consequence.
tags: []
sources: []
created: 2026-10-27T01:30:00Z
updated: 2026-10-27T01:30:00Z
---

# theory/g1_tower/L3346_linear_complexity_jump_escape/_proof

***

Put S(z)=sum_(j>=0) s_(j+1) z^j. A recurrence of length l
means a polynomial C with C(0)=1, deg C<=l, and a polynomial
P of degree less than l such that CS-P vanishes through degree
T-1. Length zero means P=0 and C=1. Leading recurrence
coefficients may vanish; no reversibility assumption is made.

Suppose this particular recurrence fits a prefix of length u and
first fails at u+1. If another recurrence of length b fits through
u+1, with polynomials D,Q, then DP-CQ has first nonzero coefficient
in degree u. Indeed multiply CS-P and DS-Q by D and C and
subtract; C(0)=D(0)=1 preserves the first discrepancy. But its
degree is at most l+b-1. Therefore

    b+l >= u+1.                                      (1)

This applies to any failing recurrence, not just a minimal one.

Write l_0=L(t), n=L(t+1)>l_0. A minimal recurrence at t must
fail at t+1, so (1) gives n+l_0>=t+1. We prove

    L(T)>T-n  for n<=T<2n.                           (2)

For T>=t+1, monotonicity gives L(T)>=n>T-n. For T<=t,
suppose a recurrence of length l<=T-n fits through T. Then
l<=t-n<=l_0-1. It cannot fit through t. Let u+1, with
T<u+1<=t, be its first failure. Applying (1) to a minimal
recurrence at u+1 gives

    L(u+1)>=u+1-l>=T+1-l>=n+1.

This contradicts L(u+1)<=L(t)=l_0<n. Thus (2) holds, including
the case of an all-zero prefix and a length-zero recurrence.

Suppose the n by n matrix with rows
R_k=(s_k,...,s_(k-n+1)), n<=k<2n, is singular. There is a
nonzero Q(z)=sum_(l=0..n-1) q_l z^l for which
[QS]_(k-1)=0 for all these k. Write Q=z^b Q_0, Q_0(0)!=0,
and normalize Q_0(0)=1. Put l=n-1-b and T=2n-1-b.
Then deg Q_0<=l and Q_0 S has zero coefficients in degrees
l,...,T-1. Its lower coefficients give a recurrence of length
l for the prefix of length T. Since n<=T<2n and l=T-n,
this contradicts (2). Reversing the columns gives exactly the
stated leading Hankel matrix, so its determinant is nonzero.

Every indicated subset of these rows is independent. In particular
R_n is outside the span of R_(n+1),...,R_(N-1). Elementary
linear duality gives a column vector annihilating the latter rows
but not R_n; its entries are the coefficients of the asserted Q.

Over a finite field, bounded L(T) leaves only finitely many
recurrence coefficient tuples of bounded length. One tuple fits
prefixes of unbounded length, hence the whole sequence from its
initial recurrence index onward. Its finite state space gives
eventual periodicity. The contrapositive proves that a sequence
that is not eventually periodic has unbounded complexity, hence
unbounded jump values. This last implication uses a finite field;
the finite-prefix statements above work over any field.

The converse of (2) as a test for row dependence is not claimed.
For s_1=1,s_2=s_3=0, n=2,N=4, L(3)=1, but R_2=(0,1)
is outside the span of R_3=(0,0). A forward recurrence with a
zero oldest coefficient cannot be reversed. This example prevents
turning a sufficient jump certificate into an exact profile test.
