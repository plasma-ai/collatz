---
name: theory/g1_tower/L11046_positive_paired_cancellation/_proof
desc: "Complete author proof at the exact stated scope."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11046_positive_paired_cancellation/_proof

[[theory/g1_tower/L11046_positive_paired_cancellation/_index|Claim and standing]].

Use the full definitions and paired identities of [[theory/g1_tower/L11045_complete_paired_forcing/_index|L11045]].



The first repair removes the current sign by a quadratic norm:

    Z_k(X)=(U_k(X)+B_k)^2-A_k^2.

The second uses the exact relation t_(2j)t_(2j+1)=-1:

    W_j(X)=(U_(2j)(X)+B_(2j))(U_(2j+1)(X)+B_(2j+1))
              +A_(2j)A_(2j+1).

Their actual source values are, exactly,

    Z_k(xi)=2t_k A_k T_k+T_k^2,
    W_j(xi)=t_(2j) A_(2j)T_(2j+1)
           +t_(2j+1) A_(2j+1)T_(2j)+T_(2j)T_(2j+1).       (2)

These are actual cancellations of leading source terms. They do not remove
the later signed correlations: T_k contains every subsequent deposit.
The two forms are distinct from an unchanged row operation on a native
Hankel determinant.

They also retain an all-order positive-source guard without invoking a new
external theorem. For every k and X>=0, 0<A_k<B_k<U_k(X). The inequalities
A_k>0 and B_k-A_k>0 follow from c1>|c0|, a1>a0 and a3>a2,
with B_k-A_k=r(c0 a0^k+c1 a1^k+c0 z0 a2^k+c1 z1 a3^k).
To see the
last inequality uniformly, use c0<0, positive nodes less than one, and

    B_k <= alpha c1+r c1 z1 <35/c <= U_k(X).

Directly, c1>2|c0| and f_(j+1)/f_j<=2z1 q^j. Thus sum f_j<29 and c<1. The complete real head is between 27X+35 and 27X+64. Put
L=(27X+35)/c and H=(27X+64)/c, so L/H>=35/64. Then

    Q^binom(k,2)L <= U_k(X) <= Q^binom(k,2)H,
    U_k(X)^2 < Z_k(X) <4U_k(X)^2,
    U_(2j)(X)U_(2j+1)(X) < W_j(X)
                               <5U_(2j)(X)U_(2j+1)(X).

The adjacent curvature ratios of U, r^(-epsilon_k)U, Z and W are
respectively bounded below by

    Q(35/64)^2, (4/9)Q(35/64)^2,
    Q^2(35/64)^4/16, Q^8(35/64)^4/25,

all strictly greater than six. A positive sequence with curvature at least
six has every symmetric Hankel matrix positive definite: after normalizing
the diagonal to one, the off-diagonal entry at distance j is at most
6^(-j^2/2), and its row sum is below
2/sqrt(6)/(1-6^(-3/2))<60/67<1. The last rational bound follows from
1/sqrt(6)<5/12 and 6^(-3/2)<5/72. Therefore every determinant of any
of these four entry families is positive for all real X>=0. The root
claim holds at every order, not only at sampled sources. No positivity of
all polynomial coefficients is needed for this proof.
