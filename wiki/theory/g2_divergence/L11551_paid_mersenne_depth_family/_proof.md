---
name: theory/g2_divergence/L11551_paid_mersenne_depth_family/_proof
title: A paid original family with small deposits and large complete depth — proof
desc: Complete author argument, with its ordinary-integer scope and remaining limitations.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# A paid original family with small deposits and large complete depth — proof

***

Use shifted coordinate $z=x+1$, depth $d(x)=v_2(x+1)$,
$J_9(x)=(x+1)^9/2^{8d(x)}$, and
$D(x)=\sup_{t\ge0}(3d(T^t x)-2t)$.
For $U_0=11110111000$,

$$
F_{U_0}(z)=\frac{2187z+2224}{2048},\qquad
F_{U_0}(z)+16=\frac{2187}{2048}(z+16).
$$

Thus the proposed $Z$ has positive integral endpoints for $k$
successive blocks, and endpoint integrality forces all internal guards.
Its depth is exactly four. Since $2^{11k}\equiv(-1)^k\pmod3$,
the choice of $a$ makes $Z-1$ divisible by three.

The original $M$ is a positive integer, odd, and less than $Z/256$.
Consequently

$$
\frac{J_9(M-1)}{J_9(Z-1)}
=2^{32}(M/Z)^9<2^{-40}.
$$

This is the original price. The affine graph
$H(Z)=(Z-752)/32$ has $M=H(Z)/8$, but no conclusion about the
whole $H$ orbit is needed for this calculation.

The two actual native-even steps are

$$
2^{L+2}-3\longmapsto2^{L+1}-1\longmapsto2^L.
$$

Their full gain is $1/4$. Original-normalized completion is therefore
$4\cdot2^L=M+3$, giving relative deposit exactly $3/M$.

For every positive shifted ternary orbit, $z_t\le(3/2)^t z_0$:
the odd branch is equality and the even branch satisfies
$(z+1)/2\le3z/2$. Starting at $z_0=2^L$, it follows that

$$
3v_2(z_t)-2t
\le3L+(3\log_2(3/2)-2)t\le3L,
$$

with strict decay in the upper bound for $t>0$ because $27<32$.
At $t=0$ equality holds. The two preceding shifted values are odd,
so their scores are $0,-2$. Hence the entire original depth is
$D(M-1)=3L-4$, rather than merely an observed depth lower bound.

## Finite pd inputs and limitations

The evidence checks the following seven complete input depths using
the universal finite cutoff, and separately records their later
failure of the original forward price floor.

| $k$ | $D(M-1)$ | $D(Z-1)$ | first floor loss | first native 1 |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 65 | 12 | 39 | 252 |
| 4 | 101 | 12 | 49 | 264 |
| 8 | 233 | 12 | 99 | 495 |
| 16 | 497 | 12 | 184 | 1117 |
| 24 | 761 | 12 | 278 | 1408 |
| 32 | 1025 | 12 | 363 | 2057 |
| 64 | 2081 | 12 | 723 | 4235 |

Thus these seven are actual pd originals with a forward floor lasting
beyond their prescribed $11k$-step heads. They subsequently converge;
they are not complete global minima of divergent H2 orbits.
Their pd and convergence properties are not asserted for all $k$.
The all-$k$ formula for the paid source's $D$ is proved above.

This rules out a uniform initial-depth bound from the displayed
halved paid graph and arbitrarily small initial deposits. It does not
rule out cofinal bounded depth on any one source or a theorem consuming
the complete-minimum premise. The depth maximum uses literal positive
ternary growth, specifically $27<32$; quinary growth does not obey
that inequality.
