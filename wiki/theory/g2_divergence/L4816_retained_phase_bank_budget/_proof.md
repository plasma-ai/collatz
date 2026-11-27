---
name: theory/g2_divergence/L4816_retained_phase_bank_budget/_proof
desc: "Author proof of L4816: A nested bank of spatially separated correlation groups has an exact paid-window identity, a complete scale-tail mass bound and a uniform certificate on every bounded H2 history."
tags: []
sources: []
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# theory/g2_divergence/L4816_retained_phase_bank_budget/_proof

***

Use [[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807's exact original quadratic form]]
Lambda(q)=||1-q||^2+lambda||F_N q||^2. Every column Phi has mean
zero and lies in the current coherent support. These supports grow
with N: old full-pd witnesses remain witnesses, and H_(N,r) does
not decrease. Retaining old columns with their original coefficients
therefore gives nested bank spaces within the current full support.
Merely replacing each column by its newly weighted version would
not prove this nesting.

Choose any independent basis 1,phi_1,...,phi_d of the bank, with
the phi_i mean zero. Its positive definite Gram matrix is

```text
G_ij=<phi_i,phi_j>+lambda<F_N phi_i,F_N phi_j>.
```

Its unweighted term is not generally the identity. The linear term
in Lambda is e_0, so q=G^(-1)e_0 and v=1-(G^(-1))_00. The bank
contains the constant and lies inside the full coherent space.
Hence kappa<=b<=v<=lambda N/(1+lambda N)<1. The variational
identity and dyadic regularization integral in L4807 now give the
finite mass bound, with its full N4^(-J) remainder.

For a window A<B, evaluate the old minimizer at B. Subtracting its
two costs gives exactly T, because F_B=F_A+H. Strict quadratic
minimization on the old space pays K_old, and minimization on the
enlarged space pays Gamma. Thus v_B-v_A=T-K_old-Gamma. Both
curvature terms are nonnegative, while T is signed. In an independent
old/new basis, with Gram blocks A_o,K_cross,D, the last gain is

```text
Sigma=D-K_cross* A_o^(-1)K_cross,
z=K_cross* A_o^(-1)e_0,
Gamma=z*Sigma^(-1)z.
```

The first star denotes an adjoint, not a scalar multiplication.
Dependent columns can be removed by exact linear algebra without
altering any space or cost. Every occurrence of F is the original
polynomial. Thus the source and terminal in
s L F_N=F_N+s^N u^(x_N)-u^n are still present; no orbit averaging
or dropped commutator is used.

It remains to prove the bounded-history assertion for these specific
grouped columns. Let L=2^r. First suppose L>=p and
N>=K+2p+2L. In the periodic tail H2(V) supplies a full shallow anchor
in every period. There are two available anchors for each lag jp<=L,
so the current bank contains the zero-spatial group

```text
Phi_0=sum_(j=1)^m a_j(z^j+z^(-j)),
m=floor(L/p), z=s^p, a_j=N-K-jp.
```

By minimality of K,p no transient state repeats or is a cycle state.
Thus these are precisely the zero-spatial coefficients. Put
Z=2 sum a_j and q=1-Phi_0/Z. This trial is in the current grouped
space, hence in the retained bank, without a need to know K,p when
constructing the columns.

Set w_j=a_j/Z. They are positive, sum 2w_j=1, and, since
N-K>=2L, max w_j<=1/m. Consequently

```text
||1-q||^2=2 sum w_j^2<=1/m<=2p/L,   ||q||^2<=2.
```

Also q(1)=0, so q(z)=(1-z)h(z). The Laurent polynomial h has at
most 2m coefficients, each a signed partial sum of the w_j of
magnitude at most 1/2. Thus ||h||^2<=m/2. For any actual finite
cycle block D_l(z)=1+...+z^(l-1),

```text
D_l q=(1-z^l)h,     ||D_l q||^2<=4||h||^2<=2m.
```

This keeps its terminal 1-z^l. Distinct spatial monomials separate
the K transient and p cycle states, giving

```text
||F_N q||^2<=2K+2pm<=2K+2L,
v<= (2p+2)/L+2K/L^2.                                  (1)
```

If N<K+2p+2L, use the optimal constant trial, whose cost is at
most N/L^2<(K+2p)/L^2+2/L. If L<p, use v<1<=p/L. These cases
imply v<=(2K+2p+2)/L for all N,r, including N=1 and empty
nonconstant supports. The proof applies to any bounded deterministic
positive history with these literal full-pd anchors, so signed and
quinary positive cycles are allowed. Applying K,p to an unknown
unbounded source would be circular.

For completeness write U_(j,J)=log(4)sum_(r<J)v_(j,r)+N_j4^(-J).
A certified lower bound L_A<=M_A gives M_B-M_A<=U_(j,J)-L_A.
One may always use L_A=log 2 for A>=1: for fixed u, the
subharmonic function log(1+|F_A(s,u)|^2) has value log 2 at s=0,
and its circle mean is at least that value. If J_B>=J_A, then

```text
U_B-U_A = log(4) sum_(r<J_A)(T_r-K_r-Gamma_r)
          +log(4) sum_(J_A<=r<J_B)v_(B,r)
          +B4^(-J_B)-A4^(-J_A).
```

To bound M_B-M_A using this difference, also add U_A-L_A. Neither
the initial slack, the new-scale rows nor either tail may be dropped.
If W_N is the source-phase lift mass and C_N=W_N-M_N, this is
exactly a bound for (W_B-W_A)-(C_B-C_A), retaining both components.
It establishes the complete finite budget, not its uniform bound.
