---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/projected_pairs
desc: Symbolic projected-pair gcds and exact original-prefix combinations show how paid odd content rescues negative individual-row tests.
tags: []
sources: []
created: 2026-10-27T01:24:55Z
updated: 2026-10-27T01:24:55Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/projected_pairs

***

Use the TM word of [finite_cases.md](finite_cases.md). At anchor $n$,
freeze its complete preceding prefix and its local depth increments,
put $D=d_n$, $q=2/3$ and make $t=q^D$ symbolic. For the two-channel
system with common denominator degree $2N$, the coefficients factor as

$$e_l(t)=t^{4l}A_l(t),\quad\deg A_l\le3,\qquad
b_i=t^{8i}\beta_i(t).$$

After factoring each equation's $t$ power, solve the small polynomial
Cramer system for $\beta_i$. The projected pair is

$$U=\sum_{i=0}^{2N}t^{8i}\beta_i,\qquad
V=-\sum_{r=0}^1\sum_{k=0}^{2N}\sum_{i=0}^k
t^{8k+4r}\beta_i A_{2(k-i)+r}.$$

If $S,c,C$ are the exact complete prefix parameters in the $y=x+1$
chart, its original pair, after removing a common nonzero scalar, is

$$A=-3^S U,\qquad B=2^c tV-(3^S+C)U.$$

Clear coefficients together. At anchors $12,20,40$ and $N=1,2$, the
local and original polynomial pairs are coprime; every local resultant
is nonzero. The local degree pairs are $(22,29)$ and $(44,51)$.
The six local resultant bit lengths, in anchor order and then $N$ order,
are $53573,356220,54047,356221,54051,354387$.

| Anchor | $N$ | Original exact valuation | Primitive height bits |
| --- | ---: | ---: | ---: |
| 12 | 1 | 1565 | 2455 |
| 12 | 2 | 3383 | 6211 |
| 20 | 1 | 2187 | 3380 |
| 20 | 2 | 4293 | 7544 |
| 40 | 1 | 4162 | 6336 |
| 40 | 2 | 6988 | 11526 |

All six have negative roots and full pullback gcd one after local
primitive normalization. Joint specialized polynomial contents, already
divided before these heights, are $35,2401,49,12005,49,18865$.
For a fixed coprime integral polynomial pair, the specialization gcd
away from the parameter denominator is bounded by its resultant through
the polynomial Bezout identity. That statement gives no useful
order-uniform estimate when the pair itself grows.

## Complete two-row combination repair

Let $z_i=(a_i,b_i)$ be primitive original pairs with distinct positive
exact source valuations $v_i$. Both $a_i$ are odd. Put

$$H=\max(v_1,v_2),\qquad u_i=2^{H-v_i}z_i,
\qquad \det(u_1,u_2)=2^H J.$$

Here $J$ is odd: the cross combination of the two evaluations has
valuation exactly $\min(v_1,v_2)$. For every
$z\in\Lambda_H=\{(a,b):a\rho+b=0\pmod{2^H}\}$,

$$c_1=\det(z,u_2)/2^H,\qquad c_2=\det(u_1,z)/2^H$$

are integers and $c_1u_1+c_2u_2=Jz$. For primitive $z$, its full
image gcd is $|J|$. The row of valuation $H$ already encodes
$\rho\bmod2^H$, so the construction asks for no extra future digits.

Assigning $W_i=\|u_i\|_1$ yields the exact two-generator norm

$$h_{\rm pair}(z)=
\frac{W_1|\det(z,u_2)|+W_2|\det(u_1,z)|}
{|\det(u_1,u_2)|}.$$

This charges the image rows and is **not** the carry coefficient norm
$D_n$. The exact selector minimizes it over the entire odd-slope
frontier class. Combining the two displayed rows at each anchor gives:

| Anchor | $H$ | Gain log floor | Odd-index bits | Extra prefix three-exponent |
| --- | ---: | ---: | ---: | ---: |
| 12 | 3383 | 1267 | 6253 | 147 of 147 |
| 20 | 4293 | 1547 | 7537 | 364 of 365 |
| 40 | 6988 | 2331 | 11377 | 1330 of 1330 |

The exact valuations are $3383,4293,6990$ and all minimizing roots are
negative. To compute the last column, invert
$(X,V)\mapsto(3^S X,(3^S+C)X+2^cV)$ on $Jz$, divide the local
content, and measure the remaining original content. It is exactly the
listed power of three. Combinations do not preserve the fixed local
three-adic type of L3162's individual convex determinant family; this
is no contradiction to L3162 and no free prefix-content dividend.

Ordinary image-height minima have $h_{\rm pair}$ distortions of roughly
$848,1199,2319$ bits. The least-height image need not have the least-cost
lift. On the quadratic word, combinations of $(N,L)=(1,0),(2,1)$ at
anchors $4,6,8,10,12$ have $h_{\rm pair}$ gain log floors
$74,130,208,309,446$, again with negative roots.

These finite witnesses refute extending the individual-row failures
to all combinations. They do not pay a Padé-to-carry embedding cost.
The [normal-cut construction](_index.md) instead computes the actual
full carry cost, and its separate finite tests have positive gains.
