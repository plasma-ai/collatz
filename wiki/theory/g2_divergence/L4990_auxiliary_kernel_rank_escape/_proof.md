---
name: theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_proof
title: 'Proof of auxiliary kernel rank and parity escape'
desc: |
  Exact Toeplitz normalization, shifted odd minors and polynomial division give rank two and the escape criterion.
tags: []
sources: []
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:10:00Z
---

# Proof of auxiliary kernel rank and parity escape

***

This is the author-recorded proof of [[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_index|L4990]].

## Exact Toeplitz normalization and nonvanishing

Use L4986's notation:

```text
q=8/9, t=1024/2187,
delta_k=sum_(j=2)^(k+1) epsilon_j,
e_k=k(k-1)/2+delta_k,
F(T)=sum_(k>=0) q^e_k T^k,
n even, n>=4, ell=n/2, m=9n,
Q_X(T)=sum_(j=0)^n X_j q^(mj)T^j,
P_X=[Q_X F]_(degree<=m), R_X=Q_X F-P_X.
```

Let K be the integral kernel of coefficients m+1,...,m+ell. For integer i
near this range, set

```text
E_ij=j(j+1)/2-ij+delta_(m+i-j)-delta_(m+i),
lo_i=min_(0<=j<=n) E_ij, hi_i=max_(0<=j<=n) E_ij,
A_ij=2^(3(E_ij-lo_i))*3^(2(hi_i-E_ij)).
```

The coefficient at degree m+i is

```text
q^e_(m+i) * 2^(3lo_i) * 3^(-2hi_i) * (A_i dot X).
```

For 0<=i<=n, lo_i=E_ii. More strongly,

```text
E_i,j-E_i,i = h(j-i),
h(r)=r(r+1)/2+delta_(m-r)-delta_m.
```

This is a literal Toeplitz normalization, not just a mod-2 analogy. Its only
zeros are r=0, possibly r=-1, and possibly r=1. The last two occur when

```text
beta=1-epsilon_(m+2)=1,
gamma=epsilon_(m+1)=1,
```

respectively. For |r|>=2 the quadratic term and the binary increment bound
give h(r)>=|r|(|r|-1)/2>0. Thus modulo 2 the normalized integer rows have
pattern (beta,1,gamma), and all other entries are divisible by 8.

Put w=epsilon_(m+2). Rows 1,...,ell on columns w,...,w+ell-1 have an odd
determinant. Rows 1,...,ell+1 on columns w,...,w+ell do too: when w=0
use the left subdiagonal, and when w=1 the absent left subdiagonal makes
the diagonal triangular. In particular rank K=n+1-ell=d.

The primitive cofactor vector X* on columns w,...,w+ell is killed by the
first ell rows. Its last coordinate and A_(ell+1) dot X* are odd, because
the two determinants are odd and the cofactor gcd is odd.

For the global tail bound, define

```text
Phi_i=min_j [3mj+3e_(m+i-j)+10(m+i)].
```

For 0<=i<=n the minimum is attained at j=i, so

```text
Phi_i=3e_m+10m+(3m+10)i.
```

For i>=n it is attained at j=n; subsequent increments are
3(m+i-n+epsilon_(m+i-n+2))+10 >= 3m+10. Consequently Phi increases
by at least Delta=3m+10=27n+10 at every later row. The series converges
two-adically, and for X in K

```text
0 <= v2(A_(ell+1) dot X) < Delta
    implies
v2(R_X(t))=Phi_(ell+1)+v2(A_(ell+1) dot X) < infinity.      (2.1)
```

The exact leading valuation for the odd witness is Phi_(ell+1)=V+3delta_m, with V as in L4986.

No equality between the real and two-adic sums is used.

### Elementary odd-vector bound

Use sup-norm successive minima of K. Let b_1,...,b_d be any independent
integral kernel vectors of norm at most L. If one has odd A_(ell+1)
evaluation, use it. Otherwise write the known odd vector X* as a real
linear combination of the b_j and subtract nearest integer multiples of
each b_j. The resulting integral kernel vector still has odd evaluation and
has sup norm at most dL/2. This argument works even when the b_j generate
a proper finite-index sublattice of K.

Thus there is an odd witness of norm at most max(1,d/2)*lambda_d(K).
The loss is polynomial in n, rather than needing an imported reduced-basis
theorem. Euclidean and sup-norm formulations differ by at most sqrt(n+1),
irrelevant to the quadratic exponent.

