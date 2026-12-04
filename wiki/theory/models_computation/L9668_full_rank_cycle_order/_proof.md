---
name: theory/models_computation/L9668_full_rank_cycle_order/_proof
desc: "A rank-K order retains every rotation and the original conductor without a coprimality hypothesis."
tags: []
sources: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:49:28Z
---

# theory/models_computation/L9668_full_rank_cycle_order/_proof

***

Write q_j=2^{s_j}T^{K-1-j}. Indices on q and x are cyclic. The relation
T^K=2^A gives Tq_{j+1}=2^{e_j}q_j, including j=K-1. Therefore

    TB = sum_j 2^{e_j}x_(j+1)q_j
       = sum_j (3x_j+1)q_j = 3B+F.

The order has the free integer basis 1,T,...,T^{K-1}, and the coefficient
at K-1-j in B is 2^{s_j}x_j. Every reduced denominator of x_j divides
the odd integer D. Multiplication by a power of two removes none of it.
Consequently B belongs to this order exactly when all rotations are integers.
This is membership in the specified order, not merely algebraic integrality
in a larger order.

Quotienting also by T-3 evaluates T at 3 and leaves the relation
3^K-2^A=-D. Hence R_Z/(T-3) is Z/D. Iterating the source recurrence gives

    N_0 = sum_j 3^(K-1-j)2^{s_j} = F(3).

The characteristic polynomial of multiplication by T is X^K-2^A.
Evaluating it at 3 gives Norm_R(T-3)=(-1)^{K+1}D. The algebra can
be reducible; the determinant norm and trace are still defined on its
K-dimensional rational vector space.

Multiplication by T is invertible. For 0<|m|<K its power has zero
diagonal in the monomial basis, so Tr(T^m)=0, while Tr(1)=K.
Expanding B in that basis proves the coefficient extraction formula.
For an integer rotation vector v this gives the exact trace representative

    gamma_v = (1/K) sum_j v_j 2^(-s_j)T^(-(K-1-j)),
    Tr(B gamma_v) = sum_j v_j x_j.

Thus a completed trace expresses the original literal functional. Its
strictness, parity and coefficient costs still need to be supplied.

## Scope of the smaller Kummer encoding

Let theta=2^{1/K}, n_j=(K-1-j)A+Ks_j, and
beta=sum_j x_j theta^{n_j}. The identity

    (theta^A-3)beta = sum_j theta^{n_j}

is valid, by the same cyclic cancellation. But if d=gcd(K,A)>1,
the n_j occupy only K/d residue classes modulo K. Coordinates merge,
so membership of beta in Z[theta] need not imply source integrality.
For the primitive word (1,3), D=7, x=(5,11)/7 and beta=6. A primitive
example with all rotations above one and 4A<7K is (1,1,1,1,1,5):

    D=295, x=(133,229,373,589,913,1399)/59,
    beta=1568+1216 theta^2+992 theta^4.

The K embeddings send theta to theta*zeta. Their A-th powers run over
K/d distinct values, each d times. Taking their product gives

    Norm(theta^A-3)=(-1)^(K+d)(2^(A/d)-3^(K/d))^d.

This is 25, not D=295, in the six-letter example. For the terminal
repetition (2,2), the Kummer sum is 8 and has norm 64, which is not
divisible by D=7. It cannot be used with the full conductor unchanged.

Nor can one assume G^K=2 and G^A=3 modulo D when d>1. Those equations
would imply 2^(A/d)=3^(K/d) modulo D. Their positive difference is
strictly smaller than D, a contradiction. When d=1 the exponent residues
are distinct; that additional hypothesis is essential to the smaller model.

For the native p x+c recurrence the full-rank construction instead gives
(T-p)B=cF and Norm_R(T-p)=(-1)^(K+1)(2^A-p^K). It therefore also
encodes the known native integer cycles and terminal repetitions. The
encoding alone supplies no exclusion.
