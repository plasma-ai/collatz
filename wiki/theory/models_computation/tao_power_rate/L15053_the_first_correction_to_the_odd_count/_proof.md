---
name: theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count/_proof
desc: |
  Stop the centered product martingales at the target cost.
  Orthogonality bounds the total remainder and the first
  term supplies the absolute error.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count/_proof

***

For [[theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count/_index|L15053]]
we use the notation of the statement.

## A weighted expansion

Use the notation and pointwise majorants from L15052.
Logarithmic differentiation of $b_{H,j}$ at $H=K-aj$
gives $(\rho j-Kp)/(pq)$. Since $Z_K$ and its derivative
agree to all orders with $f_p/\rho$ and its derivative,
and $f_p$ is positive almost everywhere on the units,
this gives the mean formula.

For each fixed positive integer $L$,

$$
  \sum_{H+aj=K} b_{H,j}
     \left|D_{H,j}-\sum_{d<L}M_d(p;H,j)f^{(d)}_p/d!\right|
               =O_G(K^{-L/2}).
$$

Indeed sum the products of the centered independent bits
over all $d$-subsets of positions seen so far. This is
a martingale and distinct subsets give orthogonal terms.
Stop at first cost at least $K$. If it equals $K$ with
$j$ ones then the stopped sum is $\binom Hd M_d(p;H,j)$
by symmetry. Its second moment is at most
$\binom Kd(pq)^d$ by stopping by time $K$. Thus for
$1\le d\le K^{1/4}$,

$$
 \sum_{H+aj=K} b_{H,j}|M_d(p;H,j)|
 \le \sqrt{\binom Kd(pq)^d}/\binom{\lceil K/2\rceil}d
 \le (C\sqrt{d/K})^d .
$$

Use the product expansion in L15052 for an increment at
$m\le K^{1/4}$. The relative derivative bound there is
$\binom md C_I^d$. Multiplication gives at most
$(C'_I m/\sqrt K)^d$ for the term of order $d$, summable
from $d=L$ with cost $O_{I,L}(m^L K^{-L/2})$. For larger
$m$ the summed exact ratios cost at most one by the
hitting probability at $K-m-ai$. The low derivatives cost
only a polynomial, including for $m>H$. The summable
majorant from L15052 handles these tails and pruning.

## Normalization

Take $L=2$. The first product is $j/H-p$. Dividing by
$Z_K$ and using the reverse triangle inequality gives the
distance

$$
       \frac{|f'_p(y)|}{2f_p(y)}\mathbb E_{\Pi_K}|j/H-p|
                                +O_{y,p}(K^{-1}).
$$

For $a=0$ the expectation is $2pq\,b_{K-1,\lfloor Kp\rfloor}(p)$
by telescoping above the mean. Stirling gives
$\sqrt{2pq/(\pi K)}+O_p(K^{-3/2})$. For either clock put
$v=(j-Kp/\rho)/\sqrt K$. Then $j-Hp=\rho v\sqrt K$.
On bounded $v$ Stirling gives limiting normal density
of variance $pq/\rho^3$ after multiplying the probabilities
by $\sqrt K$. The stopped second moment for $d=1$ bounds
the second moment of $v$, since the hit probability tends
to $1/\rho$. Thus $\sqrt K(j/H-p)=\rho vK/H$ has limiting
mean absolute value $\sqrt{2pq\rho/\pi}$.

The first trit equals one just when the first gap is even,
so $\int_{1+3\mathbb Z_3}f_p\,d\lambda=q/(2-p)$. Its
derivative is $-1/(2-p)^2$. The integrable bounds permit
differentiation under the integral. Thus $f'_p$ is nonzero
on a set of positive measure.
