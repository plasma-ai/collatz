---
name: theory/g1_tower/L11745_one_flip_partner_defect/_proof
desc: Exact one-flip autocorrelation pays the complete covolume and exhibits the full T=255 reflected-partner defect.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11745_one_flip_partner_defect/_proof

***

Let k>=3, r=2k, T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b,
rho=T-h and R_k=4k+42. Fix a primitive alpha in F_(2^r).
Put s_i=(-1)^Tr(alpha^i), and change just s_c to obtain epsilon_i.
Let G=sum_(i=0)^(T-1) epsilon_i X^i. A contact pair (Q,R) has grade

    delta(Q,R)=max(deg Q,deg R+1),
    QG-R divisible by X^T.

The complete integer lattice K_h contains all such integer pairs of grade
at most h, with the Euclidean norm of EVERY coefficient of Q and R.
The pair component R and the lattice rank R_k are different objects.

## Correlation and the paid covolume

Write q=T+1, Phi=sum X^i and G_0=sum s_i X^i. Character summation gives
sum_j s_j s_(j+a)=q delta_(a,0)-1: for a!=0 the multiplier 1+alpha^a
is nonzero, so the sum over the nonzero field elements is -1. Expanding
the one changed sign gives, for every cyclic shift a,

    sum_j epsilon_j epsilon_(j+a)
      =q delta_(a,0)-1-2s_c(s_(c-a)+s_(c+a))+4delta_(a,0).

This is exactly the displayed identity G G^*=q+K. If C_0,C are the clean
and flipped circulants, C_0 C_0^t=qI-J and C=C_0-2s_c P_c, where P_c
is an orthogonal cyclic permutation. The subspace perpendicular to constants
is invariant, and its singular values for C lie between sqrt(q)-2 and
sqrt(q)+2. The constant eigenvalue is -1-2s_c, of modulus at most 3.
Thus ||C||_2<=2^k+2.

Let A have rows i=h,...,T-1 and columns j=0,...,h with entry epsilon_(i-j).
[[theory/g1_tower/L10758_one_flip_contact_border/_index|The bordered-rank argument gives full row rank rho]].
The Q-coordinate lattice is the primitive integer kernel of A. Its covolume
is sqrt(det(A A^t))/d_rho(A), where d_rho is the COMPLETE positive gcd
of maximal minors; this follows by Smith reduction and the orthogonal
kernel-volume identity. Subtracting one row from each other row of a sign
minor shows 2^(rho-1) divides every maximal minor. Hence

    covol(K_h,Q)<= (2^k+2)^rho/2^(rho-1)
                =2(2^(k-1)+1)^rho.

No odd content or further power of two is removed from the definition of the
kernel. Restoring R is the graph of low ordinary convolution by G. This map
has operator norm at most h+1, for example by its Frobenius norm. On the
rank-R_k kernel the graph volume increases by at most
(1+(h+1)^2)^(R_k/2). This proves the claimed complete pair bound.
Since rho~T/2 and R_k~4k, its mean is (T/8)(1+o(1)). Replacing
log2(2^(k-1)+1) by k-1 leaves an additional mean error O(2^k/k),
not merely O(k); it is still o(T).

## The actual reflected partner

For a contact pair put S=(QG-R)/X^T. Ordinary multiplication has degree
at most T+h-1, so cyclic reduction gives Y=R+S, supported on [0,h-1].
Every cyclic coefficient is even: a contact row shows Q(1) even, and all
signs equal one modulo two. Therefore T_h(Q)/2 is integral.
Taking cyclic reversals gives

    G T_h(Q)=G G^* X^(-1)rev_h Q=(q+K)X^(-1)rev_h Q.

The nonwrapped main term has support below h. Its wrapped term is exactly
q q_h X^(T-1), and must be retained in the forbidden rows. The identity
X^j T_g(Q)=T_h(X^(e-j)Q) follows by reversal. Multiplying by X^(e-j)
sends grade-g contacts into grade-h contacts, so all these window partners
already lie in T_h(K_h tensor Q). This says nothing about other operators
or wrapping degree ranges.

## Exact finite failure

The evidence fixes the primitive-field realization through the inherited
sign constructor and reconstructs the entire integer kernel by HNF. It
then forms EVERY entry of the forbidden-row map on that full basis and
computes its exact rational rank. The domain and defect both have rank 58
at T=255, h=156. Thus an image in the contact kernel can only come from
Q=0. The fuller window tests are

| e | g | input rank | number of candidates | image rank | defect rank |
|---|---|---|---|---|---|
| 0 | 156 | 58 | 58 | 58 | 58 |
| 2 | 154 | 54 | 162 | 58 | 58 |
| 8 | 148 | 42 | 378 | 58 | 58 |

The finite witness is reproduced from its exact matrix, not a cached rank.
It refutes an everywhere-exact reflected partner and all displayed window
repairs at this order. It does not refute a cofinal statement allowed to omit
this order or an additive repair outside the reflected image.
