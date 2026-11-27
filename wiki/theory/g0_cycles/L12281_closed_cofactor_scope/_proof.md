---
name: theory/g0_cycles/L12281_closed_cofactor_scope/_proof
desc: "Direct closing-row cofactor identity, formal quotient, Fourier determinant and point-versus-norm counterexample."
tags: []
sources: []
created: 2026-10-29T13:16:33Z
updated: 2026-10-29T13:16:33Z
---

# theory/g0_cycles/L12281_closed_cofactor_scope/_proof

Use the notation of the statement and put t_j=2^B_j*x_j. Iterating the
affine recurrence gives 2^A*x_K=mu^K*x_0+S(mu), so the specified x_0
has x_K=x_0. For j<K-1,

    t_(j+1)=mu*t_j+c*2^B_j.

The closing row is 2^A*x_0=mu*t_(K-1)+c*2^B_(K-1).
Comparing every coefficient proves

    (X-mu)T(X)=S(X)+x_0(X^K-2^A).

If all labels are integral, T is integral. Conversely, T integral makes
its leading coefficient x_0 integral. Every label then has a power-of-two
denominator by forward iteration. Applying the closing formula from each
cyclic phase shows that its denominator also divides D, which is odd.
Thus every label is integral. The odd-multiplier hypothesis matters:
mu=2,c=1,w=(1,2) has labels 1,3/2 but T=X+3.

In the free rank-K ring R, imposing X=mu reduces the defining relation
to mu^K-2^A=-D. Hence R/(X-mu)=Z/DZ. The ideal need not be prime:
K=2,A=7,mu=3 gives D=119=7*17. When gcd(A,K)=1, choose integers u,v
with uA+vK=1. For the positive root theta, pi=theta^u*2^v satisfies
pi^K=2 and theta=pi^A. Eisenstein at 2 gives degree K; consequently
R embeds in the degree-K field Q(theta). At noncoprime totals that
identification is not justified. On w=(1,3), theta=4 and theta-3=1,
while D=7 does not divide S(3)=5. Also T(4)=6 whereas the rank-two
algebra norm is 12/7.

Let zeta be a primitive K-th root of unity. The full weighted circulant
has eigenvalues lambda_k=sum_j y_j*zeta^(-kj), and

    T(theta*zeta^k)=(theta*zeta^k)^(K-1)*lambda_k.

Multiplying over k gives

    N(T)=(-1)^(K-1)*2^(A*(K-1))*det(C).

This product is the algebra norm even when the polynomial is reducible.
The cofactor identity gives N(S)=N(X-mu)*N(T), and
N(X-mu)=(-1)^(K+1)*D. The second determinant formula follows.
There is no corresponding equality for each selected minor: on
w=(1,1,3), y=(19/5,62/(5*theta),196/(5*theta^2)), theta^3=32.
The principal two-by-two minor is -3/4, whereas det(C)=9/80 and
N(T)=576/5.

For the counterexample in the statement, K=8,A=13,D=1631=7*233 and

    S(X)=X^7+2X^6+4X^5+8X^4+16X^3+64X^2+256X+512,
    S(3)=7553=7*1079,  S(-3)=-1165=-5*233.

Both 3 modulo 7 and -3 modulo 233 are roots of X^8-8192. Thus each
prime divides the resultant, and their product D divides N(S).
But S(3)=97 modulo 233, so D does not divide S(3). The closed labels
are positive since D and all cyclic affine numerators are positive.
The word has one exponent 4 and is not a repetition; a shorter label
period would force a repeated exponent word, since these are odd
two-adic units and the exponent is uniquely determined by each row.
Thus the source is primitive. Its initial label is 1079/233.

This example does not refute any conditional supplier over ordinary
positive sources. It refutes replacement of point divisibility by the
single full norm condition. All claims here are at author standing.
