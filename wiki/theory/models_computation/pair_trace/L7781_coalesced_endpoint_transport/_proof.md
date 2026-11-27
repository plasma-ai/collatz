---
name: theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_proof
desc: "Maximal incoming coefficients give an exact nonlinear endpoint transport and a paid comparison with the original-source Laplace sum."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:26:30Z
---

# theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_proof

***

There are at most $2^n$ positive $n$-step preimages of any $x$, and the
all-even preimage $2^nx$ always exists. Hence the maxima are attained.
The possible one-step preimages are $2x$ and, only for $x\equiv2\pmod3$,
the positive odd integer $(2x-1)/3$. Splitting by this last branch gives
the claimed max recurrence.

Periodicity follows by induction. Changing $x$ by $3^{n+1}$ changes its
even parent by a multiple of $3^n$, leaves odd admissibility unchanged,
and changes its odd parent by $2\cdot3^n$.

For any original source, affine iteration gives

$$
\theta_n(m)=m+\sum_{\substack{j<n\\T^j(m)\ {\rm odd}}}
                    \frac1{3\lambda_j(m)}\ge m,
\qquad \lambda_n(m)\le(3/2)^n.
$$

Thus $E_n(z)$ converges. For each fixed $x$, the function
$u^s e^{-zx/u}$ is strictly increasing for $u>0$.
Choose one maximizing ordinary source in each endpoint fibre. These choices
are distinct, since a source has just one endpoint. Keeping their terms
proves $C_n(z)\le E_n(z)$ and convergence of $C_n$.

For any source in the fibre of $x$, write $\lambda=\lambda_n(m)$ and
$\theta=x/\lambda$. Maximality at scale $z/2$ and $\theta\ge m$ give

$$
\lambda^s e^{-z\theta}
 \le U_n(x)^s e^{-(z/2)\eta_n(x)}e^{-(z/2)m}.
$$

Sum within each fibre and bound its source-price sum by
$\sum_{m\ge1}e^{-zm/2}=1/(e^{z/2}-1)$. Summing the nonnegative endpoint
terms proves the other inequality.

In a finite original cohort the same update uses only present parents.
After a collision, both histories follow the same future branches; their
coefficient ratio stays fixed. Discarding the smaller coefficient therefore
preserves all later maxima and still dominates every discarded term.
No changing CRT realizer or typicality assertion is used.
