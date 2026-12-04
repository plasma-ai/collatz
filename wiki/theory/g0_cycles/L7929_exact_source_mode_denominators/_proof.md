---
name: theory/g0_cycles/L7929_exact_source_mode_denominators/_proof
desc: "The reduced denominators of the two unit-scaled source modes are exactly the complementary conductor factors of the native forcing."
tags: []
sources: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7929_exact_source_mode_denominators/_proof

***

Write indices modulo 2t. Since d is prime to 3, the literal recurrence
$2^{e_i}x_{i+1}=3x_i+d$ propagates $\gcd(x_i,d)=1$ to every phase.
The half-height satisfies $h_{i+t}=-h_i$ and
$h_{i+1}-h_i=e_{i+t}-e_i$. Put
$\alpha_i=e_i+\ell_i-\ell_{i+1}$. Then $\alpha_{i+t}=\alpha_i$,
$\sum_{i<t}\alpha_i=a$, and $\alpha_i\ge1$: the increase of $\ell$
is at most $\max(e_i-e_{i+t},0)\le e_i-1$.

The normalized rows obey

$$
2^{\alpha_i}P_{i+1}=3P_i+d2^{\ell_i},\qquad
2^{\alpha_i}Q_{i+1}=3Q_i+d2^{r_i}.
$$

They exchange after t steps. Thus S is periodic and U antiperiodic. For
$A_j=\sum_{i<j}\alpha_i$ and
$N(q)=\sum_{j<t}3^{t-1-j}2^{A_j+q_j}$, unrolling gives

$$
D S_0=d(N(\ell)+N(r)),\qquad
M U_0=d(N(r)-N(\ell)).
$$

The same holds at every phase after rotation. Hence the reduced denominators
s of S/d and u of U/d divide D and M, respectively. The two conductors are
odd and coprime: a common divisor divides both $2^{a+1}$ and $2\cdot3^t$.
In particular s and u are coprime.

Write $S/d=A/s$, $U/d=B/u$ in lowest terms. A prime dividing s cannot
divide $Au+Bs$: its first summand is nonzero modulo that prime and its
second is zero. The same argument applies to primes dividing u, retaining
their full prime powers. Therefore S/d+U/d has reduced denominator su.
But

$$
\frac{S/d+U/d}{2^{\ell+1}}=\frac{x_i}{d}.
$$

Dividing by a power of two changes no odd denominator, and the right side
is reduced with odd denominator d. Consequently $d=su$. Since $s\mid D$,
$u\mid M$ and D,M are coprime, $s=\gcd(d,D)$ and $u=\gcd(d,M)$.
This proves the assertions, including phases where U is zero (denominator 1).

For an unreduced native source first divide d and every x_i by their common
odd divisor. Scaling a source does not change its reduced unit modes.
The result concerns exact ordinarity, not independence of source numerators:
coprimality of D and M gives no independence theorem and no barrier to an
operation that changes forcing and conductor together.
