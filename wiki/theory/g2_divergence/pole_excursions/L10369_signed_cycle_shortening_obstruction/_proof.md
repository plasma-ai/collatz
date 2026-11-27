---
name: theory/g2_divergence/pole_excursions/L10369_signed_cycle_shortening_obstruction/_proof
title: "Signed cycle shortening obstruction: proof"
desc: "Weighted positive ancestors, a first-entry reduction, and the complete original price."
tags: []
sources: []
created: 2026-10-28T11:00:00Z
updated: 2026-10-28T11:00:00Z
---

# Signed cycle shortening obstruction: proof

***

Write $T_-(x)=(3x-1)/2$ on odd positive integers and $T_-(x)=x/2$
on even ones. For a finite path with $a$ odd and $e$ even inputs put
$H_\alpha=a-\alpha e$.

## Ancestors of five

Every positive ancestor of $5$ is at least $5$: the positive integers
$1,2,3,4$ reach the fixed point $1$. This lower bound holds at every
intermediate point of a path into the cycle of $5$.

In the inverse direction put $v=x-1\ge4$. An odd inverse multiplies
$v$ by $2/3$; an even inverse sends it to $2v+1\le(9/4)v$.
For an arbitrary path from $m$ into $5$ this gives

$$
4\le m-1\le4(2/3)^a(9/4)^e
 =4(2/3)^{a-2e}.
$$

Hence $H_2\le0$ for every such path. The actual cycle
$5,7,10,5$ has $H_2=0$ per lap.

## Ancestors of seventeen

Set $\alpha=7/4$ and $f(x)=\log_{3/2}(x-1)$ for $x>1$.
Along an odd forward step, $f$ increases by exactly one. Along an
even step $x=2y$ whose endpoint has $y\ge32$,

$$
\frac{x-1}{y-1}=2+\frac1{y-1}\le\frac{63}{31}
 <(3/2)^{7/4},
$$

where the last inequality is the exact integer comparison
$2^7 63^4<3^7 31^4$. Thus any path entirely in $[32,\infty)$
satisfies $H_{7/4}\le f(\text{end})-f(\text{start})$.

The only positive integers below $32$ whose orbits enter $17$ are

| Start $r$ | $4H_{7/4}$ on its path to $17$ |
|---|---:|
| $17$ | $0$ |
| $21$ | $-2$ |
| $23$ | $-3$ |
| $25$ | $-4$ |
| $31$ | $-6$ |

This is a finite actual-orbit table: all other starts below $32$ reach
$1$ or the disjoint cycle of $5$. The cycle of $17$ is

$$
17,25,37,55,82,41,61,91,136,68,34,17,
$$

with seven odd and four even inputs, so each lap has score zero.

For an ancestor $m\ge32$, let $r<32$ be its first entry below $32$.
The final entering step is even, from $2r$: an odd step increases any
positive integer greater than one. Before that step the path stays at
least $32$. If $g(r)$ is the table's score, its total score to $17$ is
therefore at most

$$
\log_{3/2}\frac{2r-1}{m-1}-\frac74+g(r)<g(r)\le0.
$$

Indeed $(2r-1)/(m-1)\le61/31<2<(3/2)^{7/4}$.
Together with the table this proves $H_{7/4}\le0$ for every positive
ancestor of $17$, regardless of its height or path length.

## Transfer to a signed gap trade

Let $c_0$ be $5$ or $17$, with the corresponding $\alpha$.
Write $c_t=T_-^t(c_0)$ and
$h_t=A_t-\alpha(t-A_t)$. Its value is unchanged by a full lap.
Every positive path $V$ into $c_u$ has

$$
H_\alpha(V)\le h_u:                         \tag{1}
$$

append the actual path from $c_u$ to $c_0$, whose score is $-h_u$,
and use the ancestor bound just proved.

For the $3x-1$ map the word carry is $-C_U$. The actual signed segment
$W=w[s,u)$ gives
$2^L c_u=3^a c_s-C_W$.
If $3^a\mid 2^D C_V-C_W$, this equation implies
$3^a\mid2^{L-D}c_u+C_V$. Hence the inverse of $V$ at $c_u$ is integral.
Each odd inverse $(2x+1)/3$ is positive and odd when integral, and each
even inverse is positive and even. It is a literal positive path.

The two words have the same $a$, and $V$ has $D$ fewer even inputs.
Consequently (1) gives

$$
h_u-h_s+\alpha D=H_\alpha(V)\le h_u,
\qquad D\le h_s/\alpha.                    \tag{2}
$$

Both choices satisfy $\alpha\log_2(3/2)>1$. Thus

$$
\log_2 P_s
=h_s/\alpha+A_s\bigl(\log_2(3/2)-1/\alpha\bigr)
\ge h_s/\alpha\ge D.
$$

This proves the full original-price obstruction. At $s=0$, (2) already
rules out any $D>0$.

For $3x+1$, the guard for the same words is identical: its sign is
immaterial to divisibility by $3^a$. Thus every positive realization of
the finite prefix inherits this word obstruction. Its infinite signed
reference is not a positive $3x+1$ original. The ancestor bound does not
exclude unequal-count rewrites or a later departure from the prefix.

For multiplier five both the odd-prime guard and the weight calculation
change. This proof supplies no multiplier-five source-acquisition claim.
