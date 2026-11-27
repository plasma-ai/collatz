---
name: theory/g0_cycles/nonlinear_supported_generation/L9086_cyclic_source_dyadic_face/_proof
desc: "Proof and precise limitations of L9086."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9086_cyclic_source_dyadic_face/_proof

***

A nontrivial positive ordinary cycle contains no state 1. If every exponent
were at least two, $(3n+1)/2^a<n$ at each state $n>1$, impossible around
a cycle. At an exponent-one edge $n\to n'$, the two literal source
neighbor pairs include the entries $2n'$ and $3n'$. Their gcd is the
ordinary integer $n'$, and their difference is that gcd. Cancellation
therefore supplies the supported unit pair $(2,3)$. It is the negative
fixed row; it is not relabeled as a positive row.

Let $F_1,F_2$ denote the least faces containing $v_1,v_2$. The identities

$$
\rho(2)=\rho(3)\rho(8),\qquad
\rho(1)=\rho(2)\rho(3)
$$

imply $F_1=F_2$: the first puts $v_3$ in $F_2$, hence $v_1$ there;
the second puts $v_2$ in $F_1$. Call this common face $F_{\rm dyad}$.
Every source row is eligible because a cyclic state cannot be divisible
by 3: its predecessor equation modulo 3 gives a nonzero residue.
Multiplying the actual unit equations and canceling the positive integer
states gives

$$
b=A e_2-k e_3,\qquad b+k v_2=(A-k)e_2.
$$

Each ratio $\rho(3n_i)>1$, so $2^A>3^k$ and $A>k$. The face
containing the right-hand vector therefore contains every source vector
and $v_2$. Conversely their joint least face contains $F_{\rm dyad}$
because it contains $v_2$. Apply
[[theory/g0_cycles/nonlinear_supported_generation/L9085_positive_factorization_face/_index|L9085's exact generation criterion]]
to obtain the assertion.

For the character statement, a character nonnegative on $P$ with
$\chi(2)=0$ has $\chi(3)\ge0$ from $\rho(2)$ and
$-\chi(3)\ge0$ from $\rho(3)$. Thus $\chi(3)=0$.
The sum of its source charges is zero, so each nonnegative charge is
zero. The actual row equation then gives
$\chi(n_{i+1})=\chi(n_i)$.

For the final limitation take $S=\{2,3,23\}$ and the literal pool
$P=\{1,2,3,8,23\}$. Weights $(0,0,-1)$ at $(2,3,23)$ vanish
on the first four ratios and take value one on $\rho(23)=24/23$.
The dyadic face excludes that row. This is a finite-pool counterexample
to automatic saturation, not a positive periodic-source counterexample
and not an assertion that the pool exhausts every supported neighbor.

The source's ordinary integrality is used in the actual gcd cancellation,
not replaced by a formal valuation pattern. The conclusion is a generation
theorem only; a smaller native positive ordinary cyclic target is still an
additional obligation.
