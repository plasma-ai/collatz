---
name: theory/g0_cycles/L8669_admissible_interval_exclusion/_proof
desc: Successor admissibility, an orthogonal conjugate estimate, the effective gap, and a complete exact finite reduction.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8669_admissible_interval_exclusion/_proof

Put $s=E-K$. Reconstruction from the slots gives

$$
e_j=1+\mathbf1_{r_j\ge K-s}+k_{r_j}-k_{(r_j+s)\bmod K}.
$$

Nonwrapping steps require $k_{r+s}\le k_r$; wrapping steps permit
$k_{r+s-K}\le k_r+1$. If $b>s$, either $a\le s<b$, when the
nonwrapping step $0\to s$ enters the interval from outside, or $a>s$,
when $a-s\to a$ does. Both are forbidden. Conversely, when $b\le s$
no nonwrapping step enters $[a,b)$; wrapping rises are at most one.
Thus admissibility is exactly $b\le s$.

Let $\alpha=2^{1/K}$ and $\Phi=\sum_j\alpha^{-d_j}$. The single
interval gives

$$
2(1-\alpha^{-1})\Phi=1-\alpha^{-a}+\alpha^{-b}.
$$

Multiplying by $\alpha^b$ gives $P_{ab}(\alpha)$, where
$P_{ab}(X)=X^b-X^{b-a}+1$. The other factors have norms supported on
two, so integer closure in L8668 implies $D\mid O$ for
$O=|N(P_{ab}(\alpha))|$. This nonzero integer is odd, since
$P_{ab}(0)=1$ and $X^K-2\equiv X^K\pmod2$.

For a hypothetical cycle of minimum five,
$2^E=\prod_j(3+1/x_j)\le(16/5)^K$, hence $\alpha^s\le8/5$.
The exponents $0,b-a,b$ are distinct and below $K$. Orthogonality of
the $K$ roots of unity and arithmetic-geometric mean give

$$
O\le\left(1+\alpha^{2b}+\alpha^{2(b-a)}\right)^{K/2}
<(153/25)^{K/2}.
$$

The strictness follows from $b-a<b\le s$. The positive logarithm gap
from L328 gives
$D>3^K/(720K^{14})$: use $\exp(u)-1>u$, $\log2>1/2$, and weaken
$K^{133/10}$ to $K^{14}$. For every $K\ge512$,
$(153/25)^{K/2}<3^K/(720K^{14})$. An exact base comparison and a
monotonicity comparison are

$$
25^{512}>17^{512}720^2 512^{28},\qquad
25\cdot512^{28}>17\cdot513^{28}.
$$

They make $0<O<D$, contradicting $D\mid O$.

For $2\le K<512$, let $E_0$ be the bit length of $3^K$, the least
positive-gap total. If $2^{E_0}5^K>16^K$, there is no eligible total;
this accounts for three values of $K$. For 504 values the exact test
$(2^{E_0}-3^K)^2 25^K>153^K$ already gives $O<D$ at every larger
total too. The complete residual list is $(3,5),(5,8),(10,16)$.
In each residual cell, increasing the total violates the mean bound.
The last cell has noncoprime totals and is outside the statement.
The four remaining profiles are:

| $K,E$ | $a,b$ | Word | $O$ | $D$ |
| --- | --- | --- | ---: | ---: |
| 3,5 | 1,2 | (1,1,3) | 9 | 5 |
| 5,8 | 1,2 | (1,1,2,2,2) | 3 | 13 |
| 5,8 | 1,3 | (1,1,2,1,3) | 35 | 13 |
| 5,8 | 2,3 | (1,2,1,1,3) | 37 | 13 |

In each, $D\nmid O$. `one_interval_bound.py` in the linked evidence
recomputes the entire finite reduction with integers and exact resultants.
The unqualified inequality $O<D$ is false in some residual profiles;
the proof consumes divisibility there instead.

For context, the height-zero profile has
$(1-\alpha^{-1})\Phi=1/2$, so $\Phi$ is a unit and closure requires
$D=1$. The only positive solution of $2^E-3^K=1$ is $(K,E)=(1,2)$:
$E$ is even by reduction modulo three, and
$(2^{E/2}-1)(2^{E/2}+1)=3^K$ has coprime odd factors differing by two,
forcing the smaller to be one. It cannot have minimum five.
