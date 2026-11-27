---
name: theory/models_computation/burst_compression/L11430_eventual_odd_image/_proof
title: "The complete odd graph multiplier"
desc: "Convex assignment isolates a unit lowest pivot term, and an integral Cramer graph gives the finite odd index."
tags: []
sources: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T07:40:00Z
---

# The complete odd graph multiplier

***

Use the notation of [the statement](_index.md), and write $h=1-c<0$.
The binary increments satisfy

$$u_{a+1}-u_a=a+\epsilon_{M+a},\qquad
u_{a+1}-2u_a+u_{a-1}=1+\epsilon_{M+a}-\epsilon_{M+a-1}\ge0.$$

At $a=h$ the second difference is at least one. A supporting slope
strictly between the two slopes at $h$ gives
$u_{h+t}>u_h+\alpha t$ for every nonzero integer $t$.
For the first $n$ columns $B$, a permutation has offsets
$h+i-\sigma(i)$ whose deviations sum to zero. Therefore the identity is
the unique minimum-weight assignment, of weight $v=nu_h$. It follows that

$$D(Y)=Y^{-v}\det B(Y)\in\mathbb Z[Y],\qquad D(0)=1.$$

Convexity also implies the Monge exchange inequality. On any increasing
set of $n$ columns, the ordered assignment minimizes the sum of exponents.
In a one-column replacement of $B$ by a later column, the $i$th ordered
column is at least $c+i-1$. Thus its offset is at most $h$.
Since $u_{a-1}-u_a=-a+1-\epsilon_{M+a-1}>0$ for $a\le h$,
every such minimum is at least $nu_h$.
All the replacement determinants are consequently divisible by $Y^v$.

Write $A=[B\ C]$, in pivot/free column order, and define the polynomial
matrix $N=-Y^{-v}\operatorname{adj}(B)C$. The preceding divisibility
shows $N\in\mathbb Z[Y]^{n\times(m-n)}$, and

$$BN+CD=0.$$

Choose $L_0$ at least every degree in $D,N$. For $r\in\Lambda$, set

$$R_F(Y)=D(Y)r_F,\qquad R_B(Y)=N(Y)r_F.$$

This is an integral polynomial relation of degree at most $L_0$.
Moreover $D(q)\ne0$: the integer

$$d=s^{L_0}D(8/s)
 =\sum_{j=0}^{L_0}D_j8^js^{L_0-j}$$

is odd, since its constant summand is odd and every other summand is even.
Hence $B(q)$ is invertible and the graph identity implies
$R(q)=D(q)r$. It follows that $d r=s^{L_0}R(q)\in J_{L_0}$.
In particular $\Lambda$ has rank $b=m-n$, and
$[\Lambda:J_{L_0}]$ divides $|d|^b$.

For $s=9$ the polynomial $1-Y$ represents one after evaluation and
multiplication by $s$; for $s=25$ the polynomial is $1-3Y$.
Multiplying any relation by the appropriate polynomial proves
$J_L\subseteq J_{L+1}$. For $L\ge L_0$ these groups lie between
$d\Lambda$ and $\Lambda$. The quotient is finite, so the increasing chain
eventually stabilizes and its final index is odd. For each $r\in\Lambda$,
$d r$ has the same class as $r$ modulo $2\Lambda$, which proves the final
surjectivity statement.

A finite bound on the number of strict subgroup increases gives no bound
on the lengths of the intervening plateaus. The proof also keeps the
possibly large number $d$; dividing the numerical vector $d r$ by $d$
does not furnish a smaller polynomial preimage of $r$.

All statements concern one finite binary window and are independent of
the affine sign. They also hold at $8/25$. The use of an ordinary positive
orbit is absent here and is required separately by the source consumer.
