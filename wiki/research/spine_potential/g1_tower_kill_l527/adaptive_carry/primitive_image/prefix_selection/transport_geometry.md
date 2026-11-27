---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/transport_geometry
desc: Charged transport, full norm dilation, an area-root-width identity and the integral root-deflated approximation problem.
tags: []
sources: []
created: 2026-10-26T18:00:00Z
updated: 2026-10-26T18:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/transport_geometry

***

## Transport must pay for new constraints

[[theory/g1_tower/L3189_charged_quotient_transport/_index|L3189 gives the free shift and an explicit charge for one extra cancellation condition]].
The map $(P,B)\mapsto q(P,B)/2$ preserves the complete image and weighted
norm as $(n,N)$ becomes $(n+1,N+1)$. A step with new cutoff $N+2$ must
also kill a discrepancy $\delta$. If a zero-image row $u$ has
$\delta(u)=1$, choose one of minimum cost $R$; let $W$ be the discrepancy
width on the old unit ball. Then

$$h_{n+1,N+2}(z)\le(1+WR)h_{n,N}(z).$$

The correction exists when both intermediate and final images have rank
two and the discrepancy is nonzero. At a rank drop this argument does not
give transport of an arbitrary image. Even when it applies, the accumulated
product of charges needs an estimate; a bound at each step is not a gain.

For complete quotient polygons $C,C'$, the exact global norm dilation is

$$\sup_{z\ne0}\frac{h'(z)}{h(z)}=\max_{v\text{ vertex of }C}h'(v).$$

Homogeneity restricts the supremum to $C$, and convexity bounds a function
there by its maximum on the vertices. The complete burst certificates give:

| Step | Approximate binary logarithm of global dilation |
| --- | --- |
| 44 to 45 | 4.453889 |
| 45 to 46 | 0, exactly |
| 46 to 47 | 0.763129 |
| 47 to 48 | 1.508622 |

Thus free transport along an arbitrary degree/cutoff step is false, even
after optimizing every lift and direction. This is not a refutation of
charged replacement or a cofinal H1 estimate.

## Area and the actual root

Let $C$ be any centrally symmetric planar norm ball, $A$ its area,
$r=(1,-Y)$, and $b_Y=\max_{z\in C}|Yz_1+z_2|$. Then

$$2b_Y\le A h(r)\le4b_Y.$$

For the lower bound take the diamond with vertices $\pm r/h(r)$ and
an opposite pair attaining the evaluation width; its area is
$2b_Y/h(r)$. For the upper bound use the determinant-one coordinates
$r,(0,1)$. Every horizontal chord has length at most $2/h(r)$:
central symmetry and convexity place its half-difference in the central
chord. Integrate across the vertical interval $[-b_Y,b_Y]$.
The twelve complete polygons satisfy this comparison exactly.

Area or a good first lattice minimum does not ensure a useful nonzero
direction. For $h=\ell^1$ and $Y=1$, the root $(1,-1)$ persists at
every frontier while every nonzero gain is at most one. The actual-seed
case in [finite_cases.md](finite_cases.md) exhibits root capture inside
the complete carry kernels. The quantitative task must exclude that root
or pay for an independent direction.

## The integer input in the root branch

[[theory/g1_tower/L3191_integral_root_deflation/_index|L3191 identifies the actual-root branch with a positive integral series]]:

$$G=(f+Y)/(2-3q),\qquad 2G_j=2^{E_j}(x_{t_j}+1).$$

An integer kernel pair on the actual root line is exactly

$$B+YP=(2-3q)D,\qquad\deg P\le n,\quad\deg D\le n-1,
\quad PG-D=0\pmod{q^N}.$$

The numerator degree is smaller by one. The evidence checks the complete
factorization of the retained actual-root lift, and 200 integral deflated
coefficients for each of four actual seeds or controls. This structure
keeps the integer information that a formal rank argument does not use.
It does not yet bound the height of successive root approximants or their
independent replacements.

The next estimate should relate the paid discrepancy loss at returns to
the depth and divisibility of these coefficients, retaining one fixed $Y$.
The finite tests establish that replacement is possible and that its cost
can be significant; the root-excluded full optimum is available for further
comparisons. Neither positivity alone nor arbitrary finite realizers can
pay that cost: the slow formal H1 control and a delayed integer prefix
already survive those relaxations.

For $ax+\eta$, use $Y=(a-2)M+\eta$, factor $2-aq$ and signed deposits.
At degree 40, the seed-seven word, the $3x-1$ cycle at seed five and the
$5x+1$ cycle at seed one have rank-one images equal to their actual root
lines. Their primitive $Y$-directions can be chosen as $(1,-8),(1,-4),
$(1,-4)$. The last becomes $(3,-3)$ in the original coordinate and has
content three. The first retains $\Delta(s)=9(s-7)/4096$. Their bounded
depths fail H1; the minus map also has negative deposits. The algebraic
transport and root identities themselves remain valid on these controls.
