---
name: theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights/_proof
desc: |
  Integrate the interval laws with the same separating set.
  Evaluate the visit weights by a Gaussian substitution.
  Apply the multiplier bound on each orbit.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights/_proof

***

For [[theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights/_index|L15064]]
## The window integral

Let $\mathcal P_L$ be the law in L15063 with reciprocal
sampling on $(2^L,3\cdot2^L]$. The normalizing sum differs
from $\ln3$ by $O(2^{-L})$. Each start contributes for an
interval of length $\log_2 3$, apart from two ends of
bounded logarithmic width. Hence
$$
 A_\beta=\frac{\ln2}t\int_0^{\beta t}\mathcal P_L\,dL
             +O_{\ell^1}(1/t).
$$
Remove $0\le L\le\eta t$ at cost $O(\eta)$. On the rest
$t\asymp L$. The proof of L15063 puts the surplus on the
same set $S$ throughout and gives the deficit negligible
mass there, with arbitrarily small uniform errors. We may
therefore integrate the deficit and surplus separately.
Replace $f(u)$ by the indicator of $L<\gamma t+u$ at
integrated cost $O(\sqrt t)$ before division by $t$ by
the normal tail integral, uniformly in $u$. Restore the
omitted range in these bounded terms. This gives the first
term of $R_\beta$ and the error formula.

## Integrating the visits

For the Gaussian $g_L(j)$ in L15063,
$\int_0^\infty g_L(j)\,dL=\gamma$ when $j\ge0$.
Substitute $v=\sqrt L-\gamma j/\sqrt L$. For $j>0$ the
two terms in $dv$ have equal integrals against the Gaussian
by $L\mapsto(\gamma j)^2/L$. For $j=0$ integrate directly.
The cutoff $\beta t$ restricts $j$ to $\gamma j\le\beta t$
up to summed error $O(1+\sqrt t)$ for $0\le j\le t$.
Indeed sum $g_L(j)$ over $\gamma j$ on the opposite side
of $\beta t$ from $L$. The sum is $O(1/\sqrt L)$ for
$L<1$ and $O(\exp(-c(L-\beta t)^2/L))$ for $L\ge1$.
Integrate, splitting at $2\beta t$. The same estimate at
$\eta t$ controls the missing range. Put $i=t-j$, discard
$j=0$ at cost $O(1/t)$ after normalization and sum with
$\sum_C d_C=1$. Let $\eta$ decrease to zero.

## A sign

Take $\beta=h=m=1$. The fair word has mean sign zero.
The usual cycle averages to zero. On another cycle with
$k$ odd sites in length $a$, all odd sites are at least
three, so $2^a\le(10/3)^k$. On an escaping orbit, writing $J_t$ for the number
of odd departures during the first $t$ steps,
$
 T^t u_C=\frac{3^{J_t(u_C)}u_C}{2^t}
          \frac{D_\infty(T^t u_C)}{D_\infty(u_C)}
$$
with $0<D_\infty(u_C)$ and numerator product at most one.
Thus $J_t(u_C)\ge t\log_3 2-O_C(1)$. Average the sign
$1-2\mathbf1_{\rm odd}$ on each of finitely many components,
then let their density tend to one. Since $\log_3 2$ is
larger than $\log_{10/3}2$, this gives the stated bound.
