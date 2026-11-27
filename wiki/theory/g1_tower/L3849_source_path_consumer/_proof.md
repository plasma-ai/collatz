---
name: theory/g1_tower/L3849_source_path_consumer/_proof
desc: Proof and exact scope of L3849.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3849_source_path_consumer/_proof

***

This is the author proof of [[theory/g1_tower/L3849_source_path_consumer/_index|L3849]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

A positive primitive strict row means

    z=2^N u=t_0+...+t_m,
    t_0=3^p0 C_0, t_i=2^bi 3^pi C_i,
    0=b_1<...<b_m<N, p_0>...>p_m=0,

where C_i and u are positive and prime to six. Put
P_i=sum_(r<i)t_r=2^bi 3^p_(i-1) u_i for i<=m,
P_(m+1)=z, b_(m+1)=N, p_m=0 and u_(m+1)=u.
These prefix valuations follow by subtracting the remaining tolls from
the endpoint and using the unique least dyadic and ternary valuations.

## Exact source-path consumer

## Exact negative-node elimination

For a positive strict row and a binary tree, L3842 gives

    Phi_original = sum_path Phi_v + sum_off Phi_v + J_T.

The toll-only node identity of L3848 gives: every off-source-path node has two distinct least dyadic
and ternary exponents, so after its full gcd is removed,

    Phi_v = -log(out(a'_v) out(b'_v)) <= 0.

A weaker consumer replaces those exact values by zero. Retaining them instead gives

    D_path = J_T + sum_off Phi_v
           = Phi_original - sum_path Phi_v,

    Phi_original <= epsilon S_path + D_path + r C_3(epsilon),     (PC)

where r is the number of source-path comparisons. This keeps the same
complete primitive norm on both sides. It is also obtainable directly by
comparing each source-path subtotal with the next whole sibling block.

Thus the whole-tree lower bound on J_T does **not** imply a necessary refund condition charging all off-path spans for every positive consumer. It is a condition for the
looser consumer that charges J_T after dropping negative nodes. In
particular, the recursively repeated off-path entropy cost need not remain
in D_path. The statements that only matched divisors can improve that full
consumer, or that it necessarily pays N log m in the diffuse regime, have
not been proved.

One can likewise retain negative source-path comparisons exactly and apply
the arithmetic premise only at selected nodes. With no selected nodes the
bound is the identity Phi<=Phi; this is not an upper supplier. A finite
optimizer reporting that identity must not count it as progress toward (G).

## Interval formula and optimization

Put P_i=t_0+...+t_(i-1), for 1<=i<=m+1, with

    P_i=2^bi 3^p_(i-1) u_i,
    b_(m+1)=N,  u_1=C_0,  u_(m+1)=u.

For i<j set

    Q_ij=P_j-P_i=2^bi 3^p_(j-1) c_ij,
    g_ij=gcd(u_i,u_j).

The distinct least exponents show that c_ij is prime to six. The identity

    2^(bj-bi)u_j = 3^(p_(i-1)-p_(j-1))u_i + c_ij

shows that the outside gcd is exactly g_ij. Hence

    R_ij = 2^(bj-bi) g_ij^2 / (u_i c_ij),
    H_ij = 2^(bj-bi) u_j / g_ij.                                (P)

For any partition 1=i_0<...<i_r=m+1, telescoping the dyadic increments gives

    D_path = sum_edges(log u_i + log c_ij - 2 log g_ij) - sum_(h=0..m) log C_h,
    S_path = N + sum_edges log u_j - sum_edges log g_ij.          (P2)

This is a cut-state plus **one block-coefficient** price, not a recursive
off-tree entropy price. The source term is charged once; u_1=C_0 cancels
the corresponding original coefficient. For epsilon zero, maximizing
the product of R_ij is an exact O(m^2) dynamic program. For arbitrary
labeled source paths there is a subset dynamic program, with each edge
using the same complete primitive norm.

The formulas were checked at all 17,092 intervals of normalized 30-step
actual rows from seeds 1 through 300. This finite check supports the written
derivation; it is not its universal warrant.

## Retained finite instances

| Row | Whole-tree price | Exact minimum D_path over interval source paths | Associated S_path |
| --- | ---: | ---: | ---: |
| Completed deep | J=46255.56 | 15456.554307 | 26556.337790 |
| Completed CRT, normalized | J about 1055 | 258.584963 | 1312 |
| Paid CRT, unit first-stretch split | D about 1160.92 | 417 exactly | 1312 |

All three interval optima use one source comparison with the whole toll
sum. The paid CRT row retains 163 positive terms and Phi=3.471958649;
its phase ties are not silently treated as a strict staircase. Direct
primitive norms still justify its path computation, even though PS does
not apply to those ties.

The completed deep Phi is 4.887242780. Its fixed source has large outside
height; this finite fixture does not instantiate the asymptotic lower bound
delta0 N without its source constant. No finite cost here proves or
disproves (G).

### Restricting optimal source paths to prefixes is false

The actual 18-step row from seed 135 normalizes to

    2^17 = 111537 + 1215 + 1296 + 1152 + 7680 + 8192.

Its phases are strictly decreasing and its toll clocks strictly increasing.
The exact best interval source path has prefix lengths

    1, 3, 4, 5, 6,

comparison-ratio product 131072/144925 and height product 36044800.
The exact unrestricted optimum has source-containing masks

    1, 13, 15, 31, 63,

on zero-based leaf bits. Its first proper group is {0,2,3}, omitting the
first toll. Its ratio product is 131072/63325 and height product 488243200.
The improvement factor is exactly 341/149. Both use four comparisons;
their C_3(epsilon) charges agree. The unrestricted path improves
epsilon S+D, including those equal constant charges, at epsilon=1/4:
(341/149)^4 > 488243200/36044800.

The relevant arithmetic is visible: t_2+t_3=2448=2^4*3^2*17 shares the
outside factor 17 of t_0=3^8*17. Keeping support labels exposes a real
refund. L3848's source-subtotal floor on the subtotal remains true, but does not prohibit
the improvement in the complete comparison.

An exact subset search found this example among 150 actual 18-step rows
with at most ten normalized terms. A further restricted search through
two source comparisons, using unions of at most two toll intervals or
their complements, tested 10,071 completed-deep masks and seven completed
CRT masks. Neither fixture improved on the direct source comparison in
that restricted class. It is not an all-subset or all-circuit exclusion.

**Standing.** (PC), (P), (P2), and the finite counterexample are
proved at author standing. The sufficient cofinal bound (G) is open. The next positive
construction must allow arithmetic non-prefix groups or prove a justified
restriction; the finite prefix optima supply no such theorem.
