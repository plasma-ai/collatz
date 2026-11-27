---
name: theory/g1_tower/L11743_two_window_contact_grade/_proof
desc: The two untouched windows around a central trace-sign flip give minimum contact grade at least c-k.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11743_two_window_contact_grade/_proof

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

## Binary border and the two windows

It suffices to exclude grade n=c-k-1: every smaller grade is contained in
that one. Put s=k+1, so n=c-s. The contact equations are
sum_(j=0)^n q_j epsilon_(i-j)=0 for n<=i<T. With
u_i=(1-epsilon_i)/2 they are equivalent over the integers to

    sum_j q_j=2 tau,    sum_j q_j u_(i-j)=tau

for an integer tau. A nonzero rational solution would yield a primitive
integer solution (q,tau). It therefore suffices to show that this bordered
matrix has no nonzero kernel modulo two.

Work over F_2 and put beta=sum_(j=0)^n q_j alpha^(-j). The flipped entry
appears precisely in rows c,...,c+n. In the two remaining windows,

    Tr(beta alpha^i)=tau,
    i in [c-s,c-1] union [T-s,T-1].

Doubling these exponents modulo T gives, in interleaved order, every integer
of [T-2s-1,T-2]. Indeed the first window doubles to the even positions and
the second to the odd positions. Squaring inside the absolute trace does
not change its value. Thus Tr(beta^2 alpha^j)=tau on 2s consecutive powers.
Subtract consecutive equations. Since 2s-1=2k+1>=r, this gives at least r
consecutive equations Tr(beta^2(1+alpha)alpha^j)=0.

Any r consecutive powers of alpha form an F_2 basis: a primitive alpha has
minimal-polynomial degree r. The trace pairing is nondegenerate and alpha!=1.
Consequently beta=0, and the window equations give tau=0. At each flip row
c+j the one changed trace bit then gives q_j=0. All these rows lie in the
contact range because c+n<T. The binary kernel is zero, contrary to the
primitive integer solution. This proves the claim.

## Scope and check

The central location of the flip and the Frobenius interleaving are essential
to this proof. It is an assertion about a prescribed finite character source,
with no assertion that it is the source of an arbitrary positive integer orbit.
The check constructs both the reduced binary system and, at T=63,255, the
entire bordered matrix. For k=3,4,5,6 the outside equations at s=k+1 have
ranks 7,9,11,13 respectively. Smaller-deficit tests do not claim a stronger
all-order bound.
