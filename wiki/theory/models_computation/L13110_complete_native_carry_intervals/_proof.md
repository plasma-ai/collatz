---
name: theory/models_computation/L13110_complete_native_carry_intervals/_proof
desc: "Full author proof retaining original sources, native guards and the stated scope."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# theory/models_computation/L13110_complete_native_carry_intervals/_proof

***

Let $I_t=[a_t/(g_t+1),(a_t+1)/g_t]$. At each t,
$-v\le va_t-ug_t\le u$ is equivalent to $u/v\in I_t$.
Write $x=g_t,y=a_t,e=e_t,z=\eta_t$. The cross-multiplied numerators
for the changes of the lower and upper endpoints are

$$ y(1-e)+z(x+1)\ge0,\qquad x(z-1)-e(y+1)\le0.$$

Hence $I_{t+1}\subseteq I_t$, which proves the complete finite equivalence.
The recurrence for c follows by subtraction. Its width is exactly
$(a_N+g_N+1)/(g_N(g_N+1))$.

The stated odd-denominator choice lies in $I_N$ and strictly between zero
and one, since $0<a_N<g_N$. Its denominator before reduction is odd and
at most $g_N+1\le r^N(G+1)$. Every output guard belongs to the fixed
ordinary pair. For a start s, the analogous bound is
$v\le r^{s+N}(G+1)$, and the original price remains A/G.

The minimum denominator in a positive rational interval can also be found
exactly by Stern--Brocot search. Retain strict enclosing neighbors l/p<h/q
with $hp-lq=1$. Every reduced fraction between them has denominator at
least p+q: the unimodular coordinate coefficients are positive integers.
If their mediant lies in the interval it attains this bound. Otherwise move
the appropriate neighbor by the largest integer multiple preserving the
strict enclosure, using cross multiplication. This terminates at a rational
in the nonempty interval. No floating pruning is required.

## Near a shift

For the shifted bounded comparison and $\lambda=\theta r^{s+k}$,
native growth gives, for $0\le t\le M=N-k$,

$$\lambda g_t-1\le a_{k+t}\le\lambda g_t+\lambda.$$

If $0<|\lambda-1|(G+1)<1$, the integer $a_k$ is one of the two
values asserted. If it differs from G, both aligned native paths are
adjacent: their residues are 7 and 0 modulo eight, their difference stays
one, and their upper initial value is divisible by $8^M$.
If $a_k=G$, determinism identifies the aligned paths. The lower bound
for $\lambda>1$ gives $(\lambda-1)g_M\le1$, and the upper bound
for $\lambda<1$ gives $(1-\lambda)g_M\le\lambda$.
Using $g_M\ge r^MG$ proves the stated horizons.
At $\lambda=1$, an infinite comparison can only give actual ancestry;
the adjacent case cannot continue forever. This does not exclude comparisons
outside these bands or select any smaller source.
