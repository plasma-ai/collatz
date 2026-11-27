---
name: theory/g1_tower/L3795_polynomial_full_tree_price/_proof
desc: A sparse source-one polynomial family has a linear minimum full weighted tree price and fails the pointwise floor.
tags: []
sources: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:19:21Z
---

# theory/g1_tower/L3795_polynomial_full_tree_price/_proof

***

All logarithms are base two. For a binary sum tree with leaves x_i, each node has children u,v, sum s=u+v, H_v=s/gcd(u,v), and Q_v=out(u)out(v)/out(gcd(u,v))^2. Put L=sum_i log out(x_i), J=sum_v log Q_v-L, S=sum_v log H_v and G=sum_v log out(gcd(u,v)). Cancellation of parent and child terms gives S=log(sum_i x_i)+J+G and J=sum_(proper internal v)log out(s_v)-2G whenever the root is a power of two.

Let k=24+162j, z=2^k, so z=10 modulo 243. Put

M1=(z-1)/9, M2=(z^2-z-9)/81, C*=16 M2-9.

The exact source-one cycle is

    16 M2=9+C*,  z M1=9 M2+1,  z=9 M1+1.

It gives the strict primitive row with h=2,

    16z^2 = 729 + (16z^2-16z-873) + 144 + 16z.       (P)

Write its leaves A,B,C,D in that order. Its only nonunit leaf outside
coefficient is out(B)=C*, so L=log C*, N=2k+4. For EVERY binary tree,
the full identity is

    J_T=sum_(proper internal v) log out(s_v)-2G_T,
    G_T=sum_v log out(gcd(children_v)).

All outside gcds at two-leaf nodes equal one because one child is a
smooth leaf. The root's outside gcd is one because its sum is a power
of two. A three-leaf node can have a nontrivial outside gcd only when
its singleton is B. The possible smooth-leaf pairs give bounds

    gcd(B,A+C) divides 873,
    gcd(B,A+D) divides 529137,
    gcd(B,C+D) outside part divides 7.

For the middle bound reduce 16B modulo A+D=729+16z; the remainder is
529137. The last bound evaluates B at z=-9, giving 567. The first
outside bound is 97. A four-leaf tree has at most one three-leaf node,
so G_T<=log 529137 uniformly in k.

Among all nontrivial proper subset sums, only A+C=873 is constant.
For reference the other outside parts are

    out(A+B)=(z^2-z-9)/81,
    out(A+D)=729+16z,
    out(B+C)=(16z^2-16z-729)/9,
    out(B+D)=16z^2-873,
    out(C+D)=z+9,
    out(A+B+C)=(z-1)/9,
    out(A+B+D)=z^2-9,
    out(A+C+D)=873+16z,
    out(B+C+D)=16z^2-729.

Their exact ternary valuations follow from z=10 modulo 243; their
binary valuations are visible. Every listed value is at least z/81
for z>=64. Every four-leaf tree has two proper internal nodes, and at
most one can be the constant pair A+C. Therefore

    J_T >= k-log 81-2log 529137.                     (PL)

The explicit tree (((A,C),B),D) supplies the matching upper order.
For g=gcd(97,z-1), its exact products satisfy

    product out(g_v)=g,
    (product Q_v)/C* = 97(z-1)/(9g^2).

It has J_T=k+O(1) and G_T=O(1). Thus

    min_T J_T=k+O(1),
    min_T [.01 S_T+J_T]=(1.03)k+O(1),
    min_T [.01 S_T+J_T]/N -> .515.                  (PM)

The weighted conclusion follows from S_T=N+J_T+G_T and the same lower
and upper bounds. It is not an extrapolation from finite optimization.
Exact checks enumerate all fifteen trees at eight values of k, including
k=672 where a nontrivial gcd credit occurs.

**Scope.** This family has one source, three edges, and t=o(N), but its
entry has .99*4-log C*=-2k+O(1), violating the pointwise floor. Its full
cycle weight is -.02k-.04+4a+o(1), and its unpenalized margin
N-L tends to 4a. It has no positive H1 linear margin. Consequently
(PM) refutes neither L3789, L3797, nor an actual-word tree supplier.
It proves that a viable tree selector must use more than source one,
sparse support, and independent primewise optimization. The
256=243+9+4 incompatibility remains valid at its fixed O(t) scope.