The genuinely sufficient weaker input is a short vector outside

```text
K_Delta={X in K: A_(ell+1) dot X == 0 mod 2^Delta}.
```

The quotient has order exactly 2^Delta, because the image of the integer
functional contains an odd integer. Any such vector satisfies (2.1).
Neither the short-vector statement nor its uniform height bound is proved.

## The evaluated image is always two-dimensional

Work first over Q and define

```text
EVAL: K_Q -> Q^2, X |-> (P_X(t),Q_X(t)).
```

Let

```text
s=q^m t=b/a,
a=3^(2m+7), b=2^(3m+10),
H(S)=aS-b, h(T)=H(q^m T).
```

Let K0_Q consist of vectors Y of degree at most n-1 satisfying the extra
row at degree m as well as degrees m+1,...,m+ell. Thus K0_Q has matrix
rows i=0,...,ell and columns j=0,...,n-1, with the same scaling q^(mj).

**Exact kernel identity.**

```text
ker(EVAL)=H(S) K0_Q.                                    (3.1)
```

Indeed if both evaluations vanish, the coefficient polynomial X(S) is
divisible by H(S), and P_X(T) is divisible by h(T). Write X=HY and
P_X=hP'. Then deg Y<=n-1, deg P'<=m-1 and

```text
h(T)(Q_Y F-P')=R_X=O(T^(m+ell+1)).
```

Since h(0)=-b is nonzero, division preserves the order at zero. Hence
coefficients m,...,m+ell of Q_Y F vanish, and Y lies in K0_Q. Conversely,
if Y lies in K0_Q, its truncation has degree at most m-1. Multiplication by
h gives P_X, Q_X, the required formal zero order, and both evaluations zero.
This proves equality, rather than only one inclusion.

**Rank of the enlarged system.** Rows 0,...,ell on columns
gamma,...,gamma+ell have an odd determinant. If gamma=0, there is no right
off-diagonal, so this is lower triangular. If gamma=1, the right
off-diagonal supplies the diagonal and all remaining entries are to its
left. These columns lie in 0,...,n-1 for n>=4. Consequently

```text
dim K0_Q=n-(ell+1)=d-2.
```

Equation (3.1) and rank-nullity give rank EVAL=2. This holds for every
binary epsilon and every even n>=4, and uses only the finite local profile.
The proof needs no assumption that F(t) is rational or irrational, and no
unproved nonvanishing of a selected small vector.

**Height consequence.** Any d independent vectors spanning K_Q have evaluated
images spanning Q^2, so two of them have nonzero evaluated determinant.
Therefore a uniform bound

```text
lambda_d(K_ell(epsilon)) <= 2^(eta n^2+o(n^2)),
eta < 135-82 log2(3),
```

on a common unbounded set of even n implies the exact L4989 statement.
The o(n^2) term and the order set must be uniform in epsilon for that
version. A separate unbounded order set for each fixed epsilon suffices for
its individual irrationality conclusion but does not prove L4989's written
uniform quantifiers. No converse from two small images to lambda_d is shown.

This resolves existence and implication, not the quantitative supplier.
Many independent vectors can still have images on one line until enough
of the kernel is spanned. Rank two of the whole space must not be restated
as rank two of every small box.


## Integer consumer and controls

If F(t)=A/B were rational, the clearing integer D of L4986 makes
D(BP_X(t)-AQ_X(t)) an ordinary integer. A nonzero such error cannot have
2-adic valuation greater than the binary logarithm of its absolute value.
Thus a short vector outside K_Delta, or the stated uniform last-minimum
bound, gives irrationality for the binary-perturbed growing-gap class.
The estimate needed for that step is not proved here.

No equality of the real and two-adic infinite sums is used. The ternary
height margin uses 3^991<2^1620; the quinary analogue already fails the
weaker coefficient-free inequality, since 5^82>2^135. Parity alone gives
no quinary exclusion. The signed cycle 5,7,10 and the quinary cycles
1,3,8,4,2 and 13,33,83,208,104,52,26 survive exact replay. They have
periodic words outside the growing-gap hypothesis. A geometric coefficient
series has rank-one middle rows even with formal parameters, so the rank
conclusion cannot be transferred to all bounded-gap words.

The full P5 count must still concern literal ordinary band integers with
all marks and affine guards. The H2 count must still concern distinct
values at one fixed positive source. This scoped theorem supplies neither.
